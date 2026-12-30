"""Check the released Edition VII timeline against both public surfaces."""

from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
from html import unescape
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code" / "src"))
import docxology_tools  # noqa: E402,F401
from docxology_tools.review_2026 import TIMELINE, load_segments, review_link  # noqa: E402


def test_all_released_starts_match_archive_and_individual_pages():
    # Pinned to the 175 release-index rows, independently of current catalog order.
    assert hashlib.sha256(TIMELINE.read_bytes()).hexdigest() == (
        "ffc59de4bea88668f369093e922bc38af7d6008ea076ae7bb3f89c9dda948966"
    )
    with TIMELINE.open(encoding="utf-8", newline="") as stream:
        entries = list(csv.DictReader(stream, delimiter="\t"))
    works = ROOT / "works"
    archive = (works / "years/2026.html").read_text(encoding="utf-8")
    cards = dict(re.findall(r'<li class="mini-card" id="work-([^"]+)">(.*?)</li>', archive, re.S))
    assert len(entries) == archive.count('class="review-link"') == 175
    assert entries[0]["start"] == "00:00:57"
    assert entries[-1]["start"] == "05:22:16"
    catalog = json.loads((ROOT / "data/works.json").read_text(encoding="utf-8"))
    folders = {work["citation_key"]: work["docs_path"] for work in catalog["works"]}
    keys = set()
    for row in entries:
        key, clock = row["citation_key"], row["start"]
        assert key not in keys
        keys.add(key)
        h, m, s = map(int, clock.split(":"))
        url = f"https://www.youtube.com/watch?v=az3BW3_ymPo&t={3600*h + 60*m + s}s"
        page = (works / f"{key}.html").read_text(encoding="utf-8")
        for html in (cards[key], page):
            assert html.count('review-link"') == 1, key
            assert unescape(html).count(f'href="{url}"') == 1, key
            assert f"2026 Review · {clock}</a>" in html, key
        for name in ("README.md", "AGENTS.md"):
            guide = (ROOT / folders[key] / name).read_text(encoding="utf-8")
            assert f"[2026 Review · {clock}]({url})" in guide, key
    for key in folders.keys() - keys:
        assert 'review-link"' not in cards.get(key, "")
        page = works / f"{key}.html"
        if page.exists():
            assert 'review-link"' not in page.read_text(encoding="utf-8")
    assert all(
        'review-link"' not in path.read_text(encoding="utf-8")
        for path in (works / "years").glob("*.html")
        if path.name != "2026.html"
    )


def test_key_lookup_escapes_titles_and_omits_unrecorded_works():
    assert review_link("FutureRecord", "New work") == ""
    key = "Friedman2026GNNDomainAnts268"
    link = review_link(key, 'A "title" & <tag>', button=True)
    assert "az3BW3_ymPo&amp;t=16149s" in link
    assert "A &quot;title&quot; &amp; &lt;tag&gt;" in link
    assert "04:29:09" in link and "Counting the cost" in link


@pytest.mark.parametrize(
    "change",
    ["duplicate", "reordered", "bad_clock", "after_end", "incomplete"],
)
def test_invalid_release_rows_fail_closed(tmp_path, change):
    rows = TIMELINE.read_text(encoding="utf-8").splitlines()
    if change == "duplicate":
        rows[2] = rows[1].split("\t")[0] + "\t" + rows[2].split("\t", 1)[1]
    elif change == "reordered":
        rows[1], rows[2] = rows[2], rows[1]
    elif change == "bad_clock":
        rows[1] = rows[1].replace("00:00:57", "00:00:60")
    elif change == "after_end":
        rows[-1] = rows[-1].replace("05:22:16", "05:25:04")
    else:
        rows.pop()
    path = tmp_path / "invalid.tsv"
    path.write_text("\n".join(rows), encoding="utf-8")
    with pytest.raises(ValueError):
        load_segments(path)


def test_alternate_catalog_has_its_own_timeline(tmp_path):
    key = "Friedman2026TemplateApproachReproducibleGenerative001"
    assert review_link(key, "Work", repo_root=tmp_path) == ""
    path = tmp_path / "data" / TIMELINE.name
    path.parent.mkdir()
    path.write_text(
        TIMELINE.read_text(encoding="utf-8").replace("00:00:57", "00:00:58"),
        encoding="utf-8",
    )
    assert "t=58s" in review_link(key, "Work", repo_root=tmp_path)
    assert "t=57s" in review_link(key, "Work")
