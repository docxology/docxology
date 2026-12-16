#!/usr/bin/env python3
"""Audit whether each paper folder carries its current primary PDF edition.

For every directory under ``papers/`` this tool resolves one local primary PDF
(``metadata.primary_pdf`` when declared, the reviewed remote edition's filename
when that file is already present, otherwise the only/first ``*.pdf``) and
compares its SHA-256 and byte count with every declared expectation:

- ``metadata.pdf_sha256``;
- the ``metadata.files`` entry matching the resolved filename (``sha256:``,
  ``md5:`` checksums and ``size_bytes``);
- ``metadata.remote_primary_pdf`` (the reviewed current Zenodo edition).

Status precedence is strict and never destructive:

1. a local PDF exists and every expected checksum/size matches, or no
   expectation was declared -> ``current``;
2. a local PDF exists but an expected checksum/size differs ->
   ``checksum_mismatch`` (the local file is preserved untouched);
3. no local PDF and a usable remote PDF URL exists -> ``missing_remote`` in
   both read-only and apply runs. An ``--apply`` download is re-audited: on
   success the now-present file reports ``current``; on failure the entry
   remains ``missing_remote`` and the dated report's ``downloads`` section
   records the error separately, so a read-only ``--check`` is byte-stable;
4. no local PDF and no remote source -> ``no_source``.

Remote sources are a reviewed ``remote_primary_pdf`` first, then the exact PDF
entry in ``metadata.files`` that matches a declared primary filename (or the
only/first PDF entry when no primary is declared). Only HTTPS URLs are fetched,
with a 20 second request timeout, a 120 second total deadline, an 80 MiB cap,
an atomic same-directory temp file plus ``os.replace``, and SHA-256/MD5/size
verification before publication. Symlinked paper folders, metadata files and
PDFs are ignored, and no write leaves ``papers/<folder>``, ``data/`` or
``reports/``.

``--apply`` downloads missing PDFs and writes the stable
``data/paper-editions.json`` (schema ``PaperEditions.v1``) from the
post-action state, plus the dated ``reports/paper_editions_<date>.json``
snapshot. The dated report alone carries a top-level ``downloads`` section
recording each download outcome and sanitized failure; the stable JSON omits
that action record. ``--check`` recomputes the read-only audit and exits 1 when
the stable JSON is stale relative to the current tree. ``--online``
additionally records each metadata Zenodo record's latest record id/version;
in the dated report only. It never downloads a newer record. The optional
``--check --online`` also checks that observation against the latest dated
report. Bare and ``--online`` runs print only a
summary. No GitHub or Zenodo credentials are required.
"""

from __future__ import annotations

import argparse
import hashlib
import http.client
import json
import os
import re
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import docxology_tools  # noqa: E402,F401  (canonical bootstrap: code/src + code/orchestrators)

REPO_ROOT = Path(__file__).resolve().parents[2]

from docxology_tools.paper_artifacts import RemotePrimaryPDF  # noqa: E402
from docxology_tools.report_paths import (  # noqa: E402
    dated_report_path,
    generated_timestamp,
    latest_report,
    stable_generated_at,
)

SCHEMA_VERSION = "PaperEditions.v1"
DATA_RELATIVE_PATH = Path("data") / "paper-editions.json"
MAX_PDF_BYTES = 80 * 1024 * 1024
MAX_METADATA_BYTES = 32 * 1024 * 1024
MAX_JSON_BYTES = 2 * 1024 * 1024
REQUEST_TIMEOUT_SECONDS = 20.0
DOWNLOAD_TIMEOUT_SECONDS = 120.0
CHUNK_BYTES = 1024 * 1024
USER_AGENT = "docxology-paper-editions/1.0"

STATUSES = (
    "current",
    "checksum_mismatch",
    "missing_remote",
    "no_source",
)

SHA256_RE = re.compile(r"[0-9a-fA-F]{64}")
CHECKSUM_RE = re.compile(r"(sha256|md5):([0-9a-fA-F]+)", re.IGNORECASE)
ZENODO_RECORD_URL_RE = re.compile(
    r"https://zenodo\.org/(?:api/)?records/([1-9][0-9]*)/?"
)


class DownloadError(RuntimeError):
    """A remote PDF could not be fetched or verified."""


@dataclass(frozen=True)
class Expected:
    """Declared byte/checksum expectations for one local PDF name."""

    sha256: tuple[str, ...]
    md5: tuple[str, ...]
    sizes: tuple[int, ...]
    display_sha256: str | None
    display_md5: str | None


@dataclass(frozen=True)
class RemoteEdition:
    """One exact HTTPS remote PDF candidate for a missing local edition."""

    name: str
    url: str
    version: str | None
    bytes: int | None
    sha256: str | None
    md5: str | None


def _paper_folders(repo_root: Path) -> list[Path]:
    """Return non-symlinked paper directories in stable name order."""
    papers = repo_root / "papers"
    if papers.is_symlink() or not papers.is_dir():
        return []
    return sorted(
        (path for path in papers.iterdir() if not path.is_symlink() and path.is_dir()),
        key=lambda path: path.name,
    )


def _local_pdfs(folder: Path) -> list[Path]:
    """Return direct, non-symlinked PDF children in stable name order."""
    return sorted(
        (
            path
            for path in folder.iterdir()
            if path.suffix.lower() == ".pdf"
            and not path.is_symlink()
            and path.is_file()
        ),
        key=lambda path: path.name,
    )


def _plain_text(value: object, *, limit: int = 300) -> str | None:
    if not isinstance(value, str):
        return None
    text = "".join(
        char for char in value if char == "\t" or (char >= " " and char != "\x7f")
    ).strip()
    return text[:limit] or None


def _valid_sha256(value: object) -> str | None:
    if not isinstance(value, str):
        return None
    text = value.strip()
    return text.casefold() if SHA256_RE.fullmatch(text) else None


def _positive_int(value: object) -> int | None:
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        return None
    return value


def _parse_checksum(value: object) -> tuple[str, str] | None:
    if not isinstance(value, str):
        return None
    match = CHECKSUM_RE.fullmatch(value.strip())
    if not match:
        return None
    algorithm, digest = match.groups()
    algorithm = algorithm.lower()
    if algorithm == "sha256" and len(digest) == 64:
        return algorithm, digest.casefold()
    if algorithm == "md5" and len(digest) == 32:
        return algorithm, digest.casefold()
    return None


def _safe_pdf_name(value: object) -> str | None:
    """Return a safe direct-child ``*.pdf`` filename, or None."""
    if not isinstance(value, str):
        return None
    name = value.strip()
    if not name.lower().endswith(".pdf") or len(name) > 255:
        return None
    if name in {".", ".."} or "/" in name or "\\" in name or "\0" in name:
        return None
    if any(ord(char) < 32 or ord(char) == 127 for char in name):
        return None
    return name


def _url_basename(value: str) -> str:
    try:
        path = urllib.parse.urlsplit(value).path
    except ValueError:
        return ""
    return urllib.parse.unquote(path.rstrip("/").rsplit("/", 1)[-1])


def _sanitize_url(value: object) -> str | None:
    """Return an HTTPS URL without credentials, query or fragment."""
    if not isinstance(value, str):
        return None
    try:
        parts = urllib.parse.urlsplit(value.strip())
        if parts.scheme.lower() != "https" or not parts.hostname:
            return None
        if parts.username is not None or parts.password is not None:
            return None
        host = parts.hostname.lower()
        if ":" in host and not host.startswith("["):
            host = f"[{host}]"
        port = f":{parts.port}" if parts.port else ""
    except ValueError:
        return None
    return urllib.parse.urlunsplit(("https", host + port, parts.path or "", "", ""))


def _error_text(exc: BaseException) -> str:
    """Describe a failure without URLs, query tokens or control bytes."""
    message = f"{type(exc).__name__}: {exc}"
    message = re.sub(r"https?://[^\s'\"]+", "[url]", message)
    message = re.sub(r"(?:/[^\s:'\"]+){2,}", "[path]", message)
    message = re.sub(
        r"(?i)\b(token|key|secret|signature|sig|credential)=[^\s&]+",
        r"\1=[redacted]",
        message,
    )
    message = "".join(
        char for char in message if char == "\t" or (char >= " " and char != "\x7f")
    ).strip()
    return message[:300] or type(exc).__name__


def _relative(repo_root: Path, path: Path) -> str:
    try:
        return path.relative_to(repo_root).as_posix()
    except ValueError:
        return path.name


def _load_metadata(folder: Path) -> tuple[dict[str, Any], str | None]:
    """Read one metadata object without following a symlink."""
    path = folder / "metadata.json"
    if path.is_symlink():
        return {}, "metadata.json is a symlink"
    if not path.is_file():
        return {}, None
    try:
        with path.open("rb") as stream:
            raw = stream.read(MAX_METADATA_BYTES + 1)
        if len(raw) > MAX_METADATA_BYTES:
            return {}, "metadata.json exceeds the 32 MiB read cap"
        value = json.loads(raw)
    except (OSError, ValueError) as exc:
        return {}, f"metadata.json is unreadable: {_error_text(exc)}"
    if not isinstance(value, dict):
        return {}, "metadata.json is not an object"
    return value, None


def _files_entries(metadata: dict[str, Any]) -> list[dict[str, Any]]:
    files = metadata.get("files")
    if not isinstance(files, list):
        return []
    return [item for item in files if isinstance(item, dict)]


def _file_entry(metadata: dict[str, Any], name: str | None) -> dict[str, Any] | None:
    if not name:
        return None
    for entry in _files_entries(metadata):
        if entry.get("name") == name:
            return entry
    return None


def _declared_primary(metadata: dict[str, Any]) -> str | None:
    value = metadata.get("primary_pdf")
    return value.strip() if isinstance(value, str) and value.strip() else None


def _remote_primary(
    metadata: dict[str, Any],
) -> tuple[RemoteEdition | None, str | None]:
    raw = metadata.get("remote_primary_pdf")
    if raw is None:
        return None, None
    try:
        remote = RemotePrimaryPDF.from_value(raw)
    except ValueError:
        return None, "invalid remote_primary_pdf declaration"
    return (
        RemoteEdition(
            name=remote.name,
            url=remote.url,
            version=remote.version,
            bytes=remote.bytes,
            sha256=remote.sha256.casefold(),
            md5=None,
        ),
        None,
    )


def _remote_from_files(
    metadata: dict[str, Any], name_hint: str | None
) -> tuple[RemoteEdition | None, str | None]:
    """Select the exact PDF files entry for a missing local edition."""
    candidates: list[RemoteEdition] = []
    rejected_https = False
    for entry in _files_entries(metadata):
        url = entry.get("download_url")
        if not isinstance(url, str) or not url.strip():
            continue
        name = _safe_pdf_name(entry.get("name"))
        if name is None:
            name = _safe_pdf_name(_url_basename(url))
        if name is None:
            continue
        if _sanitize_url(url) is None:
            rejected_https = True
            continue
        parsed = _parse_checksum(entry.get("checksum"))
        algorithm, digest = parsed if parsed else (None, None)
        candidates.append(
            RemoteEdition(
                name=name,
                url=url,
                version=_plain_text(entry.get("edition_label")),
                bytes=_positive_int(entry.get("size_bytes")),
                sha256=digest if algorithm == "sha256" else None,
                md5=digest if algorithm == "md5" else None,
            )
        )
    if name_hint:
        match = next(
            (candidate for candidate in candidates if candidate.name == name_hint),
            None,
        )
        return match, None if match else "declared PDF has no exact remote file entry"
    if candidates:
        return candidates[0], None
    if rejected_https:
        return None, "remote PDF URL is not HTTPS"
    return None, None


def _resolve_local(
    metadata: dict[str, Any],
    pdfs: list[Path],
    remote: RemoteEdition | None,
) -> tuple[Path | None, str | None]:
    """Resolve the local primary without following symlinks.

    A declared primary filename is authoritative even when the file is absent,
    so a broken declaration is reported rather than silently substituting a
    historical edition. Without a declaration, prefer the reviewed remote
    edition's filename when it is already present, then the only/first PDF.
    """
    by_name = {path.name: path for path in pdfs}
    declared = _declared_primary(metadata)
    if declared:
        path = by_name.get(declared)
        if path is not None:
            return path, None
        if remote is not None and remote.name in by_name:
            return (
                by_name[remote.name],
                f"declared primary_pdf {declared!r} is unavailable",
            )
        return None, f"declared primary_pdf {declared!r} is unavailable"
    if remote is not None and remote.name in by_name:
        return by_name[remote.name], None
    if pdfs:
        return pdfs[0], None
    return None, None


def _file_digests(path: Path) -> tuple[str, str, int]:
    """Stream one PDF once, returning SHA-256, MD5 and byte count."""
    sha256 = hashlib.sha256()
    md5 = hashlib.md5(usedforsecurity=False)
    size = 0
    with path.open("rb") as stream:
        while chunk := stream.read(CHUNK_BYTES):
            sha256.update(chunk)
            md5.update(chunk)
            size += len(chunk)
    return sha256.hexdigest(), md5.hexdigest(), size


def _local_expectations(
    metadata: dict[str, Any],
    name: str,
    remote_primary: RemoteEdition | None,
) -> Expected:
    sha_values: list[str] = []
    md5_values: list[str] = []
    sizes: list[int] = []
    entry = _file_entry(metadata, name)
    files_sha = files_md5 = None
    if entry is not None:
        size = _positive_int(entry.get("size_bytes"))
        if size is not None:
            sizes.append(size)
        parsed = _parse_checksum(entry.get("checksum"))
        if parsed is not None:
            algorithm, digest = parsed
            if algorithm == "sha256":
                files_sha = digest
                sha_values.append(digest)
            else:
                files_md5 = digest
                md5_values.append(digest)
    pdf_sha = _valid_sha256(metadata.get("pdf_sha256"))
    if pdf_sha is not None:
        sha_values.append(pdf_sha)
    if remote_primary is not None:
        if remote_primary.sha256 is not None:
            sha_values.append(remote_primary.sha256)
        if remote_primary.bytes is not None:
            sizes.append(remote_primary.bytes)
    return Expected(
        sha256=tuple(sha_values),
        md5=tuple(md5_values),
        sizes=tuple(sizes),
        display_sha256=pdf_sha
        or files_sha
        or (remote_primary.sha256 if remote_primary else None),
        display_md5=files_md5,
    )


def _mismatch_reasons(
    actual_sha256: str,
    actual_md5: str,
    actual_size: int,
    expected: Expected,
) -> list[str]:
    reasons: list[str] = []
    for digest in sorted(set(expected.sha256)):
        if actual_sha256 != digest:
            reasons.append(f"sha256 {actual_sha256} != expected {digest}")
    for digest in sorted(set(expected.md5)):
        if actual_md5 != digest:
            reasons.append(f"md5 {actual_md5} != expected {digest}")
    for size in sorted(set(expected.sizes)):
        if actual_size != size:
            reasons.append(f"size {actual_size} != expected {size}")
    return reasons


def _checksum_label(sha256: str | None, md5: str | None) -> str | None:
    if sha256:
        return f"sha256:{sha256}"
    if md5:
        return f"md5:{md5}"
    return None


def _entry(
    status: str,
    *,
    local_pdf: str | None = None,
    sha256: str | None = None,
    size: int | None = None,
    expected_sha256: str | None = None,
    expected_checksum: str | None = None,
    remote_url: str | None = None,
    doi: str | None = None,
    version: str | None = None,
    checked_at: str | None = None,
    error: str | None = None,
) -> dict[str, Any]:
    return {
        "status": status,
        "local_pdf": local_pdf,
        "sha256": sha256,
        "bytes": size,
        "expected_sha256": expected_sha256,
        "expected_checksum": expected_checksum,
        "remote_url": remote_url,
        "doi": doi,
        "version": version,
        "checked_at": checked_at,
        "error": error,
    }


def _remote_expectations(
    metadata: dict[str, Any], remote: RemoteEdition
) -> tuple[Expected | None, str | None]:
    """Collect every declared identity for one remote filename.

    Conflicting declarations are a metadata error, not a reason to publish
    bytes that satisfy only one of them.
    """
    sha_values: set[str] = set()
    md5_values: set[str] = set()
    sizes: set[int] = set()
    if remote.sha256 is not None:
        sha_values.add(remote.sha256)
    if remote.md5 is not None:
        md5_values.add(remote.md5)
    if remote.bytes is not None:
        sizes.add(remote.bytes)
    entry = _file_entry(metadata, remote.name)
    if entry is not None:
        size = _positive_int(entry.get("size_bytes"))
        if size is not None:
            sizes.add(size)
        parsed = _parse_checksum(entry.get("checksum"))
        if parsed is not None:
            algorithm, digest = parsed
            if algorithm == "sha256":
                sha_values.add(digest)
            else:
                md5_values.add(digest)
    if len(sha_values) > 1 or len(md5_values) > 1 or len(sizes) > 1:
        details = []
        if len(sha_values) > 1:
            details.append("sha256 " + ", ".join(sorted(sha_values)))
        if len(md5_values) > 1:
            details.append("md5 " + ", ".join(sorted(md5_values)))
        if len(sizes) > 1:
            details.append("sizes " + ", ".join(str(size) for size in sorted(sizes)))
        return (
            None,
            f"conflicting declared expectations for {remote.name!r}: "
            + "; ".join(details),
        )
    return (
        Expected(
            sha256=tuple(sorted(sha_values)),
            md5=tuple(sorted(md5_values)),
            sizes=tuple(sorted(sizes)),
            display_sha256=next(iter(sorted(sha_values)), None),
            display_md5=next(iter(sorted(md5_values)), None),
        ),
        None,
    )


def _version_for(
    metadata: dict[str, Any],
    remote: RemoteEdition | None,
    local_name: str | None,
) -> str | None:
    if remote is not None and remote.version:
        return remote.version
    # A software release can be newer than its companion manuscript.
    if local_name and local_name == metadata.get("primary_pdf"):
        edition = _plain_text(metadata.get("edition_version"))
        if edition:
            return edition
    declared = _plain_text(metadata.get("version"))
    if declared:
        return declared
    entry = _file_entry(metadata, local_name)
    if entry is not None:
        return _plain_text(entry.get("edition_label"))
    return None


def download_pdf(
    url: str,
    destination: Path,
    *,
    expected_bytes: int | None = None,
    expected_sha256: str | None = None,
    expected_md5: str | None = None,
    max_bytes: int | None = None,
    timeout: float = REQUEST_TIMEOUT_SECONDS,
    total_timeout: float = DOWNLOAD_TIMEOUT_SECONDS,
) -> tuple[str, str, int]:
    """Download one HTTPS PDF atomically and verify its declared identity.

    The destination must not exist and must not be a symlink; the file is
    written to a same-directory temporary file, verified, and only then
    published with ``os.replace``. Returns ``(sha256, md5, bytes)``.
    """
    try:
        parsed = urllib.parse.urlsplit(url)
    except ValueError:
        raise DownloadError("remote PDF URL is malformed") from None
    if parsed.scheme.lower() != "https" or not parsed.hostname:
        raise DownloadError("remote PDF URL is not HTTPS")
    if parsed.username is not None or parsed.password is not None:
        raise DownloadError("remote PDF URL contains credentials")
    folder = destination.parent
    if folder.is_symlink() or not folder.is_dir():
        raise DownloadError("destination folder is unavailable or a symlink")
    if destination.is_symlink() or destination.exists():
        raise DownloadError("destination already exists; refusing to overwrite")
    if _safe_pdf_name(destination.name) != destination.name:
        raise DownloadError("destination filename is not a safe PDF name")
    expected_sha256 = (
        expected_sha256.casefold() if expected_sha256 is not None else None
    )
    expected_md5 = expected_md5.casefold() if expected_md5 is not None else None
    if max_bytes is None:
        max_bytes = MAX_PDF_BYTES

    request = urllib.request.Request(
        url,
        headers={
            # Zenodo's file-content endpoint rejects PDF media types with 406;
            # the bytes are still verified against declared size/checksum.
            "Accept": "*/*",
            "User-Agent": USER_AGENT,
        },
    )
    started = time.monotonic()
    temporary: Path | None = None
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            final_url = response.geturl() if hasattr(response, "geturl") else url
            if urllib.parse.urlsplit(final_url).scheme.lower() != "https":
                raise DownloadError("remote redirect left HTTPS")
            status = getattr(response, "status", 200)
            if not isinstance(status, int) or not 200 <= status < 300:
                raise DownloadError(f"remote returned HTTP status {status}")
            headers = getattr(response, "headers", None)
            declared_length = None
            if headers is not None:
                raw_length = headers.get("Content-Length")
                if raw_length is None:
                    raw_length = headers.get("content-length")
                try:
                    declared_length = int(raw_length)
                except TypeError, ValueError:
                    declared_length = None
            if declared_length is not None and declared_length > max_bytes:
                raise DownloadError(
                    f"remote file declares {declared_length} bytes, "
                    f"above the {max_bytes}-byte cap"
                )

            sha256 = hashlib.sha256()
            md5 = hashlib.md5(usedforsecurity=False)
            total = 0
            with tempfile.NamedTemporaryFile(
                dir=folder,
                prefix=".paper-edition-",
                suffix=".tmp",
                delete=False,
            ) as stream:
                temporary = Path(stream.name)
                while True:
                    if time.monotonic() - started > total_timeout:
                        raise DownloadError(
                            "remote download exceeded the total time limit"
                        )
                    chunk = response.read(CHUNK_BYTES)
                    if not chunk:
                        break
                    total += len(chunk)
                    if total > max_bytes:
                        raise DownloadError(
                            f"remote file exceeds the {max_bytes}-byte cap"
                        )
                    sha256.update(chunk)
                    md5.update(chunk)
                    stream.write(chunk)

            actual_sha256 = sha256.hexdigest()
            actual_md5 = md5.hexdigest()
            if total == 0:
                raise DownloadError("remote file is empty")
            if expected_bytes is not None and total != expected_bytes:
                raise DownloadError(f"size {total} != expected {expected_bytes}")
            if expected_sha256 is not None and actual_sha256 != expected_sha256:
                raise DownloadError(
                    f"sha256 {actual_sha256} != expected {expected_sha256}"
                )
            if expected_md5 is not None and actual_md5 != expected_md5:
                raise DownloadError(f"md5 {actual_md5} != expected {expected_md5}")

            os.chmod(temporary, 0o644)
            if destination.is_symlink() or destination.exists():
                raise DownloadError(
                    "destination appeared during download; refusing to overwrite"
                )
            os.replace(temporary, destination)
            temporary = None
            return actual_sha256, actual_md5, total
    except DownloadError:
        raise
    except urllib.error.HTTPError as exc:
        raise DownloadError(f"remote returned HTTP {exc.code}") from None
    except urllib.error.URLError as exc:
        raise DownloadError(f"remote fetch failed: {exc.reason}") from None
    except TimeoutError:
        raise DownloadError("remote fetch timed out") from None
    except http.client.HTTPException as exc:
        raise DownloadError(f"remote response was malformed: {exc}") from None
    except OSError as exc:
        raise DownloadError(f"remote fetch or write failed: {exc}") from None
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def _missing_remote_entry(
    metadata: dict[str, Any],
    remote: RemoteEdition,
    doi: str | None,
    checked_at: str | None,
) -> dict[str, Any]:
    """Public no-local entry shared by read-only and failed apply runs."""
    return _entry(
        "missing_remote",
        expected_sha256=remote.sha256,
        expected_checksum=_checksum_label(remote.sha256, remote.md5),
        remote_url=_sanitize_url(remote.url),
        doi=doi,
        version=_version_for(metadata, remote, remote.name),
        checked_at=checked_at,
    )


def _audit_folder(
    repo_root: Path,
    folder: Path,
    metadata: dict[str, Any],
    metadata_error: str | None,
    *,
    apply: bool,
) -> tuple[dict[str, Any], dict[str, Any] | None]:
    pdfs = _local_pdfs(folder)
    remote_primary, remote_primary_error = _remote_primary(metadata)
    local, local_error = _resolve_local(metadata, pdfs, remote_primary)
    doi = _plain_text(metadata.get("doi"))
    checked_at = _plain_text(metadata.get("checked_at"))
    declared = _declared_primary(metadata)
    action: dict[str, Any] | None = None

    if local is None:
        remote = remote_primary
        files_error = None
        if remote is None:
            remote, files_error = _remote_from_files(metadata, declared)
        if remote is None:
            source_error = local_error or remote_primary_error or files_error
            if source_error is None and metadata_error is not None:
                source_error = metadata_error
            return (
                _entry(
                    "no_source",
                    doi=doi,
                    version=_version_for(metadata, None, None),
                    checked_at=checked_at,
                    error=source_error,
                ),
                None,
            )
        if not apply:
            return (
                _missing_remote_entry(metadata, remote, doi, checked_at),
                None,
            )
        destination = folder / remote.name
        expectations, expectation_error = _remote_expectations(metadata, remote)
        if expectations is None:
            action = {"outcome": "failed", "error": expectation_error}
            return (
                _missing_remote_entry(metadata, remote, doi, checked_at),
                action,
            )
        try:
            download_pdf(
                remote.url,
                destination,
                expected_bytes=(expectations.sizes[0] if expectations.sizes else None),
                expected_sha256=(
                    expectations.sha256[0] if expectations.sha256 else None
                ),
                expected_md5=(expectations.md5[0] if expectations.md5 else None),
            )
        except DownloadError as exc:
            action = {"outcome": "failed", "error": _error_text(exc)}
            return (
                _missing_remote_entry(metadata, remote, doi, checked_at),
                action,
            )
        local, local_error = _resolve_local(
            metadata, _local_pdfs(folder), remote_primary
        )
        if local is None:
            action = {
                "outcome": "failed",
                "error": "downloaded file is unavailable after publication",
            }
            return (
                _missing_remote_entry(metadata, remote, doi, checked_at),
                action,
            )
        action = {
            "outcome": "downloaded",
            "local_pdf": _relative(repo_root, local),
        }

    try:
        actual_sha256, actual_md5, actual_size = _file_digests(local)
    except OSError as exc:
        return (
            _entry(
                "checksum_mismatch",
                local_pdf=_relative(repo_root, local),
                doi=doi,
                version=_version_for(metadata, remote_primary, local.name),
                checked_at=checked_at,
                error=_error_text(exc),
            ),
            action,
        )
    expected = _local_expectations(metadata, local.name, remote_primary)
    reasons = _mismatch_reasons(actual_sha256, actual_md5, actual_size, expected)
    remote_url = None
    if remote_primary is not None:
        remote_url = _sanitize_url(remote_primary.url)
    else:
        entry = _file_entry(metadata, local.name)
        if entry is not None:
            remote_url = _sanitize_url(entry.get("download_url"))
    problems = reasons + [
        value for value in (local_error, remote_primary_error, metadata_error) if value
    ]
    return (
        _entry(
            "checksum_mismatch" if reasons else "current",
            local_pdf=_relative(repo_root, local),
            sha256=actual_sha256,
            size=actual_size,
            expected_sha256=expected.display_sha256,
            expected_checksum=_checksum_label(
                expected.display_sha256, expected.display_md5
            ),
            remote_url=remote_url,
            doi=doi,
            version=_version_for(metadata, remote_primary, local.name),
            checked_at=checked_at,
            error="; ".join(problems) if problems else None,
        ),
        action,
    )


def _record_id_from_metadata(metadata: dict[str, Any]) -> str | None:
    value = metadata.get("record_id")
    if isinstance(value, str) and re.fullmatch(r"[1-9][0-9]*", value.strip()):
        return value.strip()
    if isinstance(value, int) and not isinstance(value, bool) and value > 0:
        return str(value)
    link = metadata.get("zenodo_record")
    if isinstance(link, str):
        text = link.strip()
        if re.fullmatch(r"[1-9][0-9]*", text):
            return text
        match = ZENODO_RECORD_URL_RE.fullmatch(text)
        if match:
            return match.group(1)
    return None


def _fetch_zenodo_record(record_id: str) -> dict[str, Any]:
    url = f"https://zenodo.org/api/records/{record_id}"
    request = urllib.request.Request(
        url,
        headers={"Accept": "application/json", "User-Agent": USER_AGENT},
    )
    with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
        status = getattr(response, "status", 200)
        if not isinstance(status, int) or not 200 <= status < 300:
            raise DownloadError(f"Zenodo returned HTTP status {status}")
        body = response.read(MAX_JSON_BYTES + 1)
    if len(body) > MAX_JSON_BYTES:
        raise DownloadError("Zenodo response exceeds the 2 MiB read cap")
    value = json.loads(body)
    if not isinstance(value, dict):
        raise DownloadError("Zenodo record is not an object")
    return value


def _record_version(record: dict[str, Any]) -> str | None:
    metadata = record.get("metadata")
    if isinstance(metadata, dict):
        return _plain_text(metadata.get("version"))
    return None


def _latest_record_id(record: dict[str, Any], fallback: str) -> str:
    links = record.get("links")
    if isinstance(links, dict):
        for key in ("latest", "latest_html", "version"):
            value = links.get(key)
            if not isinstance(value, str):
                continue
            match = ZENODO_RECORD_URL_RE.fullmatch(value.strip())
            if match:
                return match.group(1)
    current = record.get("id")
    if isinstance(current, str) and re.fullmatch(r"[1-9][0-9]*", current):
        return current
    if isinstance(current, int) and not isinstance(current, bool) and current > 0:
        return str(current)
    return fallback


def _online_entry(record_id: str) -> dict[str, Any]:
    try:
        record = _fetch_zenodo_record(record_id)
        latest_id = _latest_record_id(record, record_id)
        latest_version = _record_version(record) if latest_id == record_id else None
        error = None
        if latest_id != record_id:
            try:
                latest_version = _record_version(_fetch_zenodo_record(latest_id))
            except (
                DownloadError,
                http.client.HTTPException,
                OSError,
                ValueError,
            ) as exc:
                error = _error_text(exc)
        return {
            "record_id": record_id,
            "latest_record_id": latest_id,
            "latest_version": latest_version,
            "is_latest": latest_id == record_id,
            "error": error,
        }
    except (
        DownloadError,
        http.client.HTTPException,
        OSError,
        ValueError,
    ) as exc:
        return {
            "record_id": record_id,
            "latest_record_id": None,
            "latest_version": None,
            "is_latest": None,
            "error": _error_text(exc),
        }


def _online_records(
    metadata_by_folder: dict[str, dict[str, Any]],
) -> dict[str, Any] | None:
    records: dict[str, Any] = {}
    checked: dict[str, dict[str, Any]] = {}
    for folder in sorted(metadata_by_folder):
        record_id = _record_id_from_metadata(metadata_by_folder[folder])
        if record_id is not None:
            if record_id not in checked:
                checked[record_id] = _online_entry(record_id)
            records[folder] = checked[record_id]
    return {"records": records}


def build_payload(
    repo_root: Path = REPO_ROOT,
    *,
    apply: bool = False,
    online: bool = False,
) -> dict[str, Any]:
    """Audit every paper folder and return the paper-editions payload."""
    root = Path(repo_root).resolve()
    entries: dict[str, Any] = {}
    downloads: dict[str, Any] = {}
    metadata_by_folder: dict[str, dict[str, Any]] = {}
    for folder in _paper_folders(root):
        metadata, metadata_error = _load_metadata(folder)
        metadata_by_folder[folder.name] = metadata
        entry, action = _audit_folder(
            root,
            folder,
            metadata,
            metadata_error,
            apply=apply,
        )
        entries[folder.name] = entry
        if action is not None:
            downloads[folder.name] = action
    counts = {status: 0 for status in STATUSES}
    for entry in entries.values():
        counts[entry["status"]] += 1
    payload: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "generated_at": generated_timestamp(),
        "total": len(entries),
        "counts": counts,
        "entries": entries,
        "downloads": downloads or None,
        "online": _online_records(metadata_by_folder) if online else None,
    }
    return payload


def _write_json(path: Path, text: str, repo_root: Path) -> None:
    """Write one JSON artifact under ``data/`` or ``reports/`` only."""
    root = repo_root.resolve()
    resolved = path.resolve()
    try:
        resolved.relative_to(root)
    except ValueError:
        raise SystemExit(f"refusing to write outside the repository: {path}") from None
    if path.is_symlink():
        raise SystemExit(f"refusing to write through a symlink: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def write_outputs(
    repo_root: Path,
    payload: dict[str, Any],
    *,
    report_payload: dict[str, Any] | None = None,
) -> tuple[Path, Path]:
    """Write the stable state and an optional dated action-report payload."""
    root = Path(repo_root).resolve()
    data_path = root / DATA_RELATIVE_PATH
    report_path = dated_report_path(
        "paper_editions", ".json", report_dir=root / "reports"
    )
    stable_text = json.dumps(payload, indent=2, ensure_ascii=False) + "\n"
    report_text = (
        json.dumps(
            report_payload if report_payload is not None else payload,
            indent=2,
            ensure_ascii=False,
        )
        + "\n"
    )
    _write_json(data_path, stable_text, root)
    _write_json(report_path, report_text, root)
    return data_path, report_path


def _summary(payload: dict[str, Any]) -> str:
    counts = payload["counts"]
    parts = [f"{counts[status]} {status}" for status in STATUSES if counts[status]]
    return f"paper editions ({payload['total']}): " + (
        ", ".join(parts) if parts else "none"
    )


def _download_summary(downloads: dict[str, Any]) -> str:
    failed = {
        folder: action
        for folder, action in downloads.items()
        if action.get("outcome") == "failed"
    }
    downloaded = len(downloads) - len(failed)
    lines = [f"downloads: {downloaded} downloaded, {len(failed)} failed"]
    for folder in sorted(failed):
        lines.append(f"  {folder}: {failed[folder].get('error') or 'unknown error'}")
    return "\n".join(lines)


def _online_summary(online: dict[str, Any] | None) -> str:
    if not online:
        return "zenodo: no records checked"
    records = online["records"]
    newer = sum(
        1
        for record in records.values()
        if record.get("latest_record_id")
        and record.get("latest_record_id") != record.get("record_id")
    )
    errors = sum(1 for record in records.values() if record.get("error"))
    return f"zenodo: {len(records)} records checked, {newer} newer, {errors} errors"


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--check",
        action="store_true",
        help="Fail if data/paper-editions.json is stale",
    )
    mode.add_argument(
        "--apply",
        action="store_true",
        help="Download missing remote PDFs and write the stable/dated reports",
    )
    parser.add_argument(
        "--online",
        action="store_true",
        help="Also record Zenodo latest record/version metadata (network)",
    )
    args = parser.parse_args(argv)
    data_path = REPO_ROOT.resolve() / DATA_RELATIVE_PATH

    if args.apply:
        report_payload = build_payload(REPO_ROOT, apply=True, online=args.online)
        stable_payload = {**report_payload, "downloads": None, "online": None}
        stable = stable_generated_at(data_path, stable_payload)
        if stable:
            stable_payload["generated_at"] = stable
        written_data, written_report = write_outputs(
            REPO_ROOT, stable_payload, report_payload=report_payload
        )
        print(_summary(stable_payload))
        if report_payload.get("downloads"):
            print(_download_summary(report_payload["downloads"]))
        print(
            "wrote "
            f"{_relative(REPO_ROOT.resolve(), written_data)} and "
            f"{_relative(REPO_ROOT.resolve(), written_report)}"
        )
        return

    payload = build_payload(REPO_ROOT, apply=False, online=args.online)
    if args.check:
        stable = stable_generated_at(data_path, {**payload, "online": None})
        if data_path.is_symlink() or stable is None:
            raise SystemExit(
                f"paper editions are stale: {_relative(REPO_ROOT.resolve(), data_path)}"
            )
        if args.online:
            report = latest_report("paper_editions_*.json", report_dir=REPO_ROOT / "reports")
            observed = json.loads(report.read_text(encoding="utf-8"))
            if observed.get("online") != payload["online"] or observed.get("entries") != payload["entries"]:
                raise SystemExit("paper edition online observations are stale")
        print(f"checked {_relative(REPO_ROOT.resolve(), data_path)}")
        return

    print(_summary(payload))
    if args.online:
        print(_online_summary(payload["online"]))


if __name__ == "__main__":
    main()
