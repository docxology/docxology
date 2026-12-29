"""Tests for volatile count consistency helpers."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

# docxology_tools owns the canonical bootstrap; this locate makes the package importable.
_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))


from docxology_tools.count_consistency import (  # noqa: E402
    _require_software_hero,
    _software_prose_counts,
    canonical_bibliography_snapshot,
    canonical_software_snapshot,
    collect_count_drift,
    parse_bibliography_work_count,
    parse_paper_folder_count,
    parse_software_catalog_counts,
)


def test_domain_breakdown_covers_every_catalog_category():
    from build_current_counts import collect_counts, render_markdown
    from docxology_tools.count_consistency import DOMAIN_COUNTS
    from docxology_tools.domain_inference import DOMAIN_TO_EMOJI

    assert DOMAIN_COUNTS == DOMAIN_TO_EMOJI
    payload = collect_counts()
    counts = payload["counts"]
    expected = canonical_bibliography_snapshot()["domain_counts"]["🔍"]
    assert counts["domains"]["Other"] == expected
    assert sum(counts["domains"].values()) == counts["bibliography_works"]
    assert f"- Other: `{expected}`" in render_markdown(payload)


@pytest.mark.parametrize("missing", [True, False])
def test_count_drift_rejects_a_missing_or_wrong_other_count(monkeypatch, missing):
    import docxology_tools.count_consistency as cc

    payload = cc._load_current_counts_payload()
    domains = payload["counts"]["domains"]
    if missing:
        domains.pop("Other", None)
    else:
        domains["Other"] = canonical_bibliography_snapshot()["domain_counts"]["🔍"] + 1
    monkeypatch.setattr(cc, "_load_current_counts_payload", lambda: payload)
    assert any("domain count Other" in error for error in cc.collect_count_drift())


def test_parse_bibliography_work_count():
    count = parse_bibliography_work_count()
    assert count >= 117


def test_parse_paper_folder_count():
    count = parse_paper_folder_count()
    assert count >= 110


def test_collect_count_drift_clean_after_sync():
    errors = collect_count_drift()
    assert errors == [], "count drift: " + "; ".join(errors)


@pytest.mark.parametrize("label", (
    "Open-Source Repositories", "Owned Repositories", "Public Software and Research Repositories",
))
def test_software_hero_accepts_current_owned_and_legacy_labels(label):
    errors = []
    _require_software_hero(errors, f"**{label} by Example Author**\n")
    assert errors == []


def test_repository_count_prose_does_not_stand_in_for_the_software_hero():
    errors = []
    _require_software_hero(errors, "*167 owned repositories · current totals*\n")
    assert errors == ["pages/SOFTWARE.md software hero: missing repository heading"]


@pytest.mark.parametrize(
    ("row", "expected"),
    [
        ("", "pages/SOFTWARE.md: missing AII subtotal"),
        ("| AII Contributions (non-fork) | 4 |", "pages/SOFTWARE.md AII subtotal: 4 (expected 3)"),
    ],
)
def test_software_summary_requires_both_owners(tmp_path, monkeypatch, row, expected):
    catalog = tmp_path / "SOFTWARE.md"
    catalog.write_text(
        "*2 owned repositories · 3 cataloged Active Inference Institute contributions*\n"
        "../reports/current_counts.md\n"
        "| **docxology subtotal** | **2** |\n"
        f"{row}\n"
        "| **Grand Total** | **5** |\n",
        encoding="utf-8",
    )
    monkeypatch.setattr("docxology_tools.count_consistency.SOFTWARE_PATH", catalog)
    errors = []
    _software_prose_counts(errors, 2, 3)
    assert errors == [expected]


def test_current_canonical_source_counts():
    biblio = canonical_bibliography_snapshot()
    software = canonical_software_snapshot()

    assert biblio["header_works"] == biblio["works"]
    # Shared concept/version folders can add docs links beyond unique folders.
    assert biblio["docs_links"] >= biblio["paper_folders"]
    assert software["total"] == software["docxology"] + software["aii"]

    docx, aii = parse_software_catalog_counts()
    assert (docx, aii) == (software["docxology"], software["aii"])


def test_type_labels_and_bibliography_prose_include_report(monkeypatch, tmp_path):
    import docxology_tools.count_consistency as cc

    biblio = tmp_path / "BIBLIOGRAPHY.md"
    biblio.write_text(
        "# Bibliography\n**2** works\n**1** indexed paper folders\n"
        "**1** Papers · **1** Report\nSee [current counts](../reports/current_counts.md).\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(cc, "BIBLIO_PATH", biblio)
    monkeypatch.setattr(cc, "parse_bibliography_rows", lambda: [])
    monkeypatch.setattr(cc, "_type_counts", lambda rows: {"Paper": 1, "Report": 1})
    errors = []
    cc._bibliography_prose_counts(errors, works=2, folders=1)
    assert errors == []
