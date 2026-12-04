"""Regression tests for deterministic bibliography source visibility."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

# docxology_tools owns the canonical bootstrap; this locate makes the package importable.
_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))


from docxology_tools.biblio_table import BiblioRow  # noqa: E402
from docxology_tools.citation_metadata import publication_chronology  # noqa: E402
from export_bibliography import row_to_work, source_paths  # noqa: E402


def _init_git_fixture(root: Path) -> None:
    for args in (
        ["git", "init", "-q"],
        ["git", "config", "user.email", "test@example.invalid"],
        ["git", "config", "user.name", "Test"],
    ):
        subprocess.run(args, cwd=root, check=True)


def test_ignored_paper_images_cannot_change_the_work_projection(tmp_path: Path):
    _init_git_fixture(tmp_path)
    paper = tmp_path / "papers" / "2026_Example"
    paper.mkdir(parents=True)
    (tmp_path / ".gitignore").write_text("papers/*/images/\n", encoding="utf-8")
    (paper / "README.md").write_text("# Example\n", encoding="utf-8")
    subprocess.run(
        ["git", "add", ".gitignore", "papers/2026_Example/README.md"],
        cwd=tmp_path,
        check=True,
    )
    subprocess.run(["git", "commit", "-qm", "fixture"], cwd=tmp_path, check=True)
    images = paper / "images"
    images.mkdir()
    (images / "page1.png").write_bytes(b"ignored derivative")

    row = BiblioRow(
        1,
        "2026",
        "🧠",
        "Paper",
        "Example",
        "Venue",
        "https://example.test",
        "[docs](../papers/2026_Example/)",
    )
    visible = source_paths(tmp_path)
    assert "papers/2026_Example/images/page1.png" not in visible
    work = row_to_work(row, visible_source_paths=visible)
    assert work.has_readme is True
    assert work.has_images is False

    # A new non-ignored source file remains visible before staging so intake
    # previews remain useful without reintroducing ignored local artifacts.
    (paper / "full_text.md").write_text("source text\n", encoding="utf-8")
    refreshed = row_to_work(row, visible_source_paths=source_paths(tmp_path))
    assert refreshed.has_full_text is True
    assert refreshed.full_text_url == "/papers/2026_Example/full_text.md"


def test_work_projection_uses_reviewed_publication_chronology():
    doi = "10.5281/zenodo.1000000"
    row = BiblioRow(
        1,
        "2026",
        "🧠",
        "Paper",
        "Example",
        "Zenodo",
        f"[{doi}](https://doi.org/{doi})",
        "",
    )
    registry = {"identifiers": {"1": {"citation_key": "Example001", "status": "active"}}}
    metadata = {
        "doi": doi,
        "artifact_doi": "10.5281/zenodo.1000001",
        "publication_date": "2026-10-14",
        "resource_type": {"type": "publication"},
        "citation_metadata": {"doi": doi, "publication_date": "2025-11"},
        "updated_at": "2026-12-02T12:30:00Z",
    }
    work = row_to_work(
        row,
        visible_source_paths=frozenset(),
        registry=registry,
        metadata=metadata,
    )
    assert work.year == 2026
    assert work.publication_date == "2025-11"
    assert work.latest_update_date == "2026-10-14"


def test_selected_edition_does_not_invent_initial_day_or_update():
    doi = "10.5281/zenodo.1000000"
    work = {"citation_key": "Example001", "year": 2026, "doi": doi}
    metadata = {
        "doi": doi,
        "record_id": "1000001",
        "publication_date": "2026-11-19",
        "resource_type": {"type": "publication"},
        "checked_at": "2026-12-03",
    }
    assert publication_chronology(work, metadata) == ("2026", None)
    assert publication_chronology(
        work,
        {**metadata, "resource_type": {"type": "software"}},
        {
            "identity": doi,
            "initial": {"date": "2026-10", "source_url": "https://example.test/first"},
            "updates": [{"date": "2026-11", "source_url": "https://example.test/revised"}],
        },
    ) == ("2026-10", "2026-11")


def test_unknown_or_mismatched_publication_metadata_does_not_supply_dates():
    work = {"citation_key": "Example001", "year": "n.d.", "doi": "10.5281/zenodo.1000000"}
    assert publication_chronology(
        work, {"doi": "10.5281/zenodo.1000001", "publication_date": "2026-02-20"}
    ) == (None, None)
    assert publication_chronology(
        work, {"doi": work["doi"], "publication_date": "2026-02-30"}
    ) == (None, None)
