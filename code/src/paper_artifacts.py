"""Resolve public paper artifacts without guessing editions or following symlinks.

Git-visible, non-ignored intake files are eligible for local previews; publication
still commits those files before assembling the tracked-only Pages projection.
"""

from __future__ import annotations

import functools
import hashlib
import json
import re
import subprocess
from dataclasses import dataclass, replace
from collections.abc import Callable, Iterable
from pathlib import Path, PurePosixPath
from types import MappingProxyType
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from docxology_tools.scholar_pdf_projection import ProjectedPDF
from urllib.parse import quote

SITE_URL = "https://danielarifriedman.com/"
RAW_ARCHIVE = "https://raw.githubusercontent.com/docxology/docxology/main/"
GITHUB_TREE = "https://github.com/docxology/docxology/tree/main/"


class SourcePaths(frozenset[str]):
    """One Git visibility snapshot, indexed once by canonical paper folder.

    Only names are indexed. Each artifact's current file/link checks still run
    when loading resources, and a new Git snapshot gets a new index.
    """

    def __new__(cls, paths):
        instance = super().__new__(cls, paths)
        grouped = {}
        for name in sorted(instance):
            parts = name.split("/", 2)
            if len(parts) == 3 and parts[0] == "papers":
                grouped.setdefault("/".join(parts[:2]), []).append(name)
        instance._paper_paths = MappingProxyType(
            {k: tuple(v) for k, v in grouped.items()}
        )
        return instance

    def paper_paths(self, folder: str) -> tuple[str, ...]:
        return self._paper_paths.get(folder, ())


def source_paths(repo_root: Path) -> SourcePaths:
    result = subprocess.run(
        ["git", "ls-files", "-co", "--exclude-standard", "-z"],
        cwd=repo_root,
        check=True,
        capture_output=True,
        timeout=15,
        stdin=subprocess.DEVNULL,
    )
    return SourcePaths(
        name for name in result.stdout.decode("utf-8").split("\0") if name
    )


def encoded_path(path: str) -> str:
    return "/".join(quote(part, safe="") for part in PurePosixPath(path).parts)


def is_current_paper_full_text(path: Path) -> bool:
    """Return whether *path* is a current ``papers/<folder>/full_text.md``."""
    return (
        len(path.parts) == 3
        and path.parts[0] == "papers"
        and path.name == "full_text.md"
    )


@functools.lru_cache(maxsize=64)
def _media_plane_config_for_file(path: Path, modified_ns: int) -> tuple[str, bool]:
    del modified_ns  # cache key only; the file content is the authoritative value
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return "", False
    if not isinstance(payload, dict):
        return "", False
    base = payload.get("base_url")
    if (
        not isinstance(base, str)
        or not re.fullmatch(r"https://[A-Za-z0-9.-]+(?:/[A-Za-z0-9._~/-]*)?", base)
        or base.endswith("/")
    ):
        return "", False
    # The flag is explicit and strict: a malformed or truthy non-boolean value
    # must not silently move current paper text off the main site.
    return base, payload.get("full_text") is True


def _media_plane_config(repo_root: Path) -> tuple[str, bool]:
    """Return ``(base_url, current_full_text_enabled)`` for this checkout."""
    path = repo_root / "data" / "media-plane.json"
    try:
        modified_ns = path.stat().st_mtime_ns
    except OSError:
        return "", False
    return _media_plane_config_for_file(path, modified_ns)


def media_plane_base(repo_root: Path) -> str:
    """Return a reviewed HTTPS media-plane base URL, or an empty string.

    The config is optional so isolated test repositories and historical
    checkouts continue to resolve local PDFs. Production enables the split by
    committing ``data/media-plane.json``. Parsing is cached by file mtime so a
    single SEO pass does not decode the config once per page.
    """
    return _media_plane_config(repo_root)[0]


def media_plane_full_text_enabled(repo_root: Path) -> bool:
    """Return whether current paper full text is routed to the media plane.

    Routing requires both a reviewed base URL and the explicit boolean in
    ``data/media-plane.json``; without a working URL the current text remains
    a local Pages file instead of being omitted.
    """
    return _media_plane_config(repo_root)[1]


@functools.lru_cache(maxsize=8)
def _reviewed_pdfs(registry: Path, modified_ns: int) -> frozenset[Path]:
    del modified_ns  # Invalidate the selection when the audit writer updates the file.
    entries = json.loads(registry.read_text(encoding="utf-8"))["entries"]
    return frozenset(
        Path(entry["local_pdf"])
        for entry in entries.values()
        if entry["status"] == "current" and entry.get("local_pdf")
    )


def current_media_plane_pdf_paths(repo_root: Path) -> frozenset[Path] | None:
    """Use the same reviewed editions for URL generation and Pages assembly.

    Older checkouts without a registry retain their original PDF routes. An
    empty selection in an existing registry never publishes every archive.
    """
    registry = repo_root / "data" / "paper-editions.json"
    try:
        modified_ns = registry.stat().st_mtime_ns
    except FileNotFoundError:
        return None
    return _reviewed_pdfs(registry, modified_ns)


@functools.lru_cache(maxsize=8)
def _reserved_media_pdfs(path: Path, modified_ns: int) -> frozenset[Path] | None:
    del modified_ns
    config = json.loads(path.read_text(encoding="utf-8"))
    if "pdf_paths" not in config:
        return None  # Legacy configurations route every reviewed PDF.
    names = config["pdf_paths"]
    if not isinstance(names, list) or not names:
        raise ValueError("Expected a nonempty media PDF reservation list")
    reserved = set()
    for name in names:
        if not isinstance(name, str):
            raise ValueError("Expected a media PDF path")
        item = Path(name)
        if (
            len(item.parts) < 3
            or item.parts[0] != "papers"
            or item.suffix.lower() != ".pdf"
            or item.as_posix() != name
            or ".." in item.parts
            or "\\" in name
            or item in reserved
        ):
            raise ValueError(f"Invalid or duplicate media PDF path: {name!r}")
        reserved.add(item)
    return frozenset(reserved)


def reserved_media_pdfs(repo_root: Path) -> frozenset[Path] | None:
    """Previously published PDF paths survive changes to the current edition."""
    if not media_plane_base(repo_root):
        return None
    path = repo_root / "data" / "media-plane.json"
    return _reserved_media_pdfs(path, path.stat().st_mtime_ns)


def main_site_pdf(repo_root: Path, relative: Path) -> bool:
    """New reviewed local editions use the main site's spare capacity."""
    reserved = reserved_media_pdfs(repo_root)
    if reserved is None:
        return False
    current = current_media_plane_pdf_paths(repo_root)
    if current is None:
        raise ValueError("Reserved PDF routes require a paper edition registry")
    return relative in current and relative not in reserved


def paper_media_url(repo_root: Path, path: Path) -> str:
    """Return the public URL for a paper PDF or current full text.

    Reserved PDFs keep their media URLs after an edition change. Only selected
    PDF files and the exact current
    ``papers/<folder>/full_text.md`` participate, and full text also requires
    the explicit routing flag. Historical ``full_text_*`` variants are never
    media-routed, and Scholar alias PDFs under ``works/`` remain local because
    their exact routes are part of their respective contracts.
    """
    suffix = path.suffix.lower()
    if suffix not in {".pdf", ".md"} or (
        suffix == ".md" and path.name != "full_text.md"
    ):
        return ""
    if not path.is_file():
        return ""
    try:
        relative = path.resolve().relative_to(repo_root.resolve())
    except (OSError, ValueError):
        return ""
    if not relative.as_posix().startswith("papers/"):
        return ""
    base, full_text_enabled = _media_plane_config(repo_root)
    if not base:
        return ""
    if suffix == ".pdf":
        reserved = reserved_media_pdfs(repo_root)
        if reserved is not None and relative in reserved:
            return f"{base}/{encoded_path(relative.as_posix())}"
        current = current_media_plane_pdf_paths(repo_root)
        if current is not None and relative not in current:
            return RAW_ARCHIVE + encoded_path(relative.as_posix())
        if main_site_pdf(repo_root, relative):
            return ""
    if suffix == ".md" and not (
        full_text_enabled and is_current_paper_full_text(relative)
    ):
        return ""
    return f"{base}/{encoded_path(relative.as_posix())}"


def source_file(
    repo_root: Path, relative_path: str, visible_paths: frozenset[str] | None = None
) -> Path | None:
    """A regular public source file; authoritative reads must reject symlinks."""
    root = repo_root.resolve()
    rel = PurePosixPath(relative_path)
    if (
        rel.is_absolute()
        or not rel.parts
        or any(part in {".", ".."} for part in rel.parts)
        or "\\" in relative_path
    ):
        raise ValueError(f"Invalid public source path: {relative_path!r}")
    if any(
        (root / Path(*rel.parts[:i])).is_symlink() for i in range(1, len(rel.parts) + 1)
    ):
        raise ValueError(f"Symlinked public source: {relative_path!r}")
    path = root / Path(*rel.parts)
    if not path.is_file():
        return None
    if path.stat().st_nlink != 1:
        raise ValueError(f"Hardlinked public source: {relative_path!r}")
    visible = source_paths(root) if visible_paths is None else visible_paths
    return path if rel.as_posix() in visible else None


def read_source_text(
    path: Path, *, limit: int, reader: Callable[..., str] | None = None
) -> str:
    """Read eligible source text strictly and within its byte boundary.

    Callers still own current source eligibility checks. A supplied reader may
    reuse a version-aware text observation, but cannot waive the byte/type gate.
    """
    if path.stat().st_size > limit:
        raise ValueError(f"Oversized public source input: {path}")
    if reader is None:
        with path.open("rb") as stream:
            raw = stream.read(limit + 1)
        if len(raw) > limit:
            raise ValueError(f"Oversized public source input: {path}")
        text = raw.decode("utf-8")
    else:
        text = reader(path, limit=limit)
    if not isinstance(text, str):
        raise TypeError("Public source reader must return text")
    if len(text.encode("utf-8")) > limit:
        raise ValueError(f"Oversized public source input: {path}")
    return text


@dataclass(frozen=True)
class RemotePrimaryPDF:
    """An explicitly reviewed edition hosted at one exact Zenodo record."""

    name: str
    url: str
    version: str
    record_id: str
    bytes: int
    sha256: str

    def __post_init__(self) -> None:
        if (
            not isinstance(self.name, str)
            or not self.name.lower().endswith(".pdf")
            or "/" in self.name
            or "\\" in self.name
            or re.search(r"[\x00-\x1f\x7f]", self.name)
            or not isinstance(self.version, str)
            or not self.version.strip()
            or re.search(r"[\x00-\x1f\x7f]", self.version)
            or not isinstance(self.record_id, str)
            or not re.fullmatch(r"[1-9][0-9]*", self.record_id)
            or isinstance(self.bytes, bool)
            or not isinstance(self.bytes, int)
            or self.bytes <= 0
            or not isinstance(self.sha256, str)
            or not re.fullmatch(r"[0-9a-fA-F]{64}", self.sha256)
        ):
            raise ValueError("Invalid remote primary PDF identity or integrity metadata")
        encoded = quote(self.name, safe="")
        permitted = {
            f"https://zenodo.org/records/{self.record_id}/files/{encoded}",
            f"https://zenodo.org/api/records/{self.record_id}/files/{encoded}/content",
        }
        if not isinstance(self.url, str) or self.url not in permitted:
            raise ValueError("Remote primary PDF requires its exact versioned Zenodo URL")

    @classmethod
    def from_value(cls, value: object) -> RemotePrimaryPDF:
        fields = ("name", "url", "version", "record_id", "bytes", "sha256")
        if not isinstance(value, dict) or not all(key in value for key in fields):
            raise ValueError("Remote primary PDF declaration requires all edition fields")
        return cls(**{key: value[key] for key in fields})

    def verified_copies(self, pdfs: Iterable[Path]) -> frozenset[Path]:
        """Identify local copies by exact bytes, independently of the archive filename."""
        copies = set()
        for pdf in pdfs:
            if pdf.is_symlink() or not pdf.is_file():
                continue
            info = pdf.stat()
            if info.st_nlink != 1 or info.st_size != self.bytes:
                continue
            with pdf.open("rb") as stream:
                if hashlib.file_digest(stream, "sha256").hexdigest() == self.sha256.lower():
                    copies.add(pdf)
        return frozenset(copies)


@dataclass(frozen=True)
class ReleasePDF:
    """A PDF linked from its publisher's exact GitHub release."""

    url: str
    bytes: int
    label: str
    doi: str


@dataclass(frozen=True)
class PaperResources:
    repo_root: Path
    docs_path: str = ""
    folder: Path | None = None
    metadata: dict | None = None
    files: tuple[Path, ...] = ()
    pdfs: tuple[Path, ...] = ()
    primary_pdf: Path | None = None
    primary_basis: str = ""
    selection_issue: str = ""
    extraction_source: str = ""
    remote_primary_pdf: RemotePrimaryPDF | None = None
    scholar_pdf: ProjectedPDF | None = None
    verified_copies: frozenset[Path] = frozenset()

    @classmethod
    def load(
        cls,
        repo_root: Path,
        docs_path: str,
        visible_paths: frozenset[str] | None = None,
        *,
        read_text: Callable[..., str] | None = None,
    ) -> PaperResources:
        resources = cls._load(repo_root, docs_path, visible_paths, read_text=read_text)
        from docxology_tools.scholar_pdf_projection import projection_for_resources

        projection = projection_for_resources(resources, visible_paths, read_text=read_text)
        return replace(resources, scholar_pdf=projection) if projection else resources

    @classmethod
    def _load(
        cls,
        repo_root: Path,
        docs_path: str,
        visible_paths: frozenset[str] | None = None,
        *,
        read_text: Callable[..., str] | None = None,
    ) -> PaperResources:
        root = repo_root.resolve()
        if not docs_path:
            return cls(root)
        # Accept exactly one canonical paper folder, with an optional final slash.
        clean = docs_path.rstrip("/")
        if not re.fullmatch(r"papers/\d{4}_[^/\\]+", clean) or "\0" in clean:
            raise ValueError(f"Invalid paper-folder path: {docs_path!r}")
        folder = root / clean
        if any(p.is_symlink() for p in (root / "papers", folder)):
            raise ValueError(f"Symlinked paper-folder path: {docs_path!r}")
        if not folder.is_dir():
            return cls(root)
        visible = source_paths(root) if visible_paths is None else visible_paths
        files = []
        candidates = (
            visible.paper_paths(clean)
            if isinstance(visible, SourcePaths)
            else sorted(visible)
        )
        for name in candidates:
            if not name.startswith(clean + "/"):
                continue
            rel = PurePosixPath(name)
            if rel.is_absolute() or any(part in {".", ".."} for part in rel.parts):
                continue
            path = root / name
            # Reject every symlink ancestor, including image subdirectories.
            if any(
                (root / Path(*rel.parts[:i])).is_symlink()
                for i in range(1, len(rel.parts) + 1)
            ):
                continue
            if path.is_file():
                if path.stat().st_nlink != 1:
                    raise ValueError(f"Hardlinked paper source: {name!r}")
                files.append(path)
        if not files:
            return cls(root)
        meta_path = folder / "metadata.json"
        meta = (
            json.loads(read_source_text(meta_path, limit=32 * 1024 * 1024, reader=read_text))
            if meta_path in files
            else {}
        )
        if not isinstance(meta, dict):
            raise ValueError(f"Paper metadata must be an object: {meta_path}")
        pdfs = tuple(
            path
            for path in files
            if path.parent == folder and path.suffix.lower() == ".pdf"
        )
        primary = None
        basis = issue = extracted = ""
        full_text = folder / "full_text.md"
        if full_text in files:
            with full_text.open(encoding="utf-8") as stream:
                header = stream.read(4096)
            match = re.search(r"^> Extracted from `([^`\n]+)`\s*$", header, re.M)
            extracted = match.group(1) if match else ""
        if explicit := meta.get("primary_pdf"):
            primary = next((p for p in pdfs if p.name == explicit), None)
            if primary is None:
                raise ValueError(f"Unavailable primary_pdf {explicit!r} in {clean}")
            basis = "declared primary"
            if extracted and extracted != primary.name:
                issue = f"The extracted text comes from {extracted}, while the declared primary PDF is {primary.name}."
        elif extracted:
            primary = next((p for p in pdfs if p.name == extracted), None)
            if primary:
                basis = "extracted-text source"
            elif pdfs:
                issue = (
                    "The extracted text names a PDF that is unavailable in this folder."
                )
        elif len(pdfs) == 1:
            primary, basis = pdfs[0], "only archived PDF"
        remote = None
        copies = frozenset()
        if meta.get("remote_primary_pdf") is not None:
            remote = RemotePrimaryPDF.from_value(meta["remote_primary_pdf"])
            copies = remote.verified_copies(pdfs)
            primary = None
            basis = "declared remote edition"
            issue = f"Current PDF version {remote.version} is hosted at Zenodo."
            if pdfs and not copies:
                issue += " Local PDFs remain preserved historical archives."
            if full_text in files:
                issue += (
                    " Extracted text retains its own source provenance;"
                    " a matching filename does not establish edition identity."
                )
        return cls(
            root,
            clean + "/",
            folder,
            meta,
            tuple(files),
            pdfs,
            primary,
            basis,
            issue,
            extracted,
            remote,
            verified_copies=copies,
        )

    def file(self, name: str) -> Path | None:
        if self.folder is None:
            return None
        path = self.folder / name
        return path if path in self.files else None

    @property
    def readme(self) -> Path | None:
        return self.file("README.md")

    @property
    def skill(self) -> Path | None:
        return self.file("SKILL.md")

    @property
    def full_text(self) -> Path | None:
        return self.file("full_text.md")

    @property
    def primary_pdf_url(self) -> str:
        if self.remote_primary_pdf:
            return self.remote_primary_pdf.url
        if self.scholar_pdf:
            return self.scholar_pdf.url
        return self.absolute_url(self.primary_pdf) if self.primary_pdf else ""

    @property
    def release_pdfs(self) -> tuple[ReleasePDF, ...]:
        """Read checksum-bound PDF links from the recorded publisher's releases."""
        metadata = self.metadata or {}
        repo = metadata.get("github_repo")
        files = metadata.get("files")
        if (
            not isinstance(repo, str)
            or not re.fullmatch(r"[A-Za-z0-9_-]+/[A-Za-z0-9_.-]+", repo)
            or repo.rsplit("/", 1)[-1] in {".", ".."}
            or not isinstance(files, list)
        ):
            return ()
        prefix = f"https://github.com/{repo}/releases/download/"
        local_names = {pdf.name for pdf in self.pdfs}
        pdfs = {}
        for item in files:
            if not isinstance(item, dict):
                continue
            name, url = item.get("name"), item.get("download_url")
            size, checksum = item.get("size_bytes"), item.get("checksum")
            if (
                not isinstance(name, str)
                or not re.fullmatch(r"[A-Za-z0-9_. -]+\.pdf", name, re.I)
                or name in local_names
                or not isinstance(url, str)
                or not url.startswith(prefix)
                or isinstance(size, bool)
                or not isinstance(size, int)
                or size <= 0
                or not isinstance(checksum, str)
                or not re.fullmatch(r"sha256:[a-fA-F0-9]{64}", checksum)
            ):
                continue
            tag, separator, filename = url.removeprefix(prefix).partition("/")
            if (
                not separator
                or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", tag)
                or filename != quote(name, safe="")
            ):
                continue
            label = item.get("edition_label")
            doi = item.get("edition_doi")
            pdfs[url] = ReleasePDF(
                url,
                size,
                label if isinstance(label, str) and label.strip() else name,
                doi
                if isinstance(doi, str) and re.fullmatch(r"10\.5281/zenodo\.[0-9]+", doi)
                else "",
            )
        return tuple(pdfs.values())

    @property
    def images(self) -> tuple[Path, ...]:
        return (
            tuple(
                p
                for p in self.files
                if p.parent == self.folder / "images"
                and p.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".webp"}
            )
            if self.folder
            else ()
        )

    @property
    def historical_image_source(self) -> dict[str, str] | None:
        """Resolve only an explicitly bound historical gallery, without guessing."""
        evidence = self.file("source_evidence.json")
        if not self.images or evidence is None:
            return None
        with evidence.open("rb") as stream:
            raw = stream.read(65537)
        if len(raw) > 65536:
            raise ValueError("Historical image evidence exceeds its bounded reader")
        payload = json.loads(raw)
        if not isinstance(payload, dict) or not isinstance(payload.get("historical_sources", []), list):
            raise ValueError("Invalid historical image evidence")
        bindings = [
            entry for entry in payload.get("historical_sources", [])
            if isinstance(entry, dict) and "images" in entry
        ]
        if not bindings:
            return None
        if len(bindings) != 1 or bindings[0]["images"] != "images/":
            raise ValueError("Historical image archive requires one exact images/ binding")
        source = bindings[0]
        for field, suffix in (("file", ".md"), ("source_pdf", ".pdf")):
            name = source.get(field)
            if (
                not isinstance(name, str) or not name.lower().endswith(suffix)
                or "/" in name or "\\" in name or re.search(r"[\x00-\x1f\x7f]", name)
            ):
                raise ValueError("Historical image source requires plain document filenames")
        edition, digest = source.get("edition"), source.get("sha256")
        if (
            not isinstance(edition, str) or not edition.strip()
            or re.search(r"[\x00-\x1f\x7f]", edition)
            or not isinstance(digest, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", digest)
        ):
            raise ValueError("Historical image source requires an edition and extraction SHA-256")
        extraction = self.file(source["file"])
        if extraction is None:
            raise ValueError("Historical image extraction is unavailable")
        with extraction.open("rb") as stream:
            text = stream.read(32 * 1024 * 1024 + 1)
        if len(text) > 32 * 1024 * 1024 or hashlib.sha256(text).hexdigest() != digest.casefold():
            raise ValueError("Historical image extraction no longer matches its SHA-256")
        return {key: source[key] for key in ("file", "source_pdf", "edition")}

    @property
    def github_url(self) -> str:
        return (
            GITHUB_TREE + encoded_path(self.docs_path.rstrip("/"))
            if self.folder
            else ""
        )

    def url(self, path: Path, prefix: str = "../") -> str:
        if path not in self.files:
            raise ValueError("Only eligible paper files can be linked")
        if media_url := paper_media_url(self.repo_root, path):
            return media_url
        return prefix + encoded_path(path.relative_to(self.repo_root).as_posix())

    def absolute_url(self, path: Path) -> str:
        return self.url(path, SITE_URL)

    @property
    def docs_url(self) -> str:
        return (
            "../" + encoded_path(self.docs_path.rstrip("/")) + "/"
            if self.folder
            else ""
        )

    @property
    def archive_documents(self) -> tuple[dict, ...]:
        """Reviewed supporting source downloads, separate from hosted PDFs."""
        from docxology_tools.archive_projection import declared_archives

        return tuple(
            item
            for name, item in declared_archives(self.repo_root).items()
            if str(Path(name).parent) + "/" == self.docs_path
        )
