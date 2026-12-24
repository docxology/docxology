"""Regression tests for deterministic revision-derived public site facts."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

# docxology_tools owns the canonical bootstrap; this locate makes the package importable.
_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))


from docxology_tools import site_facts  # noqa: E402
import sync_site_facts  # noqa: E402


def test_start_page_counts_follow_canonical_snapshot(tmp_path, monkeypatch):
    monkeypatch.setattr(sync_site_facts, "counts", lambda: {
        "bibliography_works": 301, "paper_folder_docs": 290,
        "full_text_papers": 280, "extracted_images": 12345,
    })
    page = tmp_path / "start-here.html"
    page.write_text(
        "a unified bibliography of 1 works; 2 folders under papers; "
        "3 with full-text extraction and 4 extracted images"
    )
    rendered = sync_site_facts.render(page)
    assert "301 works" in rendered
    assert "290 folders under" in rendered
    assert "280 with full-text extraction" in rendered
    assert "12,345 extracted images" in rendered
    page.write_text(rendered)
    assert sync_site_facts.render(page) == rendered


def test_catalog_and_video_counts_follow_exports_on_repeated_updates(tmp_path, monkeypatch):
    totals = {"software": {"curated_total": 251}}
    monkeypatch.setattr(sync_site_facts, "counts", lambda: totals)
    start = tmp_path / "start-here.html"
    start.write_text("154 curated software projects and 1,127 videos across the channels")
    video = tmp_path / "videos.html"
    video.write_text(
        "Explore 1,127 Active Inference Institute sessions. "
        "1,127 educational livestreams and talks. 8+ years. 35 videos by year."
    )
    for count in (1186, 1200):
        totals["software"]["curated_total"] += 1
        monkeypatch.setattr(sync_site_facts, "dataset_count", lambda name, key: count)
        start.write_text(sync_site_facts.render(start))
        video.write_text(sync_site_facts.render(video))
        assert f"{totals['software']['curated_total']} curated software projects" in start.read_text()
        assert f"{count:,} videos across" in start.read_text()
        assert video.read_text().count(f"{count:,}") == 2
        assert "8+ years. 35 videos by year." in video.read_text()
        assert sync_site_facts.render(video) == video.read_text()


@pytest.mark.parametrize("contents", [None, "{", "[]", "{}", '{"count":true}', '{"count":-1}'])
def test_missing_or_invalid_video_totals_cannot_replace_an_existing_count(
    tmp_path, monkeypatch, contents
):
    data = tmp_path / "data"
    data.mkdir()
    (data / "artworks.json").write_text('{"count":1}')
    if contents is not None:
        (data / "videos.json").write_text(contents)
    page = tmp_path / "start-here.html"
    original = "154 curated software projects and 1,127 videos across the channels"
    page.write_text(original)
    monkeypatch.setattr(sync_site_facts, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(sync_site_facts, "TARGETS", [page])
    monkeypatch.setattr(sys, "argv", ["sync_site_facts.py"])
    with pytest.raises(SystemExit, match="videos.json"):
        sync_site_facts.main()
    assert page.read_text() == original


def test_generated_revision_date_is_deterministic_and_supports_all_calendar_months(
    tmp_path: Path,
):
    facts = tmp_path / "current-counts.json"
    facts.write_text(
        json.dumps({"generated_at": "2026-12-03T12:34:56+00:00", "counts": {}}),
        encoding="utf-8",
    )

    assert site_facts.generated_date(facts) == "2026-12-03"
    assert site_facts.generated_month_year(facts) == "December 2026"


@pytest.mark.parametrize(
    ("payload", "reader"),
    [
        ("{not json}", site_facts.generated_date),
        (json.dumps({"counts": {}}), site_facts.generated_date),
        (
            json.dumps({"generated_at": "not-a-date", "counts": {}}),
            site_facts.generated_date,
        ),
        (
            json.dumps({"generated_at": "2026-08-25T00:00:00Z", "counts": []}),
            site_facts.counts,
        ),
    ],
)
def test_missing_or_malformed_revision_inputs_fail_closed(
    tmp_path: Path, payload: str, reader
):
    facts = tmp_path / "current-counts.json"
    facts.write_text(payload, encoding="utf-8")

    with pytest.raises(site_facts.SiteFactsError):
        reader(facts)


def test_missing_revision_input_fails_closed(tmp_path: Path):
    with pytest.raises(site_facts.SiteFactsError):
        site_facts.generated_date(tmp_path / "missing.json")


def test_site_fact_renderer_replaces_any_calendar_month_not_a_fixed_allowlist(
    tmp_path: Path,
):
    page = tmp_path / "index.html"
    page.write_text(
        "Data refreshed January 2024\nLast updated: December 2023\n",
        encoding="utf-8",
    )

    rendered = sync_site_facts.render(page)
    expected_month = site_facts.generated_month_year()
    assert rendered.count(f"Data refreshed {expected_month}") == 2
    assert "January 2024" not in rendered
    assert "December 2023" not in rendered


def test_public_source_checked_date_comes_from_the_snapshot_report_not_the_build(
    tmp_path: Path,
):
    facts = tmp_path / "current-counts.json"
    facts.write_text(
        json.dumps(
            {
                "generated_at": "2026-10-05T22:00:00+00:00",
                "counts": {},
                "sources": {
                    "public_source_snapshot": "reports/public_source_snapshot_2026-09-30.json"
                },
            }
        ),
        encoding="utf-8",
    )
    assert site_facts.public_source_checked_date(facts) == "2026-09-30"
    assert site_facts.generated_date(facts) == "2026-10-05"


@pytest.mark.parametrize(
    "sources",
    [
        None,
        {},
        {"public_source_snapshot": "reports/public_source_snapshot_latest.json"},
        {"public_source_snapshot": "reports/public_source_snapshot_2026-13-40.json"},
    ],
)
def test_public_source_checked_date_fails_closed(tmp_path: Path, sources):
    facts = tmp_path / "current-counts.json"
    payload = {"generated_at": "2026-10-05T22:00:00+00:00", "counts": {}}
    if sources is not None:
        payload["sources"] = sources
    facts.write_text(json.dumps(payload), encoding="utf-8")
    with pytest.raises(site_facts.SiteFactsError):
        site_facts.public_source_checked_date(facts)


def _stamp_anchor(
    *, sha: str = "aaaaaaa", date: str = "2025-12-31", instant: str = "2025-12-31T23:59:59Z"
) -> str:
    return (
        f'<p class="build-stamp"><a href="https://github.com/docxology/docxology/commit/{sha}">'
        f"build {sha} {date} · generated {instant}</a></p>"
    )


def test_render_migrates_a_legacy_stamp_on_a_hand_authored_page(
    tmp_path: Path, monkeypatch
):
    monkeypatch.setattr(
        sync_site_facts,
        "footer_build_stamp_html",
        lambda repo_root=None: _stamp_anchor(
            sha="abc1234", date="2026-01-02", instant="2026-01-02T03:04:05Z"
        ),
    )
    page = tmp_path / "index.html"
    page.write_text(
        '<p class="build-stamp"><a href="https://github.com/docxology/docxology/commit/8ecdaa07">'
        "build 8ecdaa07 2026-08-29</a></p>\n"
        "Last updated: December 2023\n",
        encoding="utf-8",
    )

    rendered = sync_site_facts.render(page)

    assert "build abc1234 2026-01-02 · generated 2026-01-02T03:04:05Z" in rendered
    assert "build 8ecdaa07 2026-08-29" not in rendered


def test_render_reuses_a_current_stamp_when_only_the_stamp_would_change(
    tmp_path: Path, monkeypatch
):
    monkeypatch.setattr(
        sync_site_facts,
        "footer_build_stamp_html",
        lambda repo_root=None: _stamp_anchor(
            sha="bbbbbbb", instant="2026-02-03T04:05:06Z"
        ),
    )
    original = _stamp_anchor(sha="aaaaaaa", instant="2025-12-31T23:59:59Z") + "\n"
    page = tmp_path / "index.html"
    page.write_text(original, encoding="utf-8")

    assert sync_site_facts.render(page) == original


def test_render_refreshes_a_current_stamp_when_the_page_content_changes(
    tmp_path: Path, monkeypatch
):
    monkeypatch.setattr(
        sync_site_facts,
        "footer_build_stamp_html",
        lambda repo_root=None: _stamp_anchor(
            sha="ccccccc", date="2026-03-04", instant="2026-03-04T05:06:07Z"
        ),
    )
    page = tmp_path / "index.html"
    page.write_text(
        _stamp_anchor(sha="aaaaaaa", instant="2025-12-31T23:59:59Z")
        + "\nLast updated: December 2023\n",
        encoding="utf-8",
    )

    rendered = sync_site_facts.render(page)

    assert "build ccccccc 2026-03-04 · generated 2026-03-04T05:06:07Z" in rendered


@pytest.mark.parametrize("filename", ["discovery.html", "DISCOVERY.md"])
def test_europe_pmc_discovery_retains_dated_inventory_then_recovers(tmp_path, monkeypatch, filename):
    from docxology_tools import europe_pmc

    facts = {}
    monkeypatch.setattr(sync_site_facts, "counts", lambda: {"public_source_snapshot": facts})
    monkeypatch.setattr(sync_site_facts, "public_source_checked_date", lambda: "2026-12-20")
    monkeypatch.setattr(sync_site_facts, "dataset_count", lambda *args: 1)
    monkeypatch.setattr(sync_site_facts, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(sync_site_facts, "latest_source_report", lambda *args, **kwargs: None)
    reports = tmp_path / "reports"
    reports.mkdir()
    path = reports / "public_source_snapshot_2026-12-20.json"
    path.write_text(json.dumps({"checks": [{"label": europe_pmc.LABEL, "ok": False}]}))
    page = tmp_path / filename
    page.write_text(
        '<div class="num">12</div><div class="lbl">Europe PMC results</div>'
        "Returned 12 exact-author results, including preprints."
        if filename == "discovery.html"
        else "Europe PMC returned 12 exact-author results, including preprints, on 2026-12-15"
    )

    fallback = sync_site_facts.render(page)
    assert "10 exact-author results, including preprints, on 2026-12-16" in fallback
    assert "live refresh unavailable on 2026-12-20" in fallback
    page.write_text(fallback)
    assert sync_site_facts.render(page) == fallback

    facts[europe_pmc.LABEL] = 11
    current = sync_site_facts.render(page)
    assert "11 exact-author results, including preprints, on 2026-12-20" in current
    assert "unavailable" not in current
    if filename == "discovery.html":
        assert 'class="num">11</div>' in current
    page.write_text(current)
    assert sync_site_facts.render(page) == current

    facts.clear()
    path.write_text('{"checks": []}')
    with pytest.raises(site_facts.SiteFactsError):
        sync_site_facts.render(page)


def test_europe_pmc_inventory_uses_latest_verified_source_and_original_date(tmp_path):
    from docxology_tools import europe_pmc

    failed, cached, prior = [tmp_path / name for name in ("failed", "cached", "prior")]
    successful = {
        "generated_at": "2026-12-18T12:00:00Z",
        "counts": {europe_pmc.LABEL: 1},
        "sections": [{
            "label": europe_pmc.LABEL, "ok": True,
            "url": f"{europe_pmc.SEARCH}?query=AUTH%3A%22Daniel+Ari+Friedman%22&format=json&pageSize=100",
            "items": [{"source": "PPR", "title": "Study"}],
        }],
    }
    prior.write_text(json.dumps(successful))
    cached.write_text(json.dumps(successful | {"anchors": {"mode": "forced-reuse"}}))
    failed.write_text(json.dumps(successful | {"sections": [{"label": europe_pmc.LABEL, "ok": False}]}))
    assert europe_pmc.last_inventory([failed, cached, prior], "2026-12-20") == (1, "2026-12-18")
    assert europe_pmc.last_inventory([failed, cached, prior], "2026-12-17") == (10, "2026-12-16")
    successful["sections"][0]["items"] = []
    for count in (1, False, None):
        successful["counts"][europe_pmc.LABEL] = count
        prior.write_text(json.dumps(successful))
        with pytest.raises(ValueError, match="Invalid Europe PMC"):
            europe_pmc.last_inventory([failed, prior], "2026-12-20")
    successful["counts"][europe_pmc.LABEL] = 0
    prior.write_text(json.dumps(successful))
    assert europe_pmc.last_inventory([failed, prior], "2026-12-20") == (0, "2026-12-18")
    successful["sections"][0]["url"] = "https://example.org/"
    prior.write_text(json.dumps(successful))
    with pytest.raises(ValueError, match="Invalid Europe PMC"):
        europe_pmc.last_inventory([prior], "2026-12-20")


def test_discovery_uses_public_inventory_once_and_tracks_source_totals(tmp_path, monkeypatch):
    facts = {
        "ORCID work groups": 19,
        "PubMed exact author records": 11,
        "Crossref ORCID DOI records": 17,
        "Europe PMC exact author records": 10,
    }
    inventory = {"public": 15, "docxology": 9, "ActiveInferenceInstitute": 6}
    counts = {"public_source_snapshot": facts, "github_inventory": inventory}
    monkeypatch.setattr(sync_site_facts, "counts", lambda: counts)
    monkeypatch.setattr(sync_site_facts, "dataset_count", lambda *args: 1)
    monkeypatch.setattr(sync_site_facts, "public_source_checked_date", lambda: "2026-12-16")
    page = tmp_path / "discovery.html"
    totals = {"GitHub repos": 15, "ORCID work groups": 19,
              "PubMed exact records": 11, "Crossref DOI records": 17}
    page.write_text("".join(
        f'<div class="num">999</div><div class="lbl">{name}</div>' for name in totals
    ) + "public record currently groups 999 works. NCBI E-utilities returned 999 records. "
        "Returned 999 DOI records attached to the ORCID.")
    result = sync_site_facts.render(page)
    for name, value in totals.items():
        assert f'<div class="num">{value}</div><div class="lbl">{name}</div>' in result
    assert "999" not in result
    page.write_text(result)
    assert sync_site_facts.render(page) == result
    inventory["public"] = 0
    assert 'class="num">0</div>' in sync_site_facts.render(page)
    for bad in (None, False, -1):
        inventory["public"] = bad
        with pytest.raises(site_facts.SiteFactsError, match="GitHub repos"):
            sync_site_facts.render(page)


def test_llms_media_set_count_follows_media_plane_source(tmp_path, monkeypatch):
    data = tmp_path / "data"
    data.mkdir()
    media = data / "media-plane.json"
    media.write_text(
        json.dumps({"pdf_paths": ["papers/a/a.pdf", "papers/b/b.pdf"]}),
        encoding="utf-8",
    )
    monkeypatch.setattr(sync_site_facts, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(sync_site_facts, "counts", lambda: {
        "bibliography_works": 1,
        "paper_folder_docs": 1,
        "full_text_papers": 1,
        "extracted_images": 2,
        "papers_with_images": 1,
    })
    monkeypatch.setattr(sync_site_facts, "dataset_count", lambda *args: 1)
    page = tmp_path / "llms.txt"
    page.write_text(
        "latest snapshot records 1 paper folders, 1 full-text extractions, "
        "1 image galleries, and 2 extracted images. The current media set is 250 PDFs; "
        "data/pages-artifact-manifest.json records each path.",
        encoding="utf-8",
    )

    rendered = sync_site_facts.render(page)
    assert "current media set is 2 PDFs" in rendered
    assert "250 PDFs" not in rendered
    page.write_text(rendered)

    media.write_text(json.dumps({"pdf_paths": ["papers/a/a.pdf"]}), encoding="utf-8")
    updated = sync_site_facts.render(page)
    assert "current media set is 1 PDFs" in updated
    assert "2 PDFs" not in updated
