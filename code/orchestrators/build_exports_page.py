#!/usr/bin/env python3
"""Generate exports.html — HTML index of public machine-readable artifacts."""

from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import docxology_tools  # noqa: E402,F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)

REPO_ROOT = Path(__file__).resolve().parents[2]
OUT = REPO_ROOT / "exports.html"

from docxology_tools.generated_outputs import stale_output_paths, write_output_texts  # noqa: E402
from docxology_tools.build_stamp import footer_build_stamp_html, reuse_on_disk_stamp  # noqa: E402
from docxology_tools.site_nav import (  # noqa: E402
    BREADCRUMB_CSS,
    HEAD_EXTRAS,
    INTERACTIVE_SCRIPTS,
    MENU_ESC_SCRIPT,
    breadcrumb_jsonld_script,
    render_breadcrumb,
)

_BREADCRUMB = [("Home", ""), ("Exports", "exports.html")]


def _webpage_ld() -> dict:
    """WebPage JSON-LD with a data-derived (not hardcoded) dateModified."""
    from docxology_tools.report_paths import report_date_string  # noqa: PLC0415

    try:
        counts = json.loads(
            (REPO_ROOT / "data" / "current-counts.json").read_text(encoding="utf-8")
        )
        modified = str(counts.get("generated_at", ""))[:10] or report_date_string()
    except OSError, json.JSONDecodeError:
        modified = report_date_string()
    return {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "@id": "https://danielarifriedman.com/exports.html#page",
        "name": "Public Exports — Daniel Ari Friedman",
        "description": "Machine-readable citation exports, JSON datasets, and syndication files for Daniel Ari Friedman's public research index.",
        "url": "https://danielarifriedman.com/exports.html",
        "dateModified": modified,
        "isPartOf": {"@id": "https://danielarifriedman.com/#website"},
    }


def _head_extra() -> str:
    return (
        f"    <style>{BREADCRUMB_CSS}</style>\n"
        f'    <script type="application/ld+json">\n{json.dumps(_webpage_ld(), indent=4, ensure_ascii=False)}\n    </script>\n'
        f"{breadcrumb_jsonld_script(_BREADCRUMB)}\n"
    )


EXPORT_ROW_SPECS: list[tuple[str, str, str, str]] = [
    (
        "CITATION.cff",
        "CITATION.cff",
        "Repository citation metadata for GitHub and Zenodo harvesters.",
        "text/x-yaml",
    ),
    (
        "bibliography.bib",
        "BibTeX",
        "Full bibliography export for LaTeX, Pandoc, and citation managers.",
        "application/x-bibtex",
    ),
    (
        "bibliography.csl.json",
        "CSL JSON",
        "citeproc- and Pandoc-compatible structured citations.",
        "application/json",
    ),
    (
        "bibliography.ris",
        "RIS",
        "Import format for Zotero, EndNote, and Mendeley.",
        "application/x-research-info-systems",
    ),
    (
        "codemeta.json",
        "CodeMeta",
        "Software and source metadata for research software indexers.",
        "application/json",
    ),
    (
        "data/works.json",
        "Works JSON",
        "{works_count}-row structured bibliography with DOIs, domains, and doc paths.",
        "application/json",
    ),
    (
        "data/software.json",
        "Software JSON",
        "Owned and AII software catalog rows.",
        "application/json",
    ),
    (
        "data/catalog.json",
        "Catalog JSON",
        "Schema.org DataCatalog mirror of catalog.html.",
        "application/json",
    ),
    (
        "data/claims.json",
        "Claims JSON",
        "Evidence ledger with confidence and source links.",
        "application/json",
    ),
    (
        "data/people.json",
        "People JSON",
        "Collaborator and identity index.",
        "application/json",
    ),
    (
        "data/organizations.json",
        "Organizations JSON",
        "Institutional affiliation index.",
        "application/json",
    ),
    (
        "data/resume.json",
        "Resume JSON",
        "Structured CV data merged from resume/source.json.",
        "application/json",
    ),
    (
        "resume/resume.html",
        "Accessible HTML CV",
        "No-JavaScript semantic CV view with PDF, plaintext, JSON, and verification links.",
        "text/html",
    ),
    (
        "data/artworks-index.json",
        "Artwork Index JSON",
        "Compact gallery grid and search metadata for pen-and-ink and blockchain art.",
        "application/json",
    ),
    (
        "data/artworks.json",
        "Artworks JSON",
        "Complete gallery metadata, resolution maps, and media URLs for pen-and-ink and blockchain art.",
        "application/json",
    ),
    (
        "data/videos-index.json",
        "Video Timeline Index",
        "Compact timeline projection; complete video metadata remains available in data/videos.json.",
        "application/json",
    ),
    (
        "data/videos.json",
        "Video Metadata JSON",
        "Complete video metadata with topics, related works, page URLs, and transcript cache status.",
        "application/json",
    ),
    (
        "data/github-repositories.json",
        "GitHub inventory JSON",
        "Full public repository data; the human-facing inventory separates primary repositories from forks.",
        "application/json",
    ),
    (
        "data/work-enrichment.json",
        "Work enrichment JSON",
        "Abstracts and keywords extracted from paper folders.",
        "application/json",
    ),
    (
        "data/generated-manifest.json",
        "Generated manifest JSON",
        "Source-to-output rebuild map.",
        "application/json",
    ),
    (
        "data/reconciliation.json",
        "Reconciliation JSON",
        "Curated counts vs public-source indexes.",
        "application/json",
    ),
    (
        "data/agent-index.json",
        "Agent Route Manifest",
        "Stable route map, field schemas, current counts, freshness policy, hashes, and query recipes.",
        "application/json",
    ),
    (
        "data/work-identifiers.json",
        "Work Identifiers JSON",
        "Reviewed permanent work numeric IDs and citation_key reservations.",
        "application/json",
    ),
    (
        "data/reproducibility.json",
        "Reproducibility Ledger JSON",
        "Per-work artifact availability signals, score bands, and source provenance.",
        "application/json",
    ),
    (
        "data/scholar-readiness.json",
        "Scholar Readiness JSON",
        "Offline Scholar citation-tag, PDF placement, and byte-limit audit findings.",
        "application/json",
    ),
    (
        "data/collection-catalog.json",
        "Collection Catalog JSON",
        "Per-work citation records (BibTeX, RIS, CSL JSON) for browser reading lists.",
        "application/json",
    ),
    (
        "data/research-map.json",
        "Research Map JSON",
        "Work, domain, contributor, and associated-software metadata graph.",
        "application/json",
    ),
    (
        "data/research-trails.json",
        "Research Trails JSON",
        "Curated learning pathways with prerequisites and estimated pass times.",
        "application/json",
    ),
    (
        "data/blake-index.json",
        "William Blake Index JSON",
        "Source-bound Blake topical projection with passage relations and edition caveats.",
        "application/json",
    ),
    (
        "data/coverage-exceptions.json",
        "Coverage Exceptions JSON",
        "Explicit paper-folder, full-text, DOI, canonical-URL, and non-paper coverage gaps.",
        "application/json",
    ),
    (
        "data/repository-classification.json",
        "Repository Classification JSON",
        "Public GitHub repository review queue with fork, archive, and exclusion provenance.",
        "application/json",
    ),
    (
        "data/pages-artifact-manifest.json",
        "Pages Artifact Manifest JSON",
        "Bounded GitHub Pages file list, SHA-256 digests, and GitHub archive fallbacks.",
        "application/json",
    ),
    (
        "data/release-integrity.json",
        "Release Integrity JSON",
        "Source-to-release integrity envelope connecting hashes, generators, and deployment.",
        "application/json",
    ),
    (
        "search-index.json",
        "Search index JSON",
        "Site-wide lexical index for search.html.",
        "application/json",
    ),
    ("feed.xml", "RSS feed", "Recent works and site updates.", "application/rss+xml"),
    (
        "llms.txt",
        "LLMs.txt",
        "Agent-facing source map and crawl inventory.",
        "text/plain",
    ),
]


def works_count() -> int:
    data = json.loads((REPO_ROOT / "data" / "works.json").read_text(encoding="utf-8"))
    return len(data["works"])


def export_rows() -> list[tuple[str, str, str, str]]:
    count = works_count()
    return [
        (rel, title, desc.format(works_count=count), mime)
        for rel, title, desc, mime in EXPORT_ROW_SPECS
    ]


def h(value: object) -> str:
    return html.escape(str(value), quote=True)


def render() -> str:
    footer_stamp = footer_build_stamp_html()
    cards = "\n".join(
        f"""                <article class="export-card">
                    <h2><a href="{h(rel)}">{h(title)}</a></h2>
                    <p>{h(desc)}</p>
                    <span class="mime">{h(mime)} · {h(rel)}</span>
                </article>"""
        for rel, title, desc, mime in export_rows()
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Public Exports — Daniel Ari Friedman</title>
    <meta name="description" content="Machine-readable citation exports, JSON datasets, and syndication files for Daniel Ari Friedman's public research index.">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="https://danielarifriedman.com/exports.html">
    <link rel="alternate" type="application/x-bibtex" href="/bibliography.bib" title="BibTeX bibliography">
    <link rel="alternate" type="application/json" href="/bibliography.csl.json" title="CSL JSON bibliography">
    <link rel="alternate" href="/CITATION.cff" title="CITATION.cff">
    <link rel="alternate" type="application/json" href="/codemeta.json" title="CodeMeta">
    <link rel="icon" type="image/x-icon" href="/favicon.ico">
    <link rel="manifest" href="/manifest.json">
    {HEAD_EXTRAS}
    <meta property="og:type" content="website">
    <meta property="og:title" content="Public Exports — Daniel Ari Friedman">
    <meta property="og:description" content="Citation exports and JSON datasets for the public research index.">
    <meta property="og:url" content="https://danielarifriedman.com/exports.html">
    <meta property="og:image" content="https://danielarifriedman.com/og-cite-verify.jpg">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:image:alt" content="Public Exports — Daniel Ari Friedman">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="Public Exports — Daniel Ari Friedman">
    <meta name="twitter:description" content="Citation exports and JSON datasets for the public research index.">
    <meta name="twitter:image" content="https://danielarifriedman.com/og-cite-verify.jpg">
    <meta name="twitter:image:alt" content="Public Exports — Daniel Ari Friedman">
    <link rel="stylesheet" href="style.css?v=site-20261103a">
    <style>
        .export-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:1rem}}
        .export-card{{background:var(--bg-card);border:1px solid var(--border);border-radius:8px;padding:1rem}}
        .export-card h2{{font-size:1rem;margin-bottom:.4rem}}
        .export-card p{{color:var(--text-secondary);font-size:.86rem;line-height:1.6}}
        .export-card .mime{{display:block;margin-top:.75rem;color:var(--text-muted);font-size:.75rem;overflow-wrap:anywhere}}
    </style>
{_head_extra()}</head>
<body>
    <a href="#main" class="skip-link">Skip to main content</a>
    <nav role="navigation" aria-label="Main navigation">
        <a href="./" class="nav-logo">Daniel Ari Friedman</a>
        <button class="menu-btn" aria-label="Toggle menu" aria-expanded="false">☰</button>
        <div class="nav-links">
            <a href="publications.html">Publications</a>
            <a href="catalog.html">Data Catalog</a>
            <a href="cite-verify.html">Cite &amp; Verify</a>
            <a href="discovery.html">Discovery</a>
            <a href="data/agent-index.json">Agent Map</a>
        </div>
    </nav>
{render_breadcrumb(_BREADCRUMB)}
    <header class="page-hero">
        <h1>Public Exports</h1>
        <p class="sub">Citation-manager formats and JSON datasets. All paths are public and crawlable; this page is the HTML index face for export discovery.</p>
    </header>
    <main id="main" class="main">
        <section class="section">
            <div class="export-grid">
{cards}
            </div>
            <p class="text-center mt-2"><a class="btn btn-outline" href="catalog.html">Full data catalog</a> <a class="btn btn-outline" href="cite-verify.html">Cite &amp; verify</a> <a class="btn btn-outline" href="llms.txt">LLMs.txt</a></p>
        </section>
    </main>
    <footer role="contentinfo">
        <div class="footer-rule" aria-hidden="true"></div>
        <p>Daniel Ari Friedman, PhD · <a href="https://danielarifriedman.com/">danielarifriedman.com</a></p>
        {footer_stamp}
    </footer>
{INTERACTIVE_SCRIPTS}
{MENU_ESC_SCRIPT}</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Fail if exports.html is stale"
    )
    args = parser.parse_args()
    # Stamp-reuse (HTML generated_at equivalent): keep the on-disk footer
    # build stamp when it is the only difference, so non-rendering commits
    # do not churn the page or the inputs it gates.
    existing = OUT.read_text(encoding="utf-8") if OUT.exists() else None
    content = reuse_on_disk_stamp(render(), existing)
    rendered_outputs = {OUT: content}
    if args.check:
        if stale_output_paths(rendered_outputs, repo_root=REPO_ROOT):
            raise SystemExit("Stale generated exports.html")
    else:
        write_output_texts(rendered_outputs, repo_root=REPO_ROOT)
    print(("checked" if args.check else "wrote") + " exports.html")


if __name__ == "__main__":
    main()
