#!/usr/bin/env python3
"""Generate browsable paper-folder landing pages from data/works.json."""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import docxology_tools  # noqa: E402,F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)

REPO_ROOT = Path(__file__).resolve().parents[2]
PAPERS_DIR = REPO_ROOT / "papers"

from docxology_tools.generated_outputs import (  # noqa: E402
    generated_output_files,
    stale_output_paths,
    write_output_texts,
)
from docxology_tools.build_stamp import footer_build_stamp_html  # noqa: E402
from docxology_tools.site_nav import (  # noqa: E402
    BREADCRUMB_CSS,
    HEAD_EXTRAS,
    INTERACTIVE_SCRIPTS,
    MENU_ESC_SCRIPT,
    clip_description,
    canonical_work_key,
    domain_page_href,
    render_breadcrumb,
    render_nav,
)
from docxology_tools.work_visuals import load_work_covers_manifest  # noqa: E402
from docxology_tools.paper_artifacts import PaperResources, source_paths  # noqa: E402
from docxology_tools.paper_gallery import figure_gallery_html  # noqa: E402
from docxology_tools.publication_revisions import revision_notice_html  # noqa: E402
from docxology_tools.abstract_text import abstract_display_text  # noqa: E402
from build_work_pages import abstract_source_html, enrichment_map, release_pdf_list_item  # noqa: E402


def h(value: object) -> str:
    return html.escape(str(value), quote=True)


def load_works() -> list[dict]:
    with open(REPO_ROOT / "data" / "works.json", encoding="utf-8") as f:
        return json.load(f)["works"]


def strip_md(text: str) -> str:
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]+\)", "", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"[*_>#|]+", " ", text)
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def section(markdown: str, heading: str) -> str:
    match = re.search(rf"^##+\s+.*{re.escape(heading)}.*?$", markdown, re.I | re.M)
    if not match:
        return ""
    start = match.end()
    next_heading = re.search(r"^##+\s+", markdown[start:], re.M)
    end = start + next_heading.start() if next_heading else len(markdown)
    return markdown[start:end].strip()


def overview(folder: Path) -> str:
    readme = folder / "README.md"
    if not readme.is_file():
        return ""
    text = readme.read_text(encoding="utf-8", errors="ignore")
    raw = section(text, "Abstract") or section(text, "Overview")
    if not raw:
        lines = [
            line.strip()
            for line in text.splitlines()
            if line.strip() and not line.startswith("#")
        ]
        raw = " ".join(lines[:4])
    cleaned = strip_md(raw)
    return cleaned[:900].rstrip()


def unique_doc_works(works: list[dict]) -> list[dict]:
    by_path: dict[str, dict] = {}
    for work in works:
        path = str(work.get("docs_path") or "").strip()
        if path:
            by_path.setdefault(path.rstrip("/") + "/", work)
    return [by_path[path] for path in sorted(by_path)]


def pdf_rows(folder: Path, resources: PaperResources | None = None) -> str:
    resources = resources or PaperResources.load(
        REPO_ROOT, folder.relative_to(REPO_ROOT).as_posix()
    )
    release_pdfs = resources.release_pdfs
    if not resources.pdfs and not resources.remote_primary_pdf and not release_pdfs:
        return '<li class="muted">No PDF file is archived in this folder.</li>'
    rows = []
    if remote := resources.remote_primary_pdf:
        rows.append(
            f'<li><a href="{h(remote.url)}" type="application/pdf">{h(remote.name)}</a> '
            f'<span class="muted">Zenodo version {h(remote.version)} · '
            f'{remote.bytes:,} bytes</span></li>'
        )
    for path in resources.pdfs:
        label = ""
        if path in resources.verified_copies:
            label = " · verified local copy of the current edition"
        elif resources.remote_primary_pdf:
            label = " · preserved historical archive"
        elif path == resources.primary_pdf:
            label = f" · {resources.primary_basis}"
        rows.append(
            f'<li><a href="{h(resources.url(path, prefix="../../"))}" download="{h(path.name)}" type="application/pdf">'
            f'{h(path.name)}</a> <span class="muted">{path.stat().st_size:,} bytes{h(label)}</span></li>'
        )
    rows.extend(release_pdf_list_item(pdf) for pdf in release_pdfs)
    for item in resources.archive_documents:
        rows.append(
            f'<li><a href="{h(item["url"])}">Original Office source (pinned GitHub archive)</a></li>'
        )
    if resources.remote_primary_pdf and resources.selection_issue:
        rows.append(f'<li class="muted">{h(resources.selection_issue)}</li>')
    return "\n".join(rows)


def image_gallery_link(
    folder: Path, work_title: str = "", resources: PaperResources | None = None
) -> str:
    """Return GitHub-backed image previews for the repository-only binaries."""
    resources = resources or PaperResources.load(
        REPO_ROOT, folder.relative_to(REPO_ROOT).as_posix()
    )
    return figure_gallery_html(resources, work_title)


def required_links(folder: Path, resources: PaperResources | None = None) -> str:
    resources = resources or PaperResources.load(
        REPO_ROOT, folder.relative_to(REPO_ROOT).as_posix()
    )
    labels = [
        ("README.md", "README"),
        ("AGENTS.md", "AGENTS"),
        ("SKILL.md", "SKILL"),
        ("metadata.json", "Metadata"),
        ("full_text.md", "Extracted text"),
        ("CITATION.cff", "Citation metadata"),
    ]
    links = []
    for filename, label in labels:
        path = resources.file(filename)
        if path is None:
            continue
        resolved = resources.url(path, prefix="")
        href = (
            resolved
            if resolved.startswith(("https://", "http://"))
            else filename
        )
        links.append(f'<a class="btn btn-outline" href="{h(href)}">{h(label)}</a>')
    return "\n".join(links)


def works_canonical(work: dict) -> str:
    return f"https://danielarifriedman.com/works/{work['citation_key']}.html"


def breadcrumb_trail(work: dict) -> list[tuple[str, str]]:
    """Root-relative (label, path) breadcrumb for one paper-folder landing page."""
    return [
        ("Home", ""),
        ("Works", "works/"),
        (work["title"], f"works/{work['citation_key']}.html"),
    ]


def render_page(work: dict) -> str:
    footer_stamp = footer_build_stamp_html()
    docs_path = str(work["docs_path"]).rstrip("/")
    resources = work.get("_resources") or PaperResources.load(REPO_ROOT, docs_path)
    folder = resources.folder
    if folder is None:
        raise ValueError(f"No public source folder: {docs_path}")
    summary = (
        abstract_display_text(work.get("_enrichment", {}).get("abstract"))
        or "An abstract is not available in this archive."
    )
    summary_html = "".join(
        "<p>" + h(paragraph).replace("\n", "<br>") + "</p>"
        for paragraph in summary.split("\n\n")
    )
    doi = work.get("doi")
    source_url = work.get("url") or (f"https://doi.org/{doi}" if doi else "../../publications.html")
    canonical = works_canonical(work)
    domain_href = domain_page_href(work.get("domain", ""), depth=2)
    domain_label = (
        f'<a href="{domain_href}">{h(work["domain_name"])}</a>'
        if domain_href
        else h(work["domain_name"])
    )
    if resources.release_pdfs:
        artifact_description = "Tracked documentation and PDFs identified by their publisher releases."
    elif resources.verified_copies:
        artifact_description = "Tracked documentation and the selected Zenodo edition. Verified copies match its size and SHA-256."
    elif resources.remote_primary_pdf:
        artifact_description = "Tracked documentation, preserved local archives, and the selected Zenodo edition."
    else:
        artifact_description = "Tracked documentation and PDFs served directly from this folder."
    cover = load_work_covers_manifest(REPO_ROOT).get(canonical_work_key(work["citation_key"]))
    og_image_url = (
        f"https://danielarifriedman.com/{cover['path']}"
        if cover and cover.get("path")
        else "https://danielarifriedman.com/og-publications.jpg"
    )
    cover_figure = ""
    if cover and cover.get("path"):
        source_kind = str(cover.get("source_kind") or "VISUAL SUMMARY").title()
        cover_figure = (
            f'<figure class="work-cover-figure">'
            f'<img src="../../{h(cover["path"])}" alt="Visual cover card for {h(work["title"])}" '
            f'width="{int(cover.get("width") or 340)}" height="{int(cover.get("height") or 179)}" decoding="async">'
            f"<figcaption>Visual cover · {h(source_kind)}</figcaption></figure>"
        )
    hero_copy = f"""        <div class="work-hero-copy">
            <p class="eyebrow">{domain_label} · {h(work["type"])} · {h(work["year"])}</p>
            <h1>{h(work["title"])}</h1>
            <p class="sub">Documentation folder for catalog row {h(work["num"])} · <a href="../../works/{h(work["citation_key"])}.html">Canonical work page</a></p>
            <div class="work-actions" role="group" aria-label="Paper source files"><a class="btn btn-outline" href="{h(resources.github_url)}">Paper folder on GitHub</a></div>
        </div>"""
    hero_body = (
        f'<div class="work-hero-grid">\n{hero_copy}\n        {cover_figure}\n        </div>'
        if cover_figure
        else hero_copy
    )
    return (
        f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{h(work["title"])} Documentation — Daniel Ari Friedman</title>
    <meta name="description" content="{h(clip_description(summary))}">
    <meta name="robots" content="noindex, follow">
    <link rel="canonical" href="{h(canonical)}">
    <link rel="icon" type="image/x-icon" href="/favicon.ico">
    <link rel="manifest" href="/manifest.json">
    <link rel="alternate" type="application/rss+xml" href="/feed.xml" title="Daniel Ari Friedman updates">
    <link rel="search" type="application/opensearchdescription+xml" href="/opensearch.xml" title="Daniel Ari Friedman">
    <link rel="stylesheet" href="../../style.css?v=site-20261103a">
{HEAD_EXTRAS}
    <meta property="og:type" content="article">
    <meta property="og:title" content="{h(work["title"])} Documentation">
    <meta property="og:description" content="{h(clip_description(summary))}">
    <meta property="og:url" content="{h(canonical)}">
    <meta property="og:image" content="{h(og_image_url)}">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{h(work["title"])} Documentation">
    <meta name="twitter:description" content="{h(clip_description(summary))}">
    <meta name="twitter:image" content="{h(og_image_url)}">
    <meta name="twitter:image:alt" content="{h(work["title"])}">
    <style>
        {BREADCRUMB_CSS}
    </style>
</head>
<body class="paper-page">
    <a href="#main" class="skip-link">Skip to main content</a>
{render_nav(active="works", depth=2)}
{render_breadcrumb(breadcrumb_trail(work), depth=2)}
    <header class="paper-hero">
        {hero_body}
    </header>
    <main id="main" class="main">{revision_notice_html(work.get("_enrichment", {}))}
        <section class="section">
            <div class="artifact-grid">
                <div class="artifact-card"><strong>Primary Work Page</strong><a href="../../works/{h(work["citation_key"])}.html">{h(work["citation_key"])}</a></div>
                <div class="artifact-card"><strong>DOI / Source</strong><a href="{h(source_url)}">{h(doi or "Primary source")}</a></div>
                <div class="artifact-card"><strong>Folder</strong><span>{h(docs_path)}/</span></div>
            </div>
        </section>
        <section class="section section-alt">
            <div class="section-header"><h2>Overview</h2><p>Curated abstract when available.</p><div class="section-divider"></div></div>
            <div class="overview-box">{summary_html}{abstract_source_html(work.get("_enrichment", {}), prefix="../../")}</div>
        </section>
        <section class="section">
            <div class="section-header"><h2>Artifacts</h2><p>{artifact_description}</p><div class="section-divider"></div></div>
            <div class="artifact-grid">
                <div class="artifact-card"><strong>Documentation</strong><p>{required_links(folder, resources)}</p></div>
                <div class="artifact-card"><strong>Document Files</strong><ul>{pdf_rows(folder, resources)}</ul></div>
                <div class="artifact-card"><strong>Extracted Content</strong><p>{image_gallery_link(folder, work["title"], resources) or '<span class="muted">No extracted figures are archived.</span>'}</p></div>
            </div>
        </section>
    </main>
    <footer role="contentinfo">
        <div class="footer-rule" aria-hidden="true"></div>
        <p>Daniel Ari Friedman, PhD · <a href="../../publications.html">Unified bibliography</a> · <a href="../../works/">Works index</a></p>
        {footer_stamp}
    </footer>
"""
        + INTERACTIVE_SCRIPTS
        + "\n"
        + MENU_ESC_SCRIPT
        + """</body>
</html>
"""
    )


def _compact_html(text: str) -> str:
    out: list[str] = []
    raw_close = ""
    for line in text.splitlines():
        stripped = line.lstrip(" ")
        if raw_close:
            out.append(line)
            if raw_close in stripped:
                raw_close = ""
            continue
        if "<style" in stripped and "</style>" not in stripped:
            raw_close = "</style>"
            out.append(line)
        elif "<script" in stripped and "</script>" not in stripped:
            raw_close = "</script>"
            out.append(line)
        elif 'class="breadcrumb"' in stripped and "</nav>" not in stripped:
            raw_close = "</nav>"
            out.append(line)
        elif stripped.startswith("<"):
            out.append(stripped)
        else:
            out.append(line)
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")

def render_outputs() -> dict[Path, str]:
    outputs: dict[Path, str] = {}
    failures: list[str] = []
    visible = source_paths(REPO_ROOT)
    works = [
        {
            **work,
            "_resources": PaperResources.load(REPO_ROOT, work["docs_path"], visible),
        }
        for work in unique_doc_works(load_works())
    ]
    enrichments = enrichment_map(works, visible_paths=visible)
    for work in works:
        work["_enrichment"] = enrichments[work["citation_key"]]
        try:
            path = REPO_ROOT / work["docs_path"] / "index.html"
            outputs[path] = _compact_html(render_page(work))
        except Exception as exc:  # noqa: BLE001 - surface every render failure
            failures.append(f"{work.get('docs_path', '?')}: {exc}")
    if failures:
        # Fail loudly instead of silently dropping a paper page: a skipped
        # render would otherwise produce a partial site and sail past --check.
        raise SystemExit("Failed to render paper pages:\n" + "\n".join(failures[:40]))
    return outputs


def validate_inputs() -> list[str]:
    errors: list[str] = []
    for work in unique_doc_works(load_works()):
        folder = REPO_ROOT / work["docs_path"]
        for filename in ["README.md", "AGENTS.md", "SKILL.md"]:
            if not (folder / filename).is_file():
                errors.append(f"{work['docs_path']}{filename} missing")
    return errors


def reconcile_outputs(
    outputs: dict[Path, str], *, repo_root: Path = REPO_ROOT, check: bool
) -> tuple[Path, ...]:
    """Check or write the complete paper-page output set safely.

    Paper-folder pages are generated release artifacts even though they share
    directories with hand-authored paper material.  The shared writer rejects
    symlinks and hard links before either an exact ``--check`` read or a write,
    so a malformed folder cannot redirect the renderer outside the checkout.
    """
    stale = stale_output_paths(outputs, repo_root=repo_root)
    if check:
        return stale
    if stale:
        write_output_texts(outputs, repo_root=repo_root)
    # Write mode has reconciled the exact managed set.  Returning the pre-write
    # drift here would make a successful write look like a failed --check and
    # breaks generator ordering whenever an upstream source update changes a
    # paper page.
    return ()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Fail if generated paper-folder pages are stale",
    )
    args = parser.parse_args()
    errors = validate_inputs()
    if errors:
        raise SystemExit("Invalid paper folders:\n" + "\n".join(errors[:120]))
    outputs = render_outputs()
    stale = [
        str(path.relative_to(REPO_ROOT))
        for path in reconcile_outputs(outputs, check=args.check)
    ]
    if args.check:
        expected = set(outputs)
        extra = {
            path
            for path in generated_output_files(REPO_ROOT, PAPERS_DIR, "index.html")
            if path.parent.parent == PAPERS_DIR
            and re.match(r"\d{4}_", path.parent.name)
        } - expected
        stale.extend(str(path.relative_to(REPO_ROOT)) for path in sorted(extra))
    if stale:
        raise SystemExit("Stale generated paper pages: " + ", ".join(stale[:20]))
    action = "checked" if args.check else "wrote"
    print(f"{action} {len(outputs)} paper folder pages")


if __name__ == "__main__":
    main()
