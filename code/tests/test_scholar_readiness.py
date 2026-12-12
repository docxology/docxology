"""Measured Scholar prerequisites cannot imply inclusion or follow private aliases."""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys

import pytest

_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))

from docxology_tools.scholar_readiness import (  # noqa: E402
    PDF_BYTE_LIMIT,
    build_report,
    render_markdown,
)


def fixture(root, *, pdf=True, size=20):
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    (root / "data").mkdir()
    (root / "works").mkdir()
    folder = root / "papers/2026_Example"
    folder.mkdir(parents=True)
    work = {
        "citation_key": "Example",
        "title": "An example",
        "type": "Paper",
        "docs_path": "papers/2026_Example/",
    }
    (root / "data/works.json").write_text(json.dumps({"works": [work]}))
    tags = '<meta name="citation_title" content="An example"><meta name="citation_author" content="A. Author"><meta name="citation_publication_date" content="2026">'
    if pdf:
        (folder / "paper.pdf").write_bytes(b"x" * size)
        tags += '<meta name="citation_pdf_url" content="https://danielarifriedman.com/papers/2026_Example/paper.pdf">'
    (root / "works/Example.html").write_text(
        "<html><head>" + tags + "</head><body>Summary</body></html>"
    )
    return folder


def test_directory_gap_and_hash_bound_measurements(tmp_path):
    fixture(tmp_path)
    report = build_report(tmp_path)
    row = report["works"][0]
    assert row["blockers"] == ["pdf_directory_differs_from_abstract"]
    assert row["primary_pdf"]["bytes"] == 20
    assert len(row["primary_pdf"]["sha256"]) == 64
    assert "searchable_pdf" in row["unverified_requirements"]
    assert not report["indexing_verified"] and not report["network_checked"]
    assert build_report(tmp_path) == report
    assert "do not establish Scholar inclusion" in render_markdown(report)


@pytest.mark.parametrize(
    "size,oversized", [(PDF_BYTE_LIMIT, False), (PDF_BYTE_LIMIT + 1, True)]
)
def test_size_boundary(tmp_path, size, oversized):
    fixture(tmp_path, size=size)
    row = build_report(tmp_path)["works"][0]
    assert ("pdf_exceeds_byte_limit" in row["blockers"]) is oversized


def test_missing_pdf_and_body_or_comment_tags(tmp_path):
    fixture(tmp_path, pdf=False)
    (tmp_path / "works/Example.html").write_text(
        '<head><!-- <meta name="citation_author" content="Fake"> --></head><body><meta name="citation_title" content="Fake"></body>'
    )
    blockers = build_report(tmp_path)["works"][0]["blockers"]
    assert "no_selected_local_pdf" in blockers
    assert (
        "missing_citation_author" in blockers and "missing_citation_title" in blockers
    )


@pytest.mark.parametrize(
    "kind,scope",
    [("Paper", "individual_work"), ("Course", "course"), ("Series", "series")],
)
def test_individual_scopes_require_an_author_even_with_an_editor_tag(
    tmp_path, kind, scope
):
    fixture(tmp_path, pdf=False)
    dataset = tmp_path / "data/works.json"
    works = json.loads(dataset.read_text())
    works["works"][0].update(type=kind, contributor_role="author")
    dataset.write_text(json.dumps(works))
    page = tmp_path / "works/Example.html"
    page.write_text(
        page.read_text().replace(
            'name="citation_author"', 'name="citation_editor"'
        )
    )
    report = build_report(tmp_path)
    row = report["works"][0]
    assert row["citation_scope"] == scope
    assert "missing_citation_author" in row["blockers"]
    assert "missing_citation_editor" not in row["blockers"]
    assert report["summary"]["blockers"]["missing_citation_author"] == 1


def test_non_book_editor_role_never_replaces_an_author(tmp_path):
    fixture(tmp_path, pdf=False)
    dataset = tmp_path / "data/works.json"
    works = json.loads(dataset.read_text())
    works["works"][0].update(type="Paper", contributor_role="editor")
    dataset.write_text(json.dumps(works))
    page = tmp_path / "works/Example.html"
    page.write_text(
        page.read_text().replace(
            'name="citation_author"', 'name="citation_editor"'
        )
    )
    row = build_report(tmp_path)["works"][0]
    assert row["citation_scope"] == "individual_work"
    assert "missing_citation_author" in row["blockers"]
    assert "missing_citation_editor" not in row["blockers"]


def test_edited_book_accepts_its_editor_as_the_responsible_citation_role(tmp_path):
    fixture(tmp_path, pdf=False)
    dataset = tmp_path / "data/works.json"
    works = json.loads(dataset.read_text())
    works["works"][0].update(type="Book", contributor_role="editor")
    dataset.write_text(json.dumps(works))
    page = tmp_path / "works/Example.html"
    page.write_text(
        page.read_text().replace(
            'name="citation_author"', 'name="citation_editor"'
        )
    )
    report = build_report(tmp_path)
    row = report["works"][0]
    assert row["citation_scope"] == "edited_book"
    assert "missing_citation_author" not in row["blockers"]
    assert "missing_citation_editor" not in row["blockers"]
    assert "missing_citation_author" not in report["summary"]["blockers"]


def test_edited_book_without_editor_tag_blocks_the_responsible_role(tmp_path):
    fixture(tmp_path, pdf=False)
    dataset = tmp_path / "data/works.json"
    works = json.loads(dataset.read_text())
    works["works"][0].update(type="Book", contributor_role="editor")
    dataset.write_text(json.dumps(works))
    row = build_report(tmp_path)["works"][0]
    assert row["citation_scope"] == "edited_book"
    assert "missing_citation_editor" in row["blockers"]
    assert "missing_citation_author" not in row["blockers"]


@pytest.mark.parametrize(
    "key,reason",
    [
        (
            "Friedman2021Disinforge157",
            "The linked Science feature is the containing work (#158)",
        ),
        (
            "Friedman2017OsteopathyVariableVariabilityHealth163",
            "The Cranial Letter 70(4)",
        ),
        (
            "Friedman2016CellsMechanobiologyOsteopathy164",
            "The Cranial Letter 69(1)",
        ),
    ],
)
def test_report_explains_missing_primary_citation_evidence(tmp_path, key, reason):
    fixture(tmp_path, pdf=False)
    dataset = tmp_path / "data/works.json"
    works = json.loads(dataset.read_text())
    works["works"][0]["citation_key"] = key
    dataset.write_text(json.dumps(works))
    (tmp_path / f"works/{key}.html").write_text("<head><title>Work</title></head>")
    report = build_report(tmp_path)
    assert report["summary"]["blockers"]["missing_citation_title"] == 1
    assert report["summary"]["blockers"]["citation_source_evidence_unverified"] == 1
    assert reason in render_markdown(report)


def test_ambiguous_pdf_is_never_guessed(tmp_path):
    folder = fixture(tmp_path)
    (folder / "second.pdf").write_bytes(b"other")
    row = build_report(tmp_path)["works"][0]
    assert row["primary_pdf"] is None
    assert "no_selected_local_pdf" in row["blockers"]


def test_whitespace_only_citation_fields_are_missing(tmp_path):
    fixture(tmp_path)
    page = tmp_path / "works/Example.html"
    page.write_text(page.read_text().replace('content="A. Author"', 'content=" &#9; "'))
    assert "missing_citation_author" in build_report(tmp_path)["works"][0]["blockers"]


@pytest.mark.parametrize(
    "field",
    ["citation_title", "citation_publication_date", "citation_doi", "citation_pdf_url"],
)
def test_duplicate_singleton_metadata_is_blocked(tmp_path, field):
    fixture(tmp_path)
    page = tmp_path / "works/Example.html"
    extra = f'<meta name="{field}" content="Duplicate">'
    if field == "citation_doi":
        extra *= 2
    page.write_text(page.read_text().replace("</head>", extra + "</head>"))
    assert f"duplicate_{field}" in build_report(tmp_path)["works"][0]["blockers"]


def test_catalogued_doi_requires_nonempty_doi_tag(tmp_path):
    fixture(tmp_path)
    dataset = tmp_path / "data/works.json"
    works = json.loads(dataset.read_text())
    works["works"][0]["doi"] = "10.1234/example"
    dataset.write_text(json.dumps(works))
    assert "missing_citation_doi" in build_report(tmp_path)["works"][0]["blockers"]
    page = tmp_path / "works/Example.html"
    page.write_text(
        page.read_text().replace(
            "</head>", '<meta name="citation_doi" content="10.1234/example"></head>'
        )
    )
    assert "missing_citation_doi" not in build_report(tmp_path)["works"][0]["blockers"]


def test_authorless_verified_doi_clears_the_doi_blocker_without_inventing_an_author(
    tmp_path,
):
    fixture(tmp_path, pdf=False)
    dataset = tmp_path / "data/works.json"
    works = json.loads(dataset.read_text())
    works["works"][0].update(
        citation_key="Friedman2016FullSpeedAheadCity156",
        title="Full speed ahead to the City on the Hill",
        year=2016,
        doi="10.1126/science.aag1520",
        authors=[],
    )
    dataset.write_text(json.dumps(works))
    key = "Friedman2016FullSpeedAheadCity156"
    page = tmp_path / f"works/{key}.html"
    page.write_text(
        '<html><head><meta name="citation_title" content="Full speed ahead to the City on the Hill">'
        '<meta name="citation_publication_date" content="2016">'
        "</head><body>Summary</body></html>"
    )
    report = build_report(tmp_path)
    assert "missing_citation_doi" in report["works"][0]["blockers"]
    assert report["summary"]["blockers"]["missing_citation_doi"] == 1
    page.write_text(
        page.read_text().replace(
            "</head>",
            '<meta name="citation_doi" content="10.1126/science.aag1520"></head>',
        )
    )
    report = build_report(tmp_path)
    assert "missing_citation_doi" not in report["works"][0]["blockers"]
    assert "missing_citation_doi" not in report["summary"]["blockers"]
    assert "missing_citation_author" in report["works"][0]["blockers"]


def test_source_change_changes_evidence(tmp_path):
    folder = fixture(tmp_path)
    first = build_report(tmp_path)
    (folder / "paper.pdf").write_bytes(b"different")
    second = build_report(tmp_path)
    assert (
        first["works"][0]["primary_pdf"]["sha256"]
        != second["works"][0]["primary_pdf"]["sha256"]
    )


def test_private_alias_is_rejected(tmp_path):
    fixture(tmp_path)
    original = tmp_path / "data/works.json"
    hidden = tmp_path / "private.json"
    original.rename(hidden)
    original.symlink_to(hidden)
    with pytest.raises(ValueError, match="Symlinked"):
        build_report(tmp_path)
