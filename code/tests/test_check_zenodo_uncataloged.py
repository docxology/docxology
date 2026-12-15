"""Tests for the Zenodo-uncataloged diff check."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

# docxology_tools owns the canonical bootstrap; this locate makes the package importable.
_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))


from docxology_tools.publication_pairing import ZenodoRecord  # noqa: E402
from docxology_tools.report_paths import generated_timestamp  # noqa: E402
from sync_paired_publications import zenodo_record_from_payload  # noqa: E402
from check_zenodo_uncataloged import (  # noqa: E402
    approved_version_specific_doi_exceptions,
    build_report,
    check_report,
    load_cached_records,
    non_canonical_doi_records,
    uncataloged_records,
    version_doi,
)


def _record(
    record_id: str,
    concept_doi: str,
    title: str,
    resource_type: dict[str, str] | None = None,
) -> ZenodoRecord:
    return ZenodoRecord(
        record_id=record_id,
        doi=concept_doi,
        title=title,
        publication_date="2026-07-01",
        version="1.0.0",
        resource_type=resource_type or {"type": "publication", "title": "Publication"},
        creators=[{"name": "Friedman, Daniel Ari", "orcid": "0000-0001-6232-9096"}],
        description="A test record.",
        keywords=[],
        related_identifiers=[],
        files=[],
        html_url=f"https://zenodo.org/records/{record_id}",
    )


def test_version_doi_derives_from_record_id():
    record = _record("21298895", "10.5281/zenodo.21298894", "Some Title")
    assert version_doi(record) == "10.5281/zenodo.21298895"


def test_uncataloged_records_returns_empty_when_concept_doi_present():
    records = [_record("111", "10.5281/zenodo.111", "Cataloged Paper")]
    cataloged = {"10.5281/zenodo.111"}
    assert uncataloged_records(records, cataloged) == []


def test_uncataloged_records_returns_empty_when_only_version_doi_present():
    # add_zenodo_only.py's known drift: bibliography stores the version DOI
    # (record_id-derived), not the concept DOI -- still cataloged, just non-canonical.
    records = [
        _record(
            "21298895", "10.5281/zenodo.21298894", "Reproducible Literature Synthesis"
        )
    ]
    cataloged = {"10.5281/zenodo.21298895"}
    assert uncataloged_records(records, cataloged) == []


def test_uncataloged_records_surfaces_record_with_neither_doi_cited():
    records = [
        _record("111", "10.5281/zenodo.111", "Cataloged Paper"),
        _record("999", "10.5281/zenodo.999", "Brand New Uncataloged Paper"),
    ]
    cataloged = {"10.5281/zenodo.111"}
    missing = uncataloged_records(records, cataloged)
    assert len(missing) == 1
    assert missing[0].record_id == "999"


def test_non_canonical_doi_records_flags_version_only_citation():
    records = [
        _record(
            "21298895", "10.5281/zenodo.21298894", "Reproducible Literature Synthesis"
        )
    ]
    cataloged = {"10.5281/zenodo.21298895"}
    flagged = non_canonical_doi_records(records, cataloged)
    assert len(flagged) == 1
    assert flagged[0].record_id == "21298895"


def test_non_canonical_doi_records_empty_when_concept_doi_is_canonical():
    records = [_record("111", "10.5281/zenodo.111", "Cataloged Paper")]
    cataloged = {"10.5281/zenodo.111"}
    assert non_canonical_doi_records(records, cataloged) == []


def test_non_canonical_doi_records_surfaces_distinct_aii_yearly_snapshot_for_review():
    records = [_record("17982447", "10.5281/zenodo.14108991", "AII Ecosystem v3")]
    cataloged = {"10.5281/zenodo.17982447"}

    flagged = non_canonical_doi_records(records, cataloged)
    assert [record.record_id for record in flagged] == ["17982447"]


def test_approved_version_specific_doi_exception_is_emitted_with_asserted_identity():
    records = [
        _record(
            "17982447",
            "10.5281/zenodo.14108991",
            "The Active Inference Institute & Active Inference Ecosystem",
        ),
        _record(
            "15168382",
            "10.5281/zenodo.15168381",
            "On Time",
        ),
    ]
    cataloged = {"10.5281/zenodo.17982447", "10.5281/zenodo.15168382"}

    approved, drift = approved_version_specific_doi_exceptions(records, cataloged)

    assert drift == []
    assert approved == [
        {
            "record_id": "17982447",
            "title": "The Active Inference Institute & Active Inference Ecosystem",
            "concept_doi": "10.5281/zenodo.14108991",
            "version_doi_in_bibliography": "10.5281/zenodo.17982447",
            "reason": (
                "AII Ecosystem v3 is a separately curated 2025 bibliographic "
                "snapshot, distinct from the earlier v2 concept record."
            ),
        },
        {
            "record_id": "15168382",
            "title": "On Time",
            "concept_doi": "10.5281/zenodo.15168381",
            "version_doi_in_bibliography": "10.5281/zenodo.15168382",
            "reason": (
                "On Time is a separately curated 2025 paper snapshot; all "
                "references were deliberately pointed at version record "
                "15168382 in commit d086e7a3 (2026-08-22)."
            ),
        },
    ]


def test_approved_version_specific_doi_exception_fails_closed_on_identity_drift():
    records = [
        _record(
            "17982447",
            "10.5281/zenodo.changed",
            "The Active Inference Institute & Active Inference Ecosystem",
        )
    ]
    cataloged = {"10.5281/zenodo.17982447"}

    approved, drift = approved_version_specific_doi_exceptions(records, cataloged)

    assert approved == []
    assert drift[0]["record_id"] == "17982447"
    assert drift[0]["mismatches"] == ["concept_doi"]


def test_check_report_fails_closed_for_unreviewed_version_doi_and_exception_drift(
    tmp_path: Path,
):
    report = tmp_path / "zenodo_uncataloged_2026-08-26.json"
    report.write_text(
        json.dumps(
            {
                "warnings": [],
                "uncataloged_count": 0,
                "uncataloged": [],
                "non_canonical_doi_count": 1,
                "non_canonical_doi": [{"title": "Unexpected version DOI"}],
                "version_specific_doi_exception_drift_count": 1,
                "version_specific_doi_exception_drift": [{"record_id": "17982447"}],
            }
        ),
        encoding="utf-8",
    )

    problems = check_report(report)

    assert problems == [
        "1 Zenodo record(s) use a version DOI without an approved exception: Unexpected version DOI",
        "1 approved version-DOI exception(s) drifted: 17982447",
    ]


def test_non_canonical_doi_records_empty_when_totally_uncataloged():
    records = [_record("999", "10.5281/zenodo.999", "Brand New Paper")]
    cataloged: set[str] = set()
    assert non_canonical_doi_records(records, cataloged) == []


def _pairing_report_payload(
    records: list[ZenodoRecord],
    *,
    generated_at: str | None = None,
    warnings: list[str] | None = None,
) -> dict:
    return {
        "source": "GitHub Releases API + Zenodo Records API",
        "generated_at": generated_at or generated_timestamp(),
        "warnings": warnings or [],
        "zenodo_records": [record.to_dict() for record in records],
    }


def test_zenodo_record_payload_roundtrip_is_exact():
    record = _record(
        "21298895", "10.5281/zenodo.21298894", "Reproducible Literature Synthesis"
    )
    assert zenodo_record_from_payload(record.to_dict()) == record


def test_load_cached_records_reuses_same_day_pairing_report(tmp_path: Path):
    record = _record("999", "10.5281/zenodo.999", "Brand New Paper")
    path = tmp_path / "paired_publications_2026-09-14.json"
    path.write_text(json.dumps(_pairing_report_payload([record])), encoding="utf-8")
    assert load_cached_records(path) == [record]


def test_load_cached_records_refuses_non_same_day_report_unless_forced(tmp_path: Path):
    record = _record("999", "10.5281/zenodo.999", "Brand New Paper")
    path = tmp_path / "paired_publications_old.json"
    payload = _pairing_report_payload([record], generated_at="2020-01-01T00:00:00Z")
    path.write_text(json.dumps(payload), encoding="utf-8")
    with pytest.raises(SystemExit, match="not same-day"):
        load_cached_records(path)
    assert load_cached_records(path, force=True) == [record]


def test_load_cached_records_refuses_warned_scan_even_when_forced(tmp_path: Path):
    record = _record("999", "10.5281/zenodo.999", "Brand New Paper")
    path = tmp_path / "paired_publications_warned.json"
    payload = _pairing_report_payload([record], warnings=["zenodo: query rate limited"])
    path.write_text(json.dumps(payload), encoding="utf-8")
    with pytest.raises(SystemExit, match="API warning"):
        load_cached_records(path, force=True)


def test_load_cached_records_refuses_non_pairing_report(tmp_path: Path):
    path = tmp_path / "not_a_pairing_report.json"
    path.write_text(json.dumps({"source": "something else"}), encoding="utf-8")
    with pytest.raises(SystemExit, match="unexpected report source"):
        load_cached_records(path)


def test_build_report_uses_injected_records_without_network(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    def _explode():
        raise AssertionError("live fetch must not run when records are injected")

    monkeypatch.setattr("check_zenodo_uncataloged.fetch_zenodo_records", _explode)
    record = _record("999", "10.5281/zenodo.999", "Brand New Paper")
    report = build_report(tmp_path, records=[record], records_source="cached")
    assert report["uncataloged_count"] == 1
    assert report["zenodo_records_fetched"] == 1
    assert report["warnings"] == []
    assert report["zenodo_records_source"] == {"mode": "cached", "source_report": None}


_SOFTWARE = {"type": "software", "title": "Software"}


def _software_repo(
    tmp_path: Path, description: str, *, paper_cataloged: bool = True
) -> Path:
    """A minimal checkout: one software row linking paper folder 2026_Demo plus ``description``.

    With ``paper_cataloged`` the bibliography cites that folder, so the row
    belongs to an already cataloged work.
    """
    pages = tmp_path / "pages"
    pages.mkdir()
    (pages / "SOFTWARE.md").write_text(
        "## 🧬 docxology\n\n"
        "| Repository | Description | Language | Stars | Updated |\n"
        "|---|---|---|---|---|\n"
        f"| [demo](https://github.com/docxology/demo) | Demo · [📄](../papers/2026_Demo/) · {description} | Python | 0 | 2026 |\n",
        encoding="utf-8",
    )
    folder = "2026_Demo" if paper_cataloged else "2026_Other"
    (pages / "BIBLIOGRAPHY.md").write_text(
        "| # | Year | D | Type | Title | Venue | Link | Docs | Authors |\n"
        "|---|---|---|---|---|---|---|---|---|\n"
        "| 1 | 2026 | 🧠 | Paper | Demo paper | *Zenodo* | [10.5281/zenodo.900](https://doi.org/10.5281/zenodo.900)"
        f" | [📁](../papers/{folder}/) | Friedman, Daniel Ari |\n",
        encoding="utf-8",
    )
    return tmp_path


def _uncataloged_problems(tmp_path: Path, report: dict) -> list[str]:
    """``check_report``'s uncataloged finding only; toy records also trip exception drift."""
    path = tmp_path / "zenodo_uncataloged_2026-10-07.json"
    path.write_text(json.dumps(report), encoding="utf-8")
    return [
        problem
        for problem in check_report(path)
        if "not in the bibliography" in problem
    ]


def test_software_archive_linked_by_concept_doi_is_software_cataloged(tmp_path: Path):
    # A later release under the same concept (record 502) needs no new entry.
    root = _software_repo(
        tmp_path, "Demo · [Zenodo software archive](https://doi.org/10.5281/zenodo.500)"
    )
    records = [
        _record("501", "10.5281/zenodo.500", "demo v1", _SOFTWARE),
        _record("502", "10.5281/zenodo.500", "demo v2", _SOFTWARE),
    ]
    report = build_report(root, records=records, records_source="cached")
    assert report["uncataloged_count"] == 0
    assert report["software_cataloged_count"] == 2
    assert {
        (item["software_row"], item["paper_folder"])
        for item in report["software_cataloged"]
    } == {("demo", "2026_Demo")}
    assert _uncataloged_problems(tmp_path, report) == []


def test_record_url_link_counts_like_a_resolver_link(tmp_path: Path):
    root = _software_repo(tmp_path, "Demo · [Zenodo](https://zenodo.org/records/500)")
    record = _record("501", "10.5281/zenodo.500", "demo", {"id": "software"})
    report = build_report(root, records=[record], records_source="cached")
    assert report["uncataloged_count"] == 0
    assert report["software_cataloged_count"] == 1


def test_publication_linked_only_from_the_software_table_stays_uncataloged(
    tmp_path: Path,
):
    # A paper needs a bibliography row; a software-catalog link cannot stand in for it.
    root = _software_repo(
        tmp_path, "Demo · [Zenodo](https://doi.org/10.5281/zenodo.500)"
    )
    report = build_report(
        root,
        records=[_record("501", "10.5281/zenodo.500", "A Paper")],
        records_source="cached",
    )
    assert report["uncataloged_count"] == 1
    assert report["software_cataloged_count"] == 0
    assert _uncataloged_problems(tmp_path, report) == [
        "1 Zenodo record(s) not in the bibliography: A Paper"
    ]


def test_software_archive_of_an_unlinked_concept_stays_uncataloged(tmp_path: Path):
    # The concept DOI identifies the archive; a link to some other record does not.
    root = _software_repo(
        tmp_path, "Demo · [Zenodo](https://doi.org/10.5281/zenodo.501)"
    )
    report = build_report(
        root,
        records=[_record("777", "10.5281/zenodo.776", "other", _SOFTWARE)],
        records_source="cached",
    )
    assert report["uncataloged_count"] == 1
    assert report["software_cataloged"] == []


def test_software_typed_archive_of_an_uncataloged_paper_stays_uncataloged(
    tmp_path: Path,
):
    # Zenodo types many paper repositories' release archives as software; a
    # software link must not hide one whose paper the bibliography lacks.
    root = _software_repo(
        tmp_path, "[Zenodo](https://doi.org/10.5281/zenodo.500)", paper_cataloged=False
    )
    report = build_report(
        root,
        records=[_record("501", "10.5281/zenodo.500", "A New Paper", _SOFTWARE)],
        records_source="cached",
    )
    assert report["uncataloged_count"] == 1
    assert report["software_cataloged"] == []


def test_software_row_without_a_paper_folder_does_not_catalog_archives(
    tmp_path: Path,
):
    root = _software_repo(tmp_path, "unused")
    (root / "pages" / "SOFTWARE.md").write_text(
        "## 🧬 docxology\n\n| Repository | Description | Language | Stars | Updated |\n|---|---|---|---|---|\n"
        "| [tool](https://github.com/docxology/tool) | Tool · [Zenodo](https://doi.org/10.5281/zenodo.500) | Python | 0 | 2026 |\n",
        encoding="utf-8",
    )
    report = build_report(
        root,
        records=[_record("501", "10.5281/zenodo.500", "tool", _SOFTWARE)],
        records_source="cached",
    )
    assert report["uncataloged_count"] == 1


def test_uncataloged_records_without_a_software_catalog_is_unchanged():
    record = _record("501", "10.5281/zenodo.500", "demo", _SOFTWARE)
    assert uncataloged_records([record], set()) == [record]


def test_excluded_profile_software_concept_is_ignored(tmp_path: Path):
    root = _software_repo(tmp_path, "unused")
    record = _record("99999999", "10.5281/zenodo.24948910", "docxology", _SOFTWARE)
    report = build_report(root, records=[record], records_source="cached")
    assert report["uncataloged_count"] == 0
    assert report["software_cataloged"] == []
    # A non-software publication record under an unexpected concept stays visible.
    pub_record = _record("99999998", "10.5281/zenodo.24948910", "Paper")
    pub_report = build_report(root, records=[pub_record], records_source="cached")
    assert pub_report["uncataloged_count"] == 1


def test_latest_legacy_report_keeps_missing_records(tmp_path: Path):
    reports = tmp_path / "reports"
    reports.mkdir()
    current = json.dumps({"uncataloged_count": 0, "uncataloged": []})
    (reports / "zenodo_uncataloged_2026-12-09.json").write_text(current)
    legacy = reports / "zenodo_uncatalogued_2026-12-10.json"
    original = json.dumps({
        "uncatalogued_count": 8,
        "uncatalogued": [{"title": str(i)} for i in range(8)],
    })
    legacy.write_text(original)
    assert check_report(repo_root=tmp_path) == [
        "8 Zenodo record(s) not in the bibliography: 0, 1, 2, 3, 4"
    ]
    assert legacy.read_text() == original
    (reports / "zenodo_uncataloged_2026-12-10.json").write_text(current)
    assert not check_report(repo_root=tmp_path)


@pytest.mark.parametrize("payload", [
    {},
    {"uncatalogued_count": 1, "uncatalogued": []},
    {"uncatalogued_count": False, "uncatalogued": []},
    {"uncataloged_count": 0, "uncataloged": [], "uncatalogued_count": 1,
     "uncatalogued": [{"title": "Earlier"}]},
    {"uncataloged_count": 1, "uncataloged": [{"title": "Later"}],
     "uncatalogued_count": 1, "uncatalogued": [{"title": "Earlier"}]},
])
def test_missing_malformed_or_conflicting_counts_cannot_pass(tmp_path: Path, payload):
    path = tmp_path / "report.json"
    path.write_text(json.dumps(payload))
    assert check_report(path)
