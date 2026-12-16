"""Regression tests for the paper-edition audit and download pipeline."""

from __future__ import annotations

import hashlib
import io
import json
import sys
import urllib.request
from pathlib import Path

import pytest

# docxology_tools owns the canonical bootstrap.
_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))
import docxology_tools  # noqa: E402, F401

import sync_paper_editions  # noqa: E402

PDF = b"%PDF-1.7\ncurated edition bytes\n"


def _sha256(body: bytes) -> str:
    return hashlib.sha256(body).hexdigest()


def _write_paper(
    root: Path,
    folder: str = "2026_Test",
    *,
    pdf: bytes | None = PDF,
    pdf_name: str = "edition.pdf",
    metadata: dict | None = None,
) -> Path:
    paper = root / "papers" / folder
    paper.mkdir(parents=True)
    if pdf is not None:
        (paper / pdf_name).write_bytes(pdf)
    (paper / "metadata.json").write_text(json.dumps(metadata or {}), encoding="utf-8")
    return paper


def _remote_primary(
    body: bytes,
    *,
    name: str = "edition.pdf",
    record_id: str = "123",
) -> dict:
    return {
        "name": name,
        "url": (f"https://zenodo.org/api/records/{record_id}/files/{name}/content"),
        "version": "1.0",
        "record_id": record_id,
        "bytes": len(body),
        "sha256": _sha256(body),
    }


class FakeResponse:
    """Minimal urlopen response covering headers, redirect and read paths."""

    def __init__(
        self,
        body: bytes,
        url: str,
        *,
        status: int = 200,
        content_length: int | None = None,
    ) -> None:
        self._stream = io.BytesIO(body)
        self._url = url
        self.status = status
        self.headers: dict[str, str] = {}
        if content_length is not None:
            self.headers["Content-Length"] = str(content_length)

    def read(self, size: int = -1) -> bytes:
        return self._stream.read(size)

    def geturl(self) -> str:
        return self._url

    def __enter__(self) -> FakeResponse:
        return self

    def __exit__(self, *args: object) -> bool:
        self._stream.close()
        return False


def test_matching_declared_checksum_is_current(tmp_path: Path) -> None:
    digest = _sha256(PDF)
    _write_paper(
        tmp_path,
        metadata={"primary_pdf": "edition.pdf", "pdf_sha256": digest},
    )

    payload = sync_paper_editions.build_payload(tmp_path)
    entry = payload["entries"]["2026_Test"]

    assert entry["status"] == "current"
    assert entry["local_pdf"] == "papers/2026_Test/edition.pdf"
    assert entry["sha256"] == digest
    assert entry["bytes"] == len(PDF)
    assert entry["expected_sha256"] == digest
    assert entry["expected_checksum"] == f"sha256:{digest}"
    assert entry["error"] is None
    assert payload["counts"]["current"] == 1
    assert payload["total"] == 1


def test_checksum_mismatch_preserves_local_pdf(tmp_path: Path) -> None:
    wrong = "0" * 64
    paper = _write_paper(
        tmp_path,
        metadata={"primary_pdf": "edition.pdf", "pdf_sha256": wrong},
    )

    payload = sync_paper_editions.build_payload(tmp_path, apply=True)
    entry = payload["entries"]["2026_Test"]

    assert entry["status"] == "checksum_mismatch"
    assert entry["sha256"] == _sha256(PDF)
    assert entry["expected_sha256"] == wrong
    assert "sha256" in entry["error"]
    assert (paper / "edition.pdf").read_bytes() == PDF


def test_declared_size_mismatch_is_checksum_mismatch(tmp_path: Path) -> None:
    digest = _sha256(PDF)
    _write_paper(
        tmp_path,
        metadata={
            "primary_pdf": "edition.pdf",
            "files": [
                {
                    "name": "edition.pdf",
                    "size_bytes": len(PDF) + 1,
                    "checksum": f"sha256:{digest}",
                }
            ],
        },
    )

    payload = sync_paper_editions.build_payload(tmp_path)
    entry = payload["entries"]["2026_Test"]

    assert entry["status"] == "checksum_mismatch"
    assert entry["expected_sha256"] == digest
    assert "size" in entry["error"]


def test_md5_files_checksum_is_verified(tmp_path: Path) -> None:
    digest = hashlib.md5(PDF).hexdigest()
    _write_paper(
        tmp_path,
        metadata={
            "primary_pdf": "edition.pdf",
            "files": [
                {
                    "name": "edition.pdf",
                    "size_bytes": len(PDF),
                    "checksum": f"md5:{digest}",
                }
            ],
        },
    )

    payload = sync_paper_editions.build_payload(tmp_path)
    entry = payload["entries"]["2026_Test"]

    assert entry["status"] == "current"
    assert entry["expected_sha256"] is None
    assert entry["expected_checksum"] == f"md5:{digest}"


def test_missing_remote_reports_without_writing(tmp_path: Path) -> None:
    remote = _remote_primary(PDF)
    paper = _write_paper(tmp_path, pdf=None, metadata={"remote_primary_pdf": remote})

    payload = sync_paper_editions.build_payload(tmp_path)
    entry = payload["entries"]["2026_Test"]

    assert entry["status"] == "missing_remote"
    assert entry["local_pdf"] is None
    assert entry["remote_url"] == remote["url"]
    assert entry["expected_sha256"] == remote["sha256"]
    assert not (paper / "edition.pdf").exists()


def test_apply_downloads_and_verifies_sha256(tmp_path: Path, monkeypatch) -> None:
    remote = _remote_primary(PDF)
    paper = _write_paper(tmp_path, pdf=None, metadata={"remote_primary_pdf": remote})
    calls: list[tuple[str, float | None]] = []

    def fake_urlopen(request, timeout=None):
        calls.append((request.full_url, timeout))
        return FakeResponse(PDF, remote["url"], content_length=len(PDF))

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)

    payload = sync_paper_editions.build_payload(tmp_path, apply=True)
    entry = payload["entries"]["2026_Test"]

    assert entry["status"] == "current"
    assert entry["sha256"] == remote["sha256"]
    assert entry["bytes"] == len(PDF)
    assert entry["local_pdf"] == "papers/2026_Test/edition.pdf"
    assert payload["downloads"] == {
        "2026_Test": {
            "outcome": "downloaded",
            "local_pdf": "papers/2026_Test/edition.pdf",
        }
    }
    assert (paper / "edition.pdf").read_bytes() == PDF
    assert len(calls) == 1
    assert calls[0][1] == sync_paper_editions.REQUEST_TIMEOUT_SECONDS

    checked = sync_paper_editions.build_payload(tmp_path)
    assert checked["entries"]["2026_Test"] == entry
    stable_body = {**payload, "downloads": None}
    stable_body.pop("generated_at")
    check_body = {**checked}
    check_body.pop("generated_at")
    assert stable_body == check_body


def test_size_cap_refuses_download(tmp_path: Path, monkeypatch) -> None:
    body = PDF + b"x" * 128
    remote = _remote_primary(body)
    paper = _write_paper(tmp_path, pdf=None, metadata={"remote_primary_pdf": remote})
    monkeypatch.setattr(sync_paper_editions, "MAX_PDF_BYTES", 32)
    monkeypatch.setattr(
        urllib.request,
        "urlopen",
        lambda request, timeout=None: FakeResponse(body, remote["url"]),
    )

    payload = sync_paper_editions.build_payload(tmp_path, apply=True)
    entry = payload["entries"]["2026_Test"]

    assert entry["status"] == "missing_remote"
    assert entry["error"] is None
    assert "cap" in payload["downloads"]["2026_Test"]["error"]
    assert not (paper / "edition.pdf").exists()
    assert not list(paper.glob(".paper-edition-*"))

    checked = sync_paper_editions.build_payload(tmp_path)
    assert checked["entries"]["2026_Test"] == entry
    stable_body = {**payload, "downloads": None}
    stable_body.pop("generated_at")
    check_body = {**checked}
    check_body.pop("generated_at")
    assert stable_body == check_body


def test_symlinked_pdf_is_not_followed(tmp_path: Path) -> None:
    outside = tmp_path / "outside.pdf"
    outside.write_bytes(PDF)
    paper = _write_paper(tmp_path, pdf=None)
    (paper / "edition.pdf").symlink_to(outside)

    payload = sync_paper_editions.build_payload(tmp_path)
    entry = payload["entries"]["2026_Test"]

    assert entry["status"] == "no_source"
    assert entry["local_pdf"] is None
    assert entry["sha256"] is None


def test_no_local_and_no_remote_is_no_source(tmp_path: Path) -> None:
    _write_paper(tmp_path, pdf=None)

    payload = sync_paper_editions.build_payload(tmp_path)
    entry = payload["entries"]["2026_Test"]

    assert entry["status"] == "no_source"
    assert entry["local_pdf"] is None
    assert entry["remote_url"] is None
    assert entry["error"] is None
    assert payload["counts"]["no_source"] == 1


def test_release_file_entry_can_supply_a_remote_source(tmp_path: Path) -> None:
    digest = _sha256(PDF)
    _write_paper(
        tmp_path,
        pdf=None,
        metadata={
            "files": [
                {
                    "name": "release.pdf",
                    "size_bytes": len(PDF),
                    "checksum": f"sha256:{digest}",
                    "download_url": "https://example.org/release.pdf",
                }
            ]
        },
    )

    payload = sync_paper_editions.build_payload(tmp_path)
    entry = payload["entries"]["2026_Test"]

    assert entry["status"] == "missing_remote"
    assert entry["remote_url"] == "https://example.org/release.pdf"
    assert entry["expected_sha256"] == digest


def test_online_audit_does_not_invalidate_offline_registry(tmp_path, monkeypatch):
    monkeypatch.setattr(sync_paper_editions, "REPO_ROOT", tmp_path)
    folder = _write_paper(tmp_path)
    sync_paper_editions.main(["--apply", "--online"])
    registry = tmp_path / "data" / "paper-editions.json"
    report = next((tmp_path / "reports").glob("paper_editions_*.json"))
    assert json.loads(registry.read_bytes())["online"] is None
    evidence = json.loads(report.read_bytes())
    assert evidence["online"] == {"records": {}}
    sync_paper_editions.main(["--check"])
    sync_paper_editions.main(["--check", "--online"])
    evidence["online"] = None
    report.write_text(json.dumps(evidence))
    with pytest.raises(SystemExit, match="online observations are stale"):
        sync_paper_editions.main(["--check", "--online"])
    (folder / "edition.pdf").write_bytes(PDF + b"updated")
    with pytest.raises(SystemExit, match="paper editions are stale"):
        sync_paper_editions.main(["--check"])


def test_write_outputs_creates_stable_and_dated_reports(tmp_path: Path) -> None:
    _write_paper(
        tmp_path,
        metadata={
            "primary_pdf": "edition.pdf",
            "pdf_sha256": _sha256(PDF),
        },
    )
    payload = sync_paper_editions.build_payload(tmp_path)

    root = tmp_path.resolve()
    data_path, report_path = sync_paper_editions.write_outputs(tmp_path, payload)

    assert data_path == root / "data" / "paper-editions.json"
    assert report_path.parent == root / "reports"
    assert report_path.name.startswith("paper_editions_")
    assert report_path.suffix == ".json"
    stable = json.loads(data_path.read_text(encoding="utf-8"))
    assert stable["schema_version"] == "PaperEditions.v1"
    assert stable["entries"]["2026_Test"]["status"] == "current"
    assert data_path.read_text(encoding="utf-8") == report_path.read_text(
        encoding="utf-8"
    )


def test_write_outputs_separates_stable_from_action_report(
    tmp_path: Path,
) -> None:
    _write_paper(
        tmp_path,
        metadata={
            "primary_pdf": "edition.pdf",
            "pdf_sha256": _sha256(PDF),
        },
    )
    stable_payload = sync_paper_editions.build_payload(tmp_path)
    assert stable_payload["downloads"] is None
    action = {
        "outcome": "downloaded",
        "local_pdf": "papers/2026_Test/edition.pdf",
    }
    report_payload = {
        **stable_payload,
        "downloads": {"2026_Test": action},
    }

    data_path, report_path = sync_paper_editions.write_outputs(
        tmp_path, stable_payload, report_payload=report_payload
    )

    stable = json.loads(data_path.read_text(encoding="utf-8"))
    report = json.loads(report_path.read_text(encoding="utf-8"))
    assert stable["downloads"] is None
    assert report["downloads"] == {"2026_Test": action}
    assert stable["entries"] == report["entries"]


def test_local_edition_version_is_scoped_to_the_selected_pdf():
    metadata = {"primary_pdf": "paper.pdf", "version": "1.8.0", "edition_version": "1.0.0"}
    assert sync_paper_editions._version_for(metadata, None, "paper.pdf") == "1.0.0"
    assert sync_paper_editions._version_for(metadata, None, "other.pdf") == "1.8.0"
    assert sync_paper_editions._version_for(metadata, None, None) == "1.8.0"
