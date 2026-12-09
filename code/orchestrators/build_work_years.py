#!/usr/bin/env python3
"""Render crawlable publication-year archives from the canonical work catalog."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections.abc import Iterable
from datetime import date
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import docxology_tools  # noqa: E402,F401
from docxology_tools.build_stamp import footer_build_stamp_html  # noqa: E402
from docxology_tools.generated_outputs import stale_output_paths, write_output_texts  # noqa: E402
from docxology_tools.site_nav import (  # noqa: E402
    BREADCRUMB_CSS,
    HEAD_EXTRAS,
    INTERACTIVE_SCRIPTS,
    MENU_ESC_SCRIPT,
    SITE_ORIGIN,
    breadcrumb_jsonld_script,
    canonical_work_key,
    render_breadcrumb,
    render_nav,
    social_meta_tags,
)
from docxology_tools.work_visuals import load_work_covers_manifest  # noqa: E402
REPO_ROOT = Path(__file__).resolve().parents[2]
YEAR_ARCHIVE_INDEX = "works/years/"
ARCHIVE_HEADING = "Publications by year"
_ARCHIVE_TRAIL = [
    ("Home", ""),
    ("Works", "works/"),
    (ARCHIVE_HEADING, YEAR_ARCHIVE_INDEX),
]


def _publication_date(work: dict) -> str | None:
    """Use the initial date at recorded precision, or the bibliography year."""
    initial = work.get("publication_date")
    if isinstance(initial, str) and re.fullmatch(
        r"[1-9][0-9]{3}(?:-[0-9]{2}){0,2}", initial
    ):
        # Padding is for validation only. The archive never displays inferred dates.
        try:
            date.fromisoformat(initial + "-01" * (2 - initial.count("-")))
        except ValueError:
            pass
        else:
            return initial
    year = str(work.get("year", ""))
    return year if re.fullmatch(r"[1-9][0-9]{3}", year) else None


def archive_year_for(work: dict) -> str | None:
    publication_date = _publication_date(work)
    return publication_date[:4] if publication_date else None


def _group_by_year(works: Iterable[dict]) -> dict[str, list[tuple[str, dict]]]:
    groups = {}
    for work in works:
        key = work["citation_key"]
        publication_date = _publication_date(work)
        if publication_date and key == canonical_work_key(key):
            groups.setdefault(publication_date[:4], []).append((publication_date, work))
    return dict(sorted(groups.items(), reverse=True))


def _year_path(year: str) -> str:
    return f"{YEAR_ARCHIVE_INDEX}{year}.html"


def year_archive_paths(works: Iterable[dict]) -> list[str]:
    """Return the canonical archive index and each nonempty year route."""
    return [YEAR_ARCHIVE_INDEX, *(_year_path(year) for year in _group_by_year(works))]


def _page(
    repo_root: Path,
    heading: str,
    description: str,
    trail: list[tuple[str, str]],
    main: str,
    items: list[tuple[str, str]],
) -> str:
    title = f"{heading} — Daniel Ari Friedman"
    canonical = SITE_ORIGIN + trail[-1][1]
    image = SITE_ORIGIN + "og-publications.jpg"
    item_list = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": heading,
        "url": canonical,
        "numberOfItems": len(items),
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": index,
                "name": label,
                "url": SITE_ORIGIN + path,
            }
            for index, (label, path) in enumerate(items, start=1)
        ],
    }
    json_ld = json.dumps(item_list, ensure_ascii=False, separators=(",", ":")).replace(
        "<", "\\u003c"
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{escape(title)}</title>
    <meta name="description" content="{escape(description)}">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="{canonical}">
    <link rel="icon" type="image/x-icon" href="/favicon.ico">
    <link rel="manifest" href="/manifest.json">
    <link rel="stylesheet" href="../../style.css?v=site-20261103a">
    <link rel="alternate" type="application/rss+xml" href="/feed.xml" title="Daniel Ari Friedman updates">
{HEAD_EXTRAS}
    <meta property="og:type" content="website">
    <meta property="og:title" content="{escape(title)}">
    <meta property="og:description" content="{escape(description)}">
    <meta property="og:url" content="{canonical}">
    <meta property="og:image" content="{image}">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
{social_meta_tags(title, description, image, image_alt=title)}
    <meta name="theme-color" content="#0c0c0e">
    <style>
{BREADCRUMB_CSS}
        .work-year-list {{display:grid;gap:.75rem;list-style:none;margin:0 auto;max-width:60rem;padding:0}}
        .work-year-list li {{padding:.75rem 1rem}}
        .work-year-list p {{margin:.25rem 0 0}}
        .work-year-navigation {{display:flex;flex-wrap:wrap;gap:.75rem;justify-content:center;margin-top:1.5rem}}
    </style>
{breadcrumb_jsonld_script(trail)}
    <script type="application/ld+json">{json_ld}</script>
</head>
<body>
    <a href="#main" class="skip-link">Skip to main content</a>
{render_nav(active="works", depth=2)}
{render_breadcrumb(trail, depth=2)}
    <header class="page-hero">
        <h1>{escape(heading)}</h1>
        <p class="sub">{escape(description)}</p>
    </header>
    <main id="main" class="main">
{main}
    </main>
    <footer>
        <div class="footer-rule" aria-hidden="true"></div>
        <p><a href="../../publications.html">Full bibliography</a> · <a href="../../cite-verify.html">Cite &amp; Verify</a></p>
        {footer_build_stamp_html(repo_root)}
    </footer>
{INTERACTIVE_SCRIPTS}
{MENU_ESC_SCRIPT}
</body>
</html>
"""


def _render_index(repo_root: Path, groups: dict[str, list[tuple[str, dict]]]) -> str:
    rows = []
    for year, entries in groups.items():
        count = len(entries)
        label = f"{count} {'work' if count == 1 else 'works'}"
        rows.append(
            f'            <li class="mini-card"><a href="{year}.html">{year}</a> '
            f'<span class="text-muted">· {label}</span></li>'
        )
    main = f"""        <section class="section" aria-label="Publication years">
            <ul class="work-year-list">
{chr(10).join(rows)}
            </ul>
        </section>"""
    return _page(
        repo_root,
        ARCHIVE_HEADING,
        "Browse Daniel Ari Friedman’s bibliography by initial publication year and open canonical work pages for citations and sources.",
        _ARCHIVE_TRAIL,
        main,
        [(year, _year_path(year)) for year in groups],
    )


def _render_year(
    repo_root: Path,
    year: str,
    entries: list[tuple[str, dict]],
    adjacent_years: list[str],
) -> str:
    # Stable alphabetical order for works whose known publication dates tie.
    entries = sorted(
        entries, key=lambda entry: (entry[1]["title"].casefold(), entry[1]["citation_key"])
    )
    entries.sort(key=lambda entry: entry[0], reverse=True)
    covers = load_work_covers_manifest(repo_root)
    rows = []
    items = []
    for publication_date, work in entries:
        title = work["title"]
        ckey = canonical_work_key(work["citation_key"])
        filename = f"{ckey}.html"
        details = " · ".join(
            escape(value) for value in (work.get("type"), work.get("venue")) if value
        )
        time = f'<time datetime="{publication_date}">{publication_date}</time>'
        metadata = f"{time} · {details}" if details else time
        cover = covers.get(ckey)
        thumb_html = (
            f'<a class="work-year-thumb" href="../{escape(filename)}" tabindex="-1" aria-hidden="true">'
            f'<img src="../../{escape(cover["path"])}" alt="Cover" width="144" height="76" loading="lazy" decoding="async"></a>'
            if cover and cover.get("path")
            else ""
        )
        rows.append(
            f'            <li class="mini-card"><a href="../{escape(filename)}">{escape(title)}</a>'
            f'<p class="text-muted">{metadata}</p>{thumb_html}</li>'
        )
        items.append((title, f"works/{filename}"))
    year_links = "\n".join(
        f'                <a class="btn btn-outline" href="{neighbor}.html">Publications from {neighbor}</a>'
        for neighbor in adjacent_years
    )
    main = f"""        <section class="section" aria-label="Works published in {year}">
            <ul class="work-year-list">
{chr(10).join(rows)}
            </ul>
            <nav class="work-year-navigation" aria-label="Publication archive">
{year_links}
                <a class="btn btn-outline" href="./">Browse all publication years</a>
            </nav>
        </section>"""
    count = len(entries)
    return _page(
        repo_root,
        f"Publications from {year}",
        f"Browse {count} {'work' if count == 1 else 'works'} from {year} in Daniel Ari Friedman’s bibliography, with links to canonical citations and sources.",
        [*_ARCHIVE_TRAIL, (year, _year_path(year))],
        main,
        items,
    )


def render_outputs(
    works: Iterable[dict] | None = None, *, repo_root: Path = REPO_ROOT
) -> dict[Path, str]:
    if works is None:
        works = json.loads(
            (repo_root / "data" / "works.json").read_text(encoding="utf-8")
        )["works"]
    groups = _group_by_year(works)
    years = list(groups)
    outputs = {
        repo_root / YEAR_ARCHIVE_INDEX / "index.html": _render_index(repo_root, groups)
    }
    for index, year in enumerate(years):
        neighbors = years[max(0, index - 1) : index] + years[index + 1 : index + 2]
        outputs[repo_root / _year_path(year)] = _render_year(
            repo_root, year, groups[year], neighbors
        )
    return outputs


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Fail if generated archive pages are stale"
    )
    args = parser.parse_args()
    outputs = render_outputs()
    if args.check:
        stale = stale_output_paths(outputs, repo_root=REPO_ROOT)
        if stale:
            names = ", ".join(str(path.relative_to(REPO_ROOT)) for path in stale)
            raise SystemExit(f"Stale publication-year archives: {names}")
    else:
        write_output_texts(outputs, repo_root=REPO_ROOT)
    print(f"{'checked' if args.check else 'wrote'} {len(outputs)} publication-year archive pages")


if __name__ == "__main__":
    main()
