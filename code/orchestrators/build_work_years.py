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
from docxology_tools.review_2026 import VIDEO_URL, review_link  # noqa: E402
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

_REVIEW_2026_CSS = """
        .page-hero::after {display:none}
        .main > .section {padding-top:1.5rem}
        .year-review {display:grid;grid-template-columns:46% 1fr;align-items:center;max-width:60rem;
            margin:0 auto 1.75rem;border:1px solid var(--border);background:var(--bg-card);
            color:var(--text-primary);text-decoration:none;border-radius:12px;overflow:hidden}
        .year-review:is(:hover,:focus-visible) {color:var(--text-primary);border-color:var(--red)}
        .year-review img {display:block;width:100%;height:auto}
        .year-review div {padding:1rem clamp(1rem,3vw,2rem)}
        .year-review h2 {font-size:clamp(1.25rem,2.4vw,1.75rem);line-height:1.2;margin:0}
        .year-review p {color:var(--text-secondary);margin:.6rem 0;line-height:1.5}
        .year-review small {display:block;color:var(--text-secondary);margin-bottom:.8rem}
        .year-review strong {display:inline-block;background:#c62128;color:white;border-radius:6px;padding:.5rem 1rem}
        .year-links .review-link {font-variant-numeric:tabular-nums;font-weight:600;white-space:nowrap}
        .year-links .review-link span {color:var(--red)}
        @media(max-width:44rem) {.year-review {grid-template-columns:1fr}}"""

_REVIEW_2026 = f"""            <a class="year-review" href="{VIDEO_URL}">
                <img src="../../assets/2026-research-review.jpg" width="3840" height="2160"
                     alt="175 works and 11,989 pages" fetchpriority="high">
                <div>
                    <h2>2026 Research Review</h2>
                    <p>From honeybee nest choice to visual search, follow the figures and equations alongside the original papers. Choose a timestamp below to watch a specific work.</p>
                    <small>5 h 25 min · 4K · English captions</small>
                    <strong><span aria-hidden="true">▶ </span>Watch on YouTube</strong>
                </div>
            </a>
"""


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


def year_anchor(work: dict) -> str:
    """A work points back to its own archive entry, including deposited versions."""
    return "work-" + work["citation_key"]


def work_href(key: str, section: str = "") -> str:
    """Link distinct version records to stable sections of the primary page."""
    primary = canonical_work_key(key)
    if key != primary:
        section = f"{section or 'citation'}-{key}"
    return f"{primary}.html" + (f"#{section}" if section else "")


def _group_by_year(
    works: Iterable[dict],
) -> tuple[dict[str, list[tuple[str, dict]]], dict[str, list[dict]], dict[str, list[dict]]]:
    """Share year coverage between the rendered archives and their route consumers."""
    works = list(works)
    dates = {work["citation_key"]: _publication_date(work) for work in works}
    groups: dict[str, list[tuple[str, dict]]] = {}
    versions: dict[str, list[dict]] = {}
    citations: dict[str, list[dict]] = {}
    for work in works:
        key = work["citation_key"]
        publication_date = dates[key]
        year = publication_date[:4] if publication_date else None
        primary = canonical_work_key(key)
        primary_date = dates.get(primary)
        if key != primary and primary_date and year in (None, primary_date[:4]):
            versions.setdefault(primary, []).append(work)
        elif publication_date:
            groups.setdefault(publication_date[:4], []).append((publication_date, work))
        citation_year = str(work.get("year", ""))
        if citation_year != year and re.fullmatch(r"[1-9][0-9]{3}", citation_year):
            groups.setdefault(citation_year, [])
            citations.setdefault(citation_year, []).append(work)
    return dict(sorted(groups.items(), reverse=True)), versions, citations


def _year_path(year: str) -> str:
    return f"{YEAR_ARCHIVE_INDEX}{year}.html"


def year_archive_paths(works: Iterable[dict]) -> list[str]:
    """Return the canonical archive index and each nonempty year route."""
    groups, _, _ = _group_by_year(works)
    return [YEAR_ARCHIVE_INDEX, *(_year_path(year) for year in groups)]


def _page(
    repo_root: Path,
    heading: str,
    description: str,
    trail: list[tuple[str, str]],
    main: str,
    items: list[tuple[str, str]],
    *,
    extra_css: str = "",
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
    <link rel="stylesheet" href="../../style.css?v=years-20261217">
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
{BREADCRUMB_CSS}{extra_css}
        .work-year-list {{display:grid;gap:.75rem;list-style:none;margin:0 auto;max-width:60rem;padding:0}}
        .work-year-list li {{padding:.75rem 1rem}}
        .work-year-list p {{margin:.25rem 0 0}}
        .work-year-list [id] {{scroll-margin-top:7.5rem}}
        .work-year-list li:target,.work-year-list li:has(:target) {{outline:2px solid var(--red);outline-offset:2px}}
        .work-year-list .year-entry {{min-width:0;overflow-wrap:anywhere}}
        .year-links {{display:flex;flex-wrap:wrap;gap:.35rem 1rem;font-size:.88rem;margin-top:.45rem}}
        .year-version {{border-top:1px solid var(--border);padding-top:.65rem;margin-top:.65rem}}
        .work-year-list li:has(.work-year-thumb) .work-year-thumb {{grid-row:1}}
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


def _count_label(
    entries: list[tuple[str, dict]], versions: dict[str, list[dict]], citation_count: int
) -> str:
    """List additional citable records without counting a work twice."""
    count = sum(
        work["citation_key"] == canonical_work_key(work["citation_key"])
        for _, work in entries
    )
    records = len(entries) + sum(len(versions.get(work["citation_key"], ())) for _, work in entries)
    if not entries:
        return f"{citation_count} bibliography {'entry' if citation_count == 1 else 'entries'}"
    if count == 0:
        return f"{records} version {'record' if records == 1 else 'records'}"
    label = f"{count} {'work' if count == 1 else 'works'}"
    return f"{label} ({records} records)" if records != count else label


def _render_index(
    repo_root: Path,
    groups: dict[str, list[tuple[str, dict]]],
    versions: dict[str, list[dict]],
    citations: dict[str, list[dict]],
) -> str:
    rows = []
    for year, entries in groups.items():
        label = _count_label(entries, versions, len(citations.get(year, ())))
        rows.append(
            f'            <li class="mini-card"><a href="{year}.html">{year}</a> '
            f'<span class="text-muted">· {label}</span></li>'
        )
    main = f"""        <section class="section" aria-label="Publication years">
            <ul class="work-year-list year-directory">
{chr(10).join(rows)}
            </ul>
        </section>"""
    return _page(
        repo_root,
        ARCHIVE_HEADING,
        "Browse Daniel Ari Friedman’s bibliography by initial publication year and find citations, sources and social media kits.",
        _ARCHIVE_TRAIL,
        main,
        [(year, _year_path(year)) for year in groups],
    )


def _record_links(work: dict, repo_root: Path) -> str:
    key = work["citation_key"]
    label = escape(str(work.get("num") or work["title"]))
    return (
        f'<div class="year-links"><a href="../{escape(work_href(key, "citation"))}" aria-label="Citation for work {label}">Citation</a>'
        f'<a href="../{escape(work_href(key, "share"))}" aria-label="Social media kit for work {label}">Social media kit</a>'
        f'{review_link(key, work["title"], repo_root=repo_root)}</div>'
    )


def _render_year(
    repo_root: Path,
    year: str,
    entries: list[tuple[str, dict]],
    adjacent_years: list[str],
    versions: dict[str, list[dict]],
    citations: list[dict],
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
        key = work["citation_key"]
        ckey = canonical_work_key(key)
        filename = work_href(key)
        details = " · ".join(
            escape(value) for value in (work.get("type"), work.get("venue")) if value
        )
        time = f'<time datetime="{publication_date}">{publication_date}</time>'
        metadata = f"{time} · {details}" if details else time
        if key != ckey:
            label = f"Version record · {title}"
            rows.append(
                f'            <li class="mini-card" id="{escape(year_anchor(work))}">'
                f'<div class="year-entry year-version"><a href="../{escape(filename)}">{escape(label)}</a>'
                f'<p class="text-muted">{metadata}</p>{_record_links(work, repo_root)}</div></li>'
            )
            items.append((label, f"works/{filename}"))
            continue
        cover = covers.get(ckey)
        thumb_html = (
            f'<a class="work-year-thumb" href="../{escape(filename)}" tabindex="-1" aria-hidden="true">'
            f'<img src="../../{escape(cover["path"])}" alt="Cover" width="144" height="76" loading="lazy" decoding="async"></a>'
            if cover and cover.get("path")
            else ""
        )
        version_links = []
        for version in versions.get(ckey, ()):
            href = escape(work_href(version["citation_key"]))
            label = escape(str(version.get("doi") or version["title"]))
            version_links.append(
                f'<div class="year-version" id="{escape(year_anchor(version))}">'
                f'<a href="../{href}">Version record · {label}</a>'
                f'{_record_links(version, repo_root)}</div>'
            )
        rows.append(
            f'            <li class="mini-card" id="{escape(year_anchor(work))}">'
            f'{thumb_html}<div class="year-entry"><a href="../{escape(filename)}">{escape(title)}</a>'
            f'<p class="text-muted">{metadata}</p>{_record_links(work, repo_root)}'
            f'{"".join(version_links)}</div></li>'
        )
        items.append((title, f"works/{filename}"))
    crossrefs = ""
    if citations:
        links = []
        for work in citations:
            first = archive_year_for(work)
            filename = work_href(work["citation_key"])
            links.append(
                f'<li><a href="../{escape(filename)}">{escape(work["title"])}</a>'
                f' · <a href="{first}.html#{escape(year_anchor(work))}">First published in {first}</a></li>'
            )
            if not entries:
                items.append((work["title"], f"works/{filename}"))
        crossrefs = (
            f'            <aside class="section"><h2>Also cited as {year}</h2>'
            f'<ul>{"".join(links)}</ul></aside>'
        )
    year_links = "\n".join(
        f'                <a class="btn btn-outline" href="{neighbor}.html">Publications from {neighbor}</a>'
        for neighbor in adjacent_years
    )
    rows_html = f'            <ul class="work-year-list">\n{chr(10).join(rows)}\n            </ul>' if rows else ""
    label = f"Works published in {year}" if rows else f"Works cited as {year}"
    when = "from" if rows else "cited as"
    review = _REVIEW_2026 if year == "2026" else ""
    main = f"""        <section class="section" aria-label="{label}">
{review}{rows_html}
{crossrefs}
            <div role="navigation" class="work-year-navigation" aria-label="Publication archive">
{year_links}
                <a class="btn btn-outline" href="./">Browse all publication years</a>
            </div>
        </section>"""
    return _page(
        repo_root,
        f"Publications from {year}",
        f"Browse {_count_label(entries, versions, len(citations))} {when} {year} in Daniel Ari Friedman’s bibliography, with citations, sources and social media kits.",
        [*_ARCHIVE_TRAIL, (year, _year_path(year))],
        main,
        items,
        extra_css=_REVIEW_2026_CSS if review else "",
    )


def render_outputs(
    works: Iterable[dict] | None = None, *, repo_root: Path = REPO_ROOT
) -> dict[Path, str]:
    if works is None:
        works = json.loads(
            (repo_root / "data" / "works.json").read_text(encoding="utf-8")
        )["works"]
    groups, versions, citations = _group_by_year(works)
    years = list(groups)
    outputs = {
        repo_root / YEAR_ARCHIVE_INDEX / "index.html": _render_index(
            repo_root, groups, versions, citations
        )
    }
    for index, year in enumerate(years):
        neighbors = years[max(0, index - 1) : index] + years[index + 1 : index + 2]
        outputs[repo_root / _year_path(year)] = _render_year(
            repo_root, year, groups[year], neighbors, versions, citations.get(year, [])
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
