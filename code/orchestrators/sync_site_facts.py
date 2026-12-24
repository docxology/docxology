#!/usr/bin/env python3
"""Propagate generated counts and freshness into hand-authored public surfaces.

Also refreshes the footer build stamp on a hand-authored page that carries one
(``index.html`` does, for deploy-freshness verification), under the same
migrate/reuse contract the page generators use.
"""

from __future__ import annotations

import argparse
from html import escape
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import docxology_tools  # noqa: E402,F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)

REPO_ROOT = Path(__file__).resolve().parents[2]
from docxology_tools import europe_pmc  # noqa: E402
from docxology_tools.site_facts import (  # noqa: E402
    SiteFactsError,
    counts,
    generated_date,
    generated_month_year,
    public_source_checked_date,
)
from docxology_tools.report_paths import latest_source_report, latest_source_subdir_file  # noqa: E402
from docxology_tools.build_stamp import (  # noqa: E402
    STAMP_HTML_RE,
    footer_build_stamp_html,
    reuse_on_disk_stamp,
)

TARGETS = [
    REPO_ROOT / "index.html",
    REPO_ROOT / "publications.html",
    REPO_ROOT / "discovery.html",
    REPO_ROOT / "pages" / "DISCOVERY.md",
    REPO_ROOT / "llms.txt",
    REPO_ROOT / "art.html",
    REPO_ROOT / "collaborators.html",
    REPO_ROOT / "cite-verify.html",
    REPO_ROOT / "media.html",
    REPO_ROOT / "search.html",
    REPO_ROOT / "videos.html",
    REPO_ROOT / "start-here.html",
]

MONTH_NAMES = (
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
)
MONTH_YEAR_PATTERN = rf"(?:{'|'.join(MONTH_NAMES)})\s+\d{{4}}"


def latest_report(prefix: str, suffix: str) -> str | None:
    # The [0-9] anchor keeps longer families that share a glob prefix
    # (external_links_triage_* under external_links_*) from shadowing the
    # exact-prefix dated report.
    path = latest_source_report(f"{prefix}_[0-9]*.{suffix}", required=False)
    return path.name if path else None


def dataset_count(filename: str, key: str) -> int:
    """Refuse an unavailable or malformed export instead of publishing a false zero."""
    try:
        payload = json.loads((REPO_ROOT / "data" / filename).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise SiteFactsError(f"cannot read {filename}: {exc}") from exc
    value = payload.get(key) if isinstance(payload, dict) else None
    if type(value) is not int or value < 0:
        raise SiteFactsError(f"{filename} requires a non-negative integer {key}")
    return value


def media_plane_pdf_count(path: Path | None = None) -> int:
    """Return the number of PDF paths declared by the media-plane source."""
    source = path or REPO_ROOT / "data" / "media-plane.json"
    try:
        payload = json.loads(source.read_text(encoding="utf-8"))
        paths = payload.get("pdf_paths") if isinstance(payload, dict) else None
    except (OSError, ValueError) as exc:
        raise SiteFactsError(f"cannot read {source.name}: {exc}") from exc
    if not isinstance(paths, list) or any(
        not isinstance(item, str) or not item.endswith(".pdf") for item in paths
    ):
        raise SiteFactsError(
            "data/media-plane.json requires a pdf_paths list of PDF paths"
        )
    return len(paths)


def europe_pmc_display(facts: dict, checked: str) -> tuple[int, str, str]:
    """Keep outages explicit and separate from the strict live release check."""
    if europe_pmc.LABEL in facts:
        count = facts[europe_pmc.LABEL]
        if type(count) is not int or count < 0:
            raise SiteFactsError("Invalid Europe PMC count in public-source snapshot")
        return count, checked, ""
    try:
        path = REPO_ROOT / "reports" / f"public_source_snapshot_{checked}.json"
        snapshot = json.loads(path.read_text(encoding="utf-8"))
        checks = [row for row in snapshot["checks"] if row["label"] == europe_pmc.LABEL]
        if len(checks) != 1 or checks[0].get("ok") is not False:
            raise ValueError("Expected a failed Europe PMC check")
        candidates = sorted(path.parent.glob("public_source_inventory_[0-9]*.json"), reverse=True)
        tracked = (
            report for candidate in candidates
            if (report := latest_source_report(candidate.name, required=False)) is not None
        )
        count, observed = europe_pmc.last_inventory(tracked, checked)
    except (AttributeError, KeyError, OSError, TypeError, ValueError) as exc:
        raise SiteFactsError(f"Missing Europe PMC evidence: {exc}") from exc
    return count, observed, f" (live refresh unavailable on {checked})"


def render_access_rows(root: Path) -> str:
    """Render the link checker's directory, resolving Markdown links from pages/."""
    from check_external_links import access_anchor, access_rows

    def note_link(match: re.Match[str]) -> str:
        label, href = match.groups()
        if href.startswith("../papers/"):
            href = href[3:]
        elif href == "BIBLIOGRAPHY.md":
            href = "pages/" + href
        elif not href.startswith("https://"):
            raise SiteFactsError(f"Unsupported access note link: {href}")
        return f'<a href="{href}">{label}</a>'

    rows = []
    for url, row in access_rows(root).items():
        note = re.sub(r"\[([^]]+)\]\(([^\s)]+)\)", note_link, escape(row["note"]))
        reader = f'<a href="{escape(row["url"])}">{escape(row["label"])}</a>'
        # A local full text takes precedence over a metadata-only reader route.
        full_text = re.fullmatch(
            r"\[Read the full text\]\((\.\./papers/[\w/-]+/full_text\.md)\)\.",
            row["note"],
        )
        if full_text:
            reader = f'<a href="{escape(full_text[1][3:])}">Read full text</a> · {reader}'
            note = ""
        rows.append(
            f'                        <tr id="{access_anchor(url)}"><th scope="row">{escape(row["title"])}</th>'
            f'<td>{reader}</td><td>{row["coverage"].title()}</td><td>{note} '
            f'<a class="access-original" href="{escape(url)}" '
            f'aria-label="{escape("Original source for " + row["title"])}">Original source</a></td></tr>'
        )
    if not rows:
        raise SiteFactsError("Missing access alternatives in pages/LINKS.md")
    return "\n".join(rows)


def render(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    original = text
    c = counts()
    date = generated_date()
    month = generated_month_year()
    works = c.get("bibliography_works", 0)
    folders = c.get("paper_folder_docs", 0)
    full_text = c.get("full_text_papers", 0)
    images = c.get("extracted_images", 0)
    galleries = c.get("papers_with_images", 0)
    artworks = dataset_count("artworks.json", "count")
    videos = dataset_count("videos.json", "count")
    github = c.get("github_inventory", {})
    public_facts = c.get("public_source_snapshot", {})
    if path.name in {"discovery.html", "DISCOVERY.md"}:
        checked = public_source_checked_date()
        europe_count, observed, notice = europe_pmc_display(public_facts, checked)
        for fact, pattern, replacement in (
            ("ORCID work groups", r"public record currently groups \d+ works", "public record currently groups {} works"),
            ("PubMed exact author records", r"NCBI E-utilities returned \d+ records", "NCBI E-utilities returned {} records"),
            ("Crossref ORCID DOI records", r"Returned \d+ DOI records attached to the ORCID", "Returned {} DOI records attached to the ORCID"),
        ):
            if re.search(pattern, text):
                value = public_facts.get(fact)
                if type(value) is not int or value < 0:
                    raise SiteFactsError(f"Missing or invalid count for {fact}")
                text = re.sub(pattern, replacement.format(value), text)
        europe_result = f"{europe_count} exact-author results, including preprints, on {observed}{notice}"
        europe_pattern = (
            r"\d+ exact-author results, including preprints(?:, on \d{4}-\d{2}-\d{2})?"
            r"(?: \(live refresh unavailable on \d{4}-\d{2}-\d{2}\))?"
        )
    replacements = {
        rf"Last updated:\s*{MONTH_YEAR_PATTERN}": f"Data refreshed {month}",
        rf"Data refreshed\s+{MONTH_YEAR_PATTERN}": f"Data refreshed {month}",
    }
    for pattern, replacement in replacements.items():
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)

    if path.suffix == ".html":
        text = re.sub(r'<meta name="revised" content="[^"]+">', f'<meta name="revised" content="{date}">', text)

    if path.name == "index.html":
        text = re.sub(
            r'<meta name="revised" content="[^"]+">',
            f'<meta name="revised" content="{date}">',
            text,
        )
        text = re.sub(
            r'<meta name="date" content="[^"]+">',
            f'<meta name="date" content="{date}">',
            text,
        )
        text = re.sub(
            r'("dateModified":\s*")[^"]+(")', rf"\g<1>{date}\g<2>", text, count=1
        )
        text = re.sub(
            r"Paper Documentation \(\d+ folders, \d+ with full text, [\d,]+ extracted images\)",
            f"Paper Documentation ({folders} folders, {full_text} with full text, {images:,} extracted images)",
            text,
        )
        text = re.sub(
            r"Highlights from the catalog across \d+ research domains",
            "Highlights from the catalog across 8 research domains",
            text,
        )
    elif path.name == "start-here.html":
        curated = c.get("software", {}).get("curated_total")
        if type(curated) is int:
            text = re.sub(
                r"\b[\d,]+(?= curated software projects\b)", f"{curated:,}", text
            )
        text = re.sub(r"\b[\d,]+(?= videos across\b)", f"{videos:,}", text)
        text = re.sub(r"a unified bibliography of \d+ works", f"a unified bibliography of {works} works", text)
        text = re.sub(r"\d+ folders under", f"{folders} folders under", text)
        text = re.sub(r"\d+ with full-text extraction", f"{full_text} with full-text extraction", text)
        text = re.sub(r"[\d,]+ extracted images", f"{images:,} extracted images", text)
    elif path.name == "publications.html":
        text = re.sub(
            r"<p class=\"sub\">\d+ works spanning",
            f'<p class="sub">{works} works spanning',
            text,
            count=1,
        )
        text = re.sub(
            rf"as of {MONTH_YEAR_PATTERN}",
            f"as of {month}",
            text,
            count=1,
            flags=re.IGNORECASE,
        )
        text = re.sub(
            r"<meta name=\"revised\" content=\"[^\"]+\">",
            f'<meta name="revised" content="{date}">',
            text,
        )
    elif path.name == "discovery.html":
        # The inventory total already covers both owners and includes forks.
        for label, value in (
            ("GitHub repos", github.get("public")),
            ("ORCID work groups", public_facts.get("ORCID work groups")),
            ("PubMed exact records", public_facts.get("PubMed exact author records")),
            ("Crossref DOI records", public_facts.get("Crossref ORCID DOI records")),
            ("Europe PMC results", europe_count),
        ):
            marker = f'<div class="lbl">{label}</div>'
            if marker in text:
                if type(value) is not int or value < 0:
                    raise SiteFactsError(f"Missing or invalid count for {label}")
                pattern = rf'(<div class="num">)\d+(</div>{re.escape(marker)})'
                text, count = re.subn(pattern, rf"\g<1>{value}\g<2>", text)
                if count != 1:
                    raise SiteFactsError(f"Expected one discovery total for {label}")
        text = re.sub(
            "Returned " + europe_pattern,
            "Returned " + europe_result,
            text,
        )
        text = re.sub(
            r'("dateModified":\s*")[^"]+(")', rf"\g<1>{date}\g<2>", text, count=1
        )
        text = re.sub(
            r'<meta name="revised" content="[^"]+">',
            f'<meta name="revised" content="{date}">',
            text,
        )
        text = re.sub(r"checked on \d{4}-\d{2}-\d{2}", f"checked on {checked}", text)
        text = re.sub(
            r"Returned \d+ exact-name records",
            f"Returned {public_facts.get('Zenodo exact-name creator records', 0)} exact-name records",
            text,
        )
        text = re.sub(
            r"Returned \d+ records, including versioned deposits",
            f"Returned {public_facts.get('Zenodo ORCID-linked records', 0)} records, including versioned deposits",
            text,
        )
        text = re.sub(
            r"(<tr><td>GitHub API — docxology</td>.*?<td>Returned )\d+( public repositories on )\d{4}-\d{2}-\d{2}",
            rf"\g<1>{public_facts.get('GitHub user docxology', github.get('docxology', 0))}\g<2>{checked}",
            text,
            flags=re.S,
        )
        text = re.sub(
            r"(<tr><td>GitHub API — AII</td>.*?<td>Returned )\d+( public repositories on )\d{4}-\d{2}-\d{2}",
            rf"\g<1>{public_facts.get('GitHub user ActiveInferenceInstitute', github.get('ActiveInferenceInstitute', 0))}\g<2>{checked}",
            text,
            flags=re.S,
        )
        text = re.sub(
            r'(<div class="stat"><div class="num">)\d+/\d+(</div><div class="lbl">Zenodo exact / ORCID</div>)',
            rf"\g<1>{public_facts.get('Zenodo exact-name creator records', 0)}/{public_facts.get('Zenodo ORCID-linked records', 0)}\g<2>",
            text,
        )
        for prefix, suffix in (
            ("public_source_snapshot", "json"),
            ("public_source_inventory", "json"),
        ):
            name = latest_report(prefix, suffix)
            if name:
                text = re.sub(rf"{prefix}_\d{{4}}-\d{{2}}-\d{{2}}\.json", name, text)
    elif path.name == "DISCOVERY.md":
        # Keep the Scholar snapshot's own provenance date intact. The other
        # source rows are refreshed from the latest public-source report below.
        text = re.sub(r"checked on \d{4}-\d{2}-\d{2}", f"checked on {checked}", text)
        text = re.sub(
            r"Zenodo returned \d+ exact-name records on \d{4}-\d{2}-\d{2}",
            f"Zenodo returned {public_facts.get('Zenodo exact-name creator records', 0)} exact-name records on {checked}",
            text,
        )
        text = re.sub(
            r"ORCID-linked query returned \d+ records on \d{4}-\d{2}-\d{2}",
            f"ORCID-linked query returned {public_facts.get('Zenodo ORCID-linked records', 0)} records on {checked}",
            text,
        )
        text = re.sub(
            r"NCBI E-utilities returned \d+ records for the exact author query on \d{4}-\d{2}-\d{2}",
            f"NCBI E-utilities returned {public_facts.get('PubMed exact author records', 0)} records for the exact author query on {checked}",
            text,
        )
        text = re.sub(
            "Europe PMC returned " + europe_pattern,
            "Europe PMC returned " + europe_result,
            text,
        )
        text = re.sub(
            r"Crossref returned \d+ DOI records attached to the ORCID on \d{4}-\d{2}-\d{2}",
            f"Crossref returned {public_facts.get('Crossref ORCID DOI records', 0)} DOI records attached to the ORCID on {checked}",
            text,
        )
        for prefix, suffix in (
            ("public_source_snapshot", "json"),
            ("public_source_inventory", "json"),
        ):
            name = latest_report(prefix, suffix)
            if name:
                text = re.sub(rf"{prefix}_\d{{4}}-\d{{2}}-\d{{2}}\.json", name, text)
    elif path.name == "llms.txt":
        text = re.sub(
            r"latest snapshot records \d+ paper folders, \d+ full-text extractions, \d+ image galleries, and [\d,]+ extracted images",
            f"latest snapshot records {folders} paper folders, {full_text} full-text extractions, {galleries} image galleries, and {images:,} extracted images",
            text,
        )
        text = re.sub(
            r"current media set is \d+ PDFs",
            f"current media set is {media_plane_pdf_count()} PDFs",
            text,
        )
    elif path.name == "art.html":
        # The gallery is client-rendered, but crawler/social metadata and the
        # visible heading must agree with the generated artwork export.
        count = f"{artworks:,}"
        text = re.sub(r"\b[\d,]+(?=\s+ink-on-paper drawings)", count, text, flags=re.I)
        text = re.sub(
            r"\b[\d,]+(?=\s+pen(?:-|\s+)and ink drawings)", count, text, flags=re.I
        )
        text = re.sub(r"\b[\d,]+(?=\s+Pen Drawings)", count, text)
        text = re.sub(r"\b[\d,]+(?=\s+artworks\b)", count, text, flags=re.I)
        text = re.sub(r'("numberOfItems"\s*:\s*)\d+', rf"\g<1>{artworks}", text)
    elif path.name == "videos.html":
        # The timeline derives cards from data/videos.json; keep metadata useful
        # with JavaScript unavailable and for social/crawler previews as well.
        text = re.sub(
            r"\b[\d,]+\+?(?= (?:Active Inference Institute sessions|educational livestreams and talks)\b)",
            f"{videos:,}",
            text,
        )
    else:
        text = re.sub(r"Last updated: \d{4}-\d{2}-\d{2}", f"Last updated: {date}", text)
        text = re.sub(r"as of \d{4}-\d{2}-\d{2}", f"as of {date}", text)
        text = re.sub(
            r"\b\d+ exact-name records",
            f"{public_facts.get('Zenodo exact-name creator records', 0)} exact-name records",
            text,
        )
        text = re.sub(
            r"\b\d+ versioned records",
            f"{public_facts.get('Zenodo ORCID-linked records', 0)} versioned records",
            text,
        )
        for prefix, suffix in (
            ("public_source_snapshot", "json"),
            ("public_source_inventory", "json"),
        ):
            name = latest_report(prefix, suffix)
            if name:
                text = re.sub(rf"{prefix}_\d{{4}}-\d{{2}}-\d{{2}}\.json", name, text)
    # Discovery pages and llms.txt also link dated generated reports; keep
    # those pointers aligned with the newest report artifacts in the same
    # rebuild. The public-source snapshot/inventory pair is included here
    # because llms.txt has no per-name branch that refreshes it.
    if path.name in {"discovery.html", "DISCOVERY.md", "llms.txt"}:
        for prefix, suffix in (
            ("public_source_snapshot", "json"),
            ("public_source_inventory", "json"),
            ("reconciliation", "md"),
            ("asset_size", "json"),
            ("accessibility_static", "json"),
            ("external_links", "json"),
            ("external_links_triage", "md"),
            ("live_site_verification", "json"),
            ("source_coverage", "json"),
            ("source_coverage", "md"),
        ):
            name = latest_report(prefix, suffix)
            if name:
                text = re.sub(
                    rf"{prefix}_\d{{4}}-\d{{2}}-\d{{2}}\.{suffix}", name, text
                )
        # The two QA screenshot manifests live in per-date SUBDIRECTORIES
        # (reports/<prefix>/YYYY-MM-DD/manifest.json), not flat suffixed files,
        # so they need their own rewrite. prune_old_reports.py keeps only the
        # latest set, so these hand-authored links must track that latest date
        # or they rot AND pin the superseded set against pruning.
        for prefix in ("visual-qa", "browser-smoke"):
            latest = latest_source_subdir_file(prefix, "manifest.json", required=False)
            if latest is not None:
                snap_date = latest.parent.name
                text = re.sub(
                    rf"reports/{prefix}/\d{{4}}-\d{{2}}-\d{{2}}/manifest\.json",
                    f"reports/{prefix}/{snap_date}/manifest.json",
                    text,
                )
    # The access directory contains pinned historical reports. Populate it
    # after refreshing links that deliberately track the latest evidence.
    if path.name == "discovery.html":
        if 'id="access-rows"' in text:
            text, tables = re.subn(
                r'(<tbody id="access-rows">).*?</tbody>',
                lambda m: f"{m[1]}\n{render_access_rows(REPO_ROOT)}\n                    </tbody>",
                text, flags=re.DOTALL,
            )
            if tables != 1:
                raise SiteFactsError("Expected one access alternatives table")
    # Hand-authored shells can carry the same footer stamp as generated pages
    # (index.html does, so deploy freshness has a stamp to verify on the home
    # page). This in-place patcher owns that stamp the same way the generators
    # own theirs: a page whose non-stamp content changed gets the current
    # payload anchor and rendering instant, while a page whose only difference
    # would be the stamp keeps its on-disk stamp so routine runs stay
    # byte-stable. Reuse is refused for a pre-suffix label, so a format change
    # propagates here instead of leaking out only as the page happens to be
    # edited.
    if len(list(STAMP_HTML_RE.finditer(original))) == 1:
        candidate = STAMP_HTML_RE.sub(
            lambda _match: footer_build_stamp_html(), text, count=1
        )
        text = reuse_on_disk_stamp(candidate, original)
    return text


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Fail if public facts are stale"
    )
    args = parser.parse_args()
    # Do this before examining or writing targets.  A wall-clock fallback would
    # make an invalid/missing revision source appear freshly synchronized;
    # release-facing metadata must instead stop until the generated count
    # snapshot is repaired.
    try:
        software = counts().get("software")
        total = software.get("curated_total") if isinstance(software, dict) else None
        if type(total) is not int or total < 0:
            raise SiteFactsError("current-counts.json requires a valid software.curated_total")
        dataset_count("artworks.json", "count")
        dataset_count("videos.json", "count")
        generated_date()
        generated_month_year()
    except (OSError, SiteFactsError) as exc:
        raise SystemExit(f"site-facts source validation failed: {exc}") from exc
    stale = []
    for path in TARGETS:
        if not path.exists():
            continue
        original = path.read_text(encoding="utf-8")
        updated = render(path)
        if original != updated:
            stale.append(str(path.relative_to(REPO_ROOT)))
            if not args.check:
                path.write_text(updated, encoding="utf-8")
    if stale and args.check:
        raise SystemExit("stale site facts: " + ", ".join(stale))
    print(
        ("checked" if args.check else "synced")
        + " site facts for "
        + ", ".join(stale or ["all targets"])
    )


if __name__ == "__main__":
    main()
