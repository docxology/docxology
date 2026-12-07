#!/usr/bin/env python3
"""Generate DataCatalog JSON and HTML for structured scholarly exports."""

from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import docxology_tools  # noqa: E402,F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)

REPO_ROOT = Path(__file__).resolve().parents[2]
JSON_OUT = REPO_ROOT / "data" / "catalog.json"
HTML_OUT = REPO_ROOT / "catalog.html"

from docxology_tools.generated_outputs import (  # noqa: E402
    read_generated_output_text,
    stale_output_paths,
    write_output_texts,
)
from docxology_tools.build_stamp import footer_build_stamp_html  # noqa: E402
from docxology_tools.site_nav import (  # noqa: E402
    BREADCRUMB_CSS,
    HEAD_EXTRAS,
    INTERACTIVE_SCRIPTS,
    MENU_ESC_SCRIPT,
    breadcrumb_jsonld_script,
    render_breadcrumb,
)

_BREADCRUMB = [("Home", ""), ("Data Catalog", "catalog.html")]


def _head_extra() -> str:
    return f"    <style>{BREADCRUMB_CSS}</style>\n{breadcrumb_jsonld_script(_BREADCRUMB)}\n"


# Self-contained creator node so Google can resolve the Dataset/DataCatalog
# `creator` field on this page without dereferencing the index-page #person node.
CREATOR = {
    "@type": "Person",
    "@id": "https://danielarifriedman.com/#person",
    "name": "Daniel Ari Friedman",
    "url": "https://danielarifriedman.com/",
}
LICENSE = "https://creativecommons.org/licenses/by/4.0/"

from docxology_tools.report_paths import (  # noqa: E402
    latest_source_report,
    latest_source_subdir_file,
    rel,
    report_date_string,
)


def _latest_rel(pattern: str, _fallback: str) -> str:
    """Resolve the newest matching report, or fail rather than emit a stale
    hardcoded path. A silently-fabricated 2026-05 fallback masked real relief.
    """
    try:
        return rel(latest_source_report(pattern))
    except FileNotFoundError:
        raise FileNotFoundError(
            f"build_catalog: no report matches {pattern!r}; refusing a stale fallback link"
        ) from None


def _latest_subdir_rel(prefix: str, filename: str, fallback: str) -> str:
    try:
        latest = latest_source_subdir_file(prefix, filename)
    except FileNotFoundError:
        return fallback
    return rel(latest)


def _json_count(path: str, fallback: int, *, required: bool = False) -> int:
    """Read an integer ``count`` from a generated JSON payload.

    When ``required`` is True, a missing/corrupt file or a missing integer
    count is a hard error rather than a silently-fabricated number: the
    catalog must never publish a hardcoded guess at a volatile total.
    """
    try:
        payload = json.loads((REPO_ROOT / path).read_text(encoding="utf-8"))
    except OSError, json.JSONDecodeError:
        if required:
            raise SystemExit(f"cannot build catalog: missing/invalid {path}")
        return fallback
    value = payload.get("count")
    if isinstance(value, int):
        return value
    if required:
        raise SystemExit(f"cannot build catalog: {path} has no integer count")
    return fallback


def _extraction_counts() -> tuple[int, int, int]:
    """Return (full_text_count, papers_with_images, total_images) from the filesystem."""
    papers_dir = REPO_ROOT / "papers"
    if not papers_dir.is_dir():
        return (0, 0, 0)
    ft, pw_img, total = 0, 0, 0
    for paper_dir in papers_dir.iterdir():
        if not paper_dir.is_dir():
            continue
        if (paper_dir / "full_text.md").is_file():
            ft += 1
        images_dir = paper_dir / "images"
        if images_dir.is_dir():
            img = sum(
                1
                for f in images_dir.iterdir()
                if f.is_file() and f.suffix.lower() in (".png", ".jpg", ".jpeg", ".gif")
            )
            if img:
                pw_img += 1
                total += img
    return (ft, pw_img, total)


def datasets() -> list[tuple[str, str, str, str]]:
    works_count = _json_count("data/works.json", 0, required=True)
    software_count = _json_count("data/software.json", 0, required=True)
    video_count = _json_count("data/videos.json", 0)
    ft_count, pw_img_count, total_img = _extraction_counts()
    return [
        (
            "works",
            "Curated Works Bibliography",
            "data/works.json",
            f"{works_count} bibliography rows with citation keys, DOI links, domains, and documentation paths.",
        ),
        (
            "artworks-index",
            "Artwork Gallery Index",
            "data/artworks-index.json",
            "Compact searchable grid metadata for the gallery; full resolution and media records load on demand.",
        ),
        (
            "artworks",
            "Artwork Gallery Data",
            "data/artworks.json",
            "Complete artwork metadata export with resolution maps and media URLs used for downloads, agents, and detail views.",
        ),
        (
            "software",
            "Software Catalog",
            "data/software.json",
            f"{software_count} catalogued software repositories across docxology and AII contributions.",
        ),
        (
            "github-repositories",
            "GitHub Repository Inventory",
            "data/github-repositories.json",
            "Generated public docxology and Active Inference Institute repository data; the primary HTML page excludes forks and links to a separate fork archive.",
        ),
        (
            "videos",
            "YouTube Video Metadata",
            "data/videos.json",
            f"{video_count} personal-channel and Active Inference Institute videos with local page URLs, topics, related works, and transcript cache status.",
        ),
        (
            "videos-index",
            "Video Timeline Index",
            "data/videos-index.json",
            f"Compact {video_count}-video projection used by the interactive timeline; detail metadata remains in data/videos.json.",
        ),
        (
            "people",
            "People Index",
            "data/people.json",
            "Compact collaborator and identity context for agentic discovery.",
        ),
        (
            "organizations",
            "Organizations Index",
            "data/organizations.json",
            "Organization context for AII, COGSEC, Stanford, and teaching affiliations.",
        ),
        (
            "claims",
            "Evidence Claims",
            "data/claims.json",
            "Claim-level evidence ledger with confidence, source links, and caveats.",
        ),
        (
            "scholar-verification-receipt",
            "Scholar Verification Receipt",
            "data/scholar-verification-receipt.json",
            "Direct-authenticated Scholar verification assertion bound by SHA-256 to the dated canonical metric snapshot; it is provenance for the curated snapshot, not a new live fetch.",
        ),
        (
            "resume",
            "Structured Resume and CV",
            "data/resume.json",
            "Merged resume/CV data with contact, education, experience, works, software, GitHub inventory metrics, service, media, and art-use records.",
        ),
        (
            "resume-html",
            "Accessible HTML CV",
            "resume/resume.html",
            "No-JavaScript semantic CV view with keyboard-friendly headings, lists, links, current generated counts, and format alternatives.",
        ),
        (
            "resume-verify",
            "Resume Verification Page",
            "resume/verify.html",
            "HTML verification surface with source manifest, generated JSON hash, final PDF hash, file sizes, counts, and artifact links.",
        ),
        (
            "reconciliation",
            "Public-Source Reconciliation",
            "data/reconciliation.json",
            "Curated local counts compared with public-source indexes.",
        ),
        (
            "current-counts",
            "Current Counts Snapshot",
            "data/current-counts.json",
            "Generated volatile-count snapshot with source paths, generation metadata, and rebuild commands.",
        ),
        (
            "agent-index",
            "Agent Route Manifest",
            "data/agent-index.json",
            "Stable machine-readable route map, dataset schemas, freshness policy, counts, and query recipes.",
        ),
        (
            "work-enrichment",
            "Work Enrichment",
            "data/work-enrichment.json",
            "Extracted abstracts, keywords, methods, and findings from per-paper README and SKILL files.",
        ),
        (
            "collection-catalog",
            "Reading List Citation Catalog",
            "data/collection-catalog.json",
            "Per-work citations for browser-local ordered lists; BibTeX, RIS and CSL JSON preserve the bibliography's recorded roles and metadata.",
        ),
        (
            "research-map",
            "Research Metadata Graph",
            "data/research-map.json",
            "Recorded work, domain, byline and associated-software connections; not a citation network or an identity registry.",
        ),
        (
            "research-trails",
            "Curated Research Trails",
            "data/research-trails.json",
            "Validated ordered learning resources, prerequisites and editorial first-pass time estimates.",
        ),
        (
            "full-text-corpus",
            "Full-Text Extraction Corpus",
            "papers/README.md",
            f"{ft_count} extracted full_text.md files with page-level text from paper PDFs and ODT/DOCX/PPTX sources, plus {pw_img_count} images/ subdirectories with {total_img:,} extracted figures and inline image references. Path pattern: papers/{{YYYY_Topic}}/full_text.md and papers/{{YYYY_Topic}}/images/.",
        ),
        (
            "generated-manifest",
            "Generated Artifact Manifest",
            "data/generated-manifest.json",
            "Source-to-output map and rebuild commands for generated files.",
        ),
        (
            "scholar-readiness",
            "Scholar Prerequisite Audit",
            "data/scholar-readiness.json",
            "Offline per-work citation tags, hash-bound PDF placement and byte-size findings; content suitability and actual indexing remain unverified.",
        ),
        (
            "reproducibility",
            "Reproducibility Ledger",
            "data/reproducibility.json",
            "Per-work artifact availability signals, score bands, and provenance across the curated bibliography.",
        ),
        (
            "blake-index",
            "William Blake Pathway Index",
            "data/blake-index.json",
            "Topical projection of William Blake treatments, hash-bound passage matches, and edition caveats.",
        ),
        (
            "work-identifiers",
            "Work Identifier Registry",
            "data/work-identifiers.json",
            "Reviewed permanent catalog IDs, citation keys, and retired reservations.",
        ),
        (
            "coverage-exceptions",
            "Source Coverage Exceptions",
            "data/coverage-exceptions.json",
            "Explicit bibliography coverage gaps and review statuses without inferring invalid records.",
        ),
        (
            "repository-classification",
            "Repository Classification Queue",
            "data/repository-classification.json",
            "Uncatalogued public GitHub repositories with fork/archive states and manual review provenance.",
        ),
        (
            "pages-artifact-manifest",
            "Pages Artifact Manifest",
            "data/pages-artifact-manifest.json",
            "Bounded GitHub Pages projection file list, SHA-256 hashes, byte budget, and GitHub fallbacks.",
        ),
        (
            "release-integrity",
            "Release Integrity Envelope",
            "data/release-integrity.json",
            "Source hashes, generator pipeline hashes, artifact summary, deployment, and privacy verification.",
        ),
        (
            "search",
            "Search Index",
            "search-index.json",
            "Site-wide index covering pages, works, software, people, organizations, and claims.",
        ),
        (
            "public-source-inventory",
            "Public Source Inventory",
            _latest_rel(
                "public_source_inventory_*.json",
                "reports/public_source_inventory_2026-05-15.json",
            ),
            "Paginated public-source inventory for ORCID, Crossref, PubMed, Europe PMC, Zenodo, Wikidata, Semantic Scholar, GitHub, and AII pages.",
        ),
        (
            "public-source-snapshot",
            "Public Source Snapshot",
            _latest_rel(
                "public_source_snapshot_*.json",
                "reports/public_source_snapshot_2026-05-15.json",
            ),
            "Current public API freshness snapshot with normalized drift-comparison facts.",
        ),
        (
            "paired-publication-decisions",
            "Paired Publication Decisions",
            "data/paired-publication-decisions.json",
            "Manual review decisions for ambiguous GitHub release + Zenodo record pair candidates.",
        ),
        (
            "public-source-observation-decisions",
            "Public-Source Observation Decisions",
            "data/public-source-observation-decisions.json",
            "SHA-256-bound review decisions for changed public-source observations; changed evidence returns to review.",
        ),
        (
            "biographical-claim-decisions",
            "Biographical Claim Decisions",
            "data/biographical-claim-decisions.json",
            "SHA-256-bound review decisions for time-sensitive biographical claims and their cited evidence.",
        ),
        (
            "external-links",
            "External Link Report",
            _latest_rel(
                "external_links_[0-9]*.json", "reports/external_links_2026-05-13.json"
            ),
            "Scoped network freshness report for site-critical outbound links.",
        ),
        (
            "external-link-triage",
            "External Link Triage",
            _latest_rel(
                "external_links_triage_*.json",
                "reports/external_links_triage_2026-05-13.json",
            ),
            "Categorized link warnings: bot-protected, transient, timeout, stale, and review.",
        ),
        (
            "asset-size",
            "Asset Size Audit",
            _latest_rel("asset_size_*.json", "reports/asset_size_2026-05-13.json"),
            "Size report for public HTML, OG images, data exports, and runtime assets.",
        ),
        (
            "browser-smoke",
            "Browser Smoke Manifest",
            _latest_subdir_rel(
                "browser-smoke",
                "manifest.json",
                "reports/browser-smoke/2026-05-13/manifest.json",
            ),
            "Selector-based Playwright smoke checks for core local pages.",
        ),
        (
            "browser-qa",
            "Progressive Browser QA",
            _latest_subdir_rel(
                "browser-qa",
                "manifest.json",
                "reports/browser-qa/2026-07-18/manifest.json",
            ),
            "Playwright checks for no-JavaScript fallbacks, keyboard interactions, focus restoration, responsive behavior, forced colors, console errors, and YouTube iframe policy.",
        ),
        (
            "live-site",
            "Live Site Verification",
            _latest_rel(
                "live_site_verification_*.json",
                "reports/live_site_verification_2026-05-13.json",
            ),
            "Deployed-site status, CDN headers, expected markers, and GitHub Pages build status.",
        ),
    ]


def h(value: object) -> str:
    return html.escape(str(value), quote=True)


def absolute(rel: str) -> str:
    return f"https://danielarifriedman.com/{rel}"


def encoding_format(rel: str) -> str:
    if rel.endswith(".html"):
        return "text/html"
    if rel.endswith(".md"):
        return "text/markdown"
    if rel.endswith(".xml"):
        return "application/xml"
    return "application/json"


def existing_date_modified() -> str | None:
    content = read_generated_output_text(REPO_ROOT, JSON_OUT)
    if content is None:
        return None
    try:
        return json.loads(content).get("dateModified")
    except json.JSONDecodeError:
        return None


def catalog_payload(date_modified: str | None = None) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "DataCatalog",
        "@id": "https://danielarifriedman.com/catalog.html#catalog",
        "name": "Daniel Ari Friedman Public Research Data Catalog",
        "description": "Machine-readable datasets for Daniel Ari Friedman's public research, software, citation, and evidence index.",
        "url": "https://danielarifriedman.com/catalog.html",
        "creator": CREATOR,
        "dateModified": date_modified or report_date_string(),
        "license": LICENSE,
        "dataset": [
            {
                "@type": "Dataset",
                "@id": f"https://danielarifriedman.com/catalog.html#{slug}",
                "name": name,
                "description": desc,
                "url": absolute(rel),
                "encodingFormat": encoding_format(rel),
                "creator": CREATOR,
                "license": LICENSE,
                "includedInDataCatalog": {
                    "@id": "https://danielarifriedman.com/catalog.html#catalog"
                },
                "distribution": {
                    "@type": "DataDownload",
                    "contentUrl": absolute(rel),
                    "encodingFormat": encoding_format(rel),
                },
            }
            for slug, name, rel, desc in datasets()
        ],
    }


def render_json(date_modified: str | None = None) -> str:
    return (
        json.dumps(catalog_payload(date_modified), separators=(",", ":"), ensure_ascii=False) + "\n"
    )


def render_html(date_modified: str | None = None) -> str:
    footer_stamp = footer_build_stamp_html()
    rows = "\n".join(
        f"""                <article class="catalog-card" id="{h(slug)}">
                    <h2><a href="{h(rel)}">{h(name)}</a></h2>
                    <p>{h(desc)}</p>
                    <span>{h(rel)}</span>
                </article>"""
        for slug, name, rel, desc in datasets()
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Data Catalog — Daniel Ari Friedman</title>
    <meta name="description" content="Structured data catalog for Daniel Ari Friedman's public research, software, bibliography, evidence, and search exports.">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="https://danielarifriedman.com/catalog.html">
    <link rel="icon" type="image/x-icon" href="/favicon.ico">
    <link rel="manifest" href="/manifest.json">
    <link rel="alternate" type="application/rss+xml" href="/feed.xml" title="Daniel Ari Friedman updates">
    <link rel="search" type="application/opensearchdescription+xml" href="/opensearch.xml" title="Daniel Ari Friedman">
    <link rel="alternate" type="application/json" href="/data/catalog.json" title="Data catalog JSON">
    {HEAD_EXTRAS}
    <meta property="og:type" content="website">
    <meta property="og:title" content="Data Catalog — Daniel Ari Friedman">
    <meta property="og:description" content="Structured JSON datasets for the public research and software index.">
    <meta property="og:url" content="https://danielarifriedman.com/catalog.html">
    <meta property="og:image" content="https://danielarifriedman.com/og-discovery.jpg">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:image:alt" content="Data Catalog — Daniel Ari Friedman">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="Data Catalog — Daniel Ari Friedman">
    <meta name="twitter:description" content="Structured JSON datasets for the public research and software index.">
    <meta name="twitter:image" content="https://danielarifriedman.com/og-discovery.jpg">
    <meta name="twitter:image:alt" content="Data Catalog — Daniel Ari Friedman">
    <link rel="stylesheet" href="style.css?v=site-20261103a">
    <style>.catalog-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:1rem}}.catalog-card{{background:var(--bg-card);border:1px solid var(--border);border-radius:8px;padding:1rem}}.catalog-card h2{{font-size:1rem;margin-bottom:.4rem}}.catalog-card p{{color:var(--text-secondary);font-size:.86rem;line-height:1.6}}.catalog-card span{{display:block;margin-top:.75rem;color:var(--text-muted);font-size:.75rem;overflow-wrap:anywhere}}</style>
    <script type="application/ld+json">
{render_json(date_modified)}
    </script>
{_head_extra()}</head>
<body>
    <a href="#main" class="skip-link">Skip to main content</a>
    <nav role="navigation" aria-label="Main navigation">
        <a href="./" class="nav-logo">Daniel Ari Friedman</a>
        <button class="menu-btn" aria-label="Toggle menu" aria-expanded="false">☰</button>
        <div class="nav-links"><a href="publications.html">Publications</a><a href="works/">Works</a><a href="catalog.html">Data Catalog</a><a href="exports.html">Exports</a><a href="cite-verify.html">Cite</a><a href="discovery.html">Discovery</a> <a href="data/agent-index.json">Agent Map</a>
        </div>
    </nav>
{render_breadcrumb(_BREADCRUMB)}
    <header class="page-hero"><h1>Data Catalog</h1><p class="sub">Structured exports for the bibliography, software catalog, evidence layer, and agentic discovery surfaces.</p></header>
    <main id="main" class="main"><section class="section"><div class="catalog-grid">
{rows}
    </div></section></main>
    <footer role="contentinfo"><div class="footer-rule" aria-hidden="true"></div><p>Daniel Ari Friedman, PhD · <a href="data/catalog.json">catalog.json</a></p>{footer_stamp}</footer>
{INTERACTIVE_SCRIPTS}
{MENU_ESC_SCRIPT}</body>
</html>
"""


def outputs(date_modified: str | None = None) -> dict[Path, str]:
    return {JSON_OUT: render_json(date_modified), HTML_OUT: render_html(date_modified)}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Fail if generated catalog files are stale"
    )
    args = parser.parse_args()
    date_modified = existing_date_modified() if args.check else None
    rendered_outputs = outputs(date_modified)
    stale = []
    if args.check:
        stale = [
            str(path.relative_to(REPO_ROOT))
            for path in stale_output_paths(rendered_outputs, repo_root=REPO_ROOT)
        ]
    else:
        write_output_texts(rendered_outputs, repo_root=REPO_ROOT)
    if stale:
        raise SystemExit("Stale generated catalog files: " + ", ".join(stale))
    print(("checked" if args.check else "wrote") + " catalog files")


if __name__ == "__main__":
    main()
