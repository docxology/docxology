"""Regression checks for static, canonical publication-year archives."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))

import docxology_tools  # noqa: E402,F401
from build_work_years import archive_year_for, render_outputs, work_href, year_archive_paths  # noqa: E402
from docxology_tools.generated_outputs import stale_output_paths, write_output_texts  # noqa: E402


def test_archive_year_uses_initial_date_then_valid_bibliography_year():
    assert archive_year_for({"publication_date": "2026-05", "year": 2024}) == "2026"
    assert archive_year_for({"publication_date": "2026-02-30", "year": 2024}) == "2024"
    assert archive_year_for({"year": 2024, "latest_update_date": "2026-05-17"}) == "2024"
    assert archive_year_for({"year": "", "latest_update_date": "2026-05-17"}) is None


def test_archives_are_crawlable_and_list_canonical_works_in_initial_date_order(tmp_path, monkeypatch):
    monkeypatch.setenv("BUILD_SHA", "a1b85f2c9")
    monkeypatch.setenv("BUILD_DATE", "2026-12-03")
    works = [
        {"citation_key": "YearOnly", "year": 2026, "title": "Year only"},
        {
            "citation_key": "Exact",
            "year": 2024,
            "title": "Exact date < & </script>",
            "publication_date": "2026-03-18",
            "latest_update_date": "2027-01-01",
            "type": "Paper",
            "venue": "Research & review",
        },
        {
            "citation_key": "MonthOnly",
            "year": 2026,
            "title": "Month only",
            "publication_date": "2026-03",
        },
        {
            "citation_key": "Friedman2024CommentsNationalDigitalTwins033",
            "year": 2024,
            "title": "Canonical work",
        },
        {
            "citation_key": "Friedman2024CommentsSubmittedByBlockScience162",
            "year": 2024,
            "title": "Duplicate work",
        },
        {"citation_key": "Unknown", "year": "", "title": "Unknown publication year"},
    ]
    assert year_archive_paths(works) == [
        "works/years/",
        "works/years/2026.html",
        "works/years/2024.html",
    ]
    outputs = render_outputs(works, repo_root=tmp_path)
    directory = tmp_path / "works" / "years"
    index = outputs[directory / "index.html"]
    assert '<link rel="canonical" href="https://danielarifriedman.com/works/years/">' in index
    newer = '<a href="2026.html">2026</a>'
    older = '<a href="2024.html">2024</a>'
    assert index.index(newer) < index.index(older)
    assert "1 work (2 records)" in index

    year_page = outputs[directory / "2026.html"]
    assert '<link rel="canonical" href="https://danielarifriedman.com/works/years/2026.html">' in year_page
    assert '<meta name="robots" content="index, follow">' in year_page
    assert re.findall(r'<div class="year-entry"><a href="\.\./([^"]+)">', year_page) == [
        "Exact.html", "MonthOnly.html", "YearOnly.html"
    ]
    assert re.findall(r'<time datetime="([^"]+)">', year_page) == ["2026-03-18", "2026-03", "2026"]
    assert "2027-01-01" not in year_page
    assert "Exact date &lt; &amp; &lt;/script&gt;" in year_page
    assert 'href="2024.html">Publications from 2024' in year_page
    assert 'href="./">Browse all publication years' in year_page

    schemas = [
        json.loads(item)
        for item in re.findall(r'<script type="application/ld\+json">([\s\S]*?)</script>', year_page)
    ]
    item_list = next(schema for schema in schemas if schema["@type"] == "ItemList")
    assert [item["url"] for item in item_list["itemListElement"]] == [
        "https://danielarifriedman.com/works/Exact.html",
        "https://danielarifriedman.com/works/MonthOnly.html",
        "https://danielarifriedman.com/works/YearOnly.html",
    ]
    assert item_list["numberOfItems"] == 3
    older_page = outputs[directory / "2024.html"]
    assert "Friedman2024CommentsNationalDigitalTwins033.html" in older_page
    assert 'id="work-Friedman2024CommentsSubmittedByBlockScience162"' in older_page
    assert 'href="../Friedman2024CommentsNationalDigitalTwins033.html#share-Friedman2024CommentsSubmittedByBlockScience162"' in older_page
    assert older_page.count('class="year-entry"') == 1
    assert '"numberOfItems":1' in older_page
    assert 'href="2026.html">Publications from 2026' in older_page


def test_archive_checks_source_drift_without_rewriting_pages(tmp_path, monkeypatch):
    monkeypatch.setenv("BUILD_SHA", "a1b85f2c9")
    monkeypatch.setenv("BUILD_DATE", "2026-12-03")
    source = tmp_path / "data" / "works.json"
    source.parent.mkdir()
    work = {"citation_key": "Test", "year": 2026, "title": "Initial title"}
    source.write_text(json.dumps({"works": [work]}), encoding="utf-8")

    outputs = render_outputs(repo_root=tmp_path)
    write_output_texts(outputs, repo_root=tmp_path)
    assert stale_output_paths(render_outputs(repo_root=tmp_path), repo_root=tmp_path) == ()

    source.write_text(json.dumps({"works": [{**work, "title": "Updated title"}]}), encoding="utf-8")
    page = tmp_path / "works" / "years" / "2026.html"
    assert stale_output_paths(render_outputs(repo_root=tmp_path), repo_root=tmp_path) == (page,)
    assert b"Initial title" in page.read_bytes()


def test_every_live_work_is_reachable_by_year_with_a_version_specific_kit():
    root = Path(__file__).resolve().parents[2]
    works = json.loads((root / "data/works.json").read_text())["works"]
    pages = render_outputs(works, repo_root=root)
    directory = root / "works/years"
    index = (root / "works/index.html").read_text()
    for work in works:
        year = archive_year_for(work)
        key = work["citation_key"]
        page = pages[directory / f"{year}.html"]
        assert page.count(f'id="work-{key}"') == 1
        href = work_href(key)
        kit = work_href(key, "share")
        assert f'href="../{href}"' in page
        assert f'href="../{kit}"' in page
        filename, anchor = kit.split("#")
        canonical = (root / "works" / filename).read_text()
        assert f'id="{anchor}" data-work-key="{key}"' in canonical
        assert f'id="{work_href(key, "citation").split("#")[1]}"' in canonical
        citation = pages[directory / f"{work['year']}.html"]
        assert f'href="../{href}"' in citation
        assert f'href="{href}"' in index
        assert f'https://danielarifriedman.com/works/{href}' in index
        work_page = (root / f"works/{key}.html").read_text()
        assert f'href="years/{year}.html#work-{key}"' in work_page
        assert f'id="share" data-work-key="{key}"' in work_page
