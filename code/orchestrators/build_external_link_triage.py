#!/usr/bin/env python3
"""Build JSON and Markdown summaries from the scoped external-link report."""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import docxology_tools  # noqa: E402,F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)

REPO_ROOT = Path(__file__).resolve().parents[2]

from docxology_tools.report_paths import latest_report  # noqa: E402
from docxology_tools import europe_pmc  # noqa: E402
from docxology_tools.supplemental_profiles import SUPPLEMENTAL_PROFILE_URLS  # noqa: E402
from check_external_links import (  # noqa: E402
    LINKEDIN_PROFILE,
    PHILPEOPLE_PUBLICATIONS,
    PHILPEOPLE_SNAPSHOT_URL,
    access_anchor,
    access_options,
    access_source,
    category,
    doi_from_url,
    philpeople_snapshot_digest,
)


def source_report() -> Path:
    return latest_report("external_links_[0-9]*.json")


def source_date(path: Path) -> str:
    return path.stem.removeprefix("external_links_")


def _can_use_alternative(row: dict) -> bool:
    """Require an observed access problem rather than a dead or missing record."""
    if row.get("ok") is not False or row["status"] == 404:
        return False
    original_category = category(row)
    if doi_from_url(row["url"]):
        return original_category == "verified-via-doi-registry"
    exact_europe_pmc = row["url"] == europe_pmc.READER_SEARCH
    if exact_europe_pmc and row.get("final_url") != europe_pmc.READER_SEARCH:
        return False
    if exact_europe_pmc and row["status"] == 206:
        return True
    known_reader_source = (
        row["url"] in SUPPLEMENTAL_PROFILE_URLS
        or exact_europe_pmc
        or access_source(row["url"]) == LINKEDIN_PROFILE
    )
    return (
        row["status"] in {403, 429, 999}
        or original_category == "timeout"
        or (
            known_reader_source
            and (
                row["status"] in {0, 202, 401, 402, 500, 502, 503, 504}
                or bool(row["status"] == 200 and row.get("access_error"))
            )
        )
    )


def _checked_reader(option: dict, target: dict | None) -> dict | None:
    if (
        not target or not target["ok"] or target["status"] != 200
        or target.get("method") != "GET" or target.get("access_error") != ""
        or target.get("final_url", "").rstrip("/") != option["url"].rstrip("/")
    ):
        return None
    return {**option, "status": target["status"]}


def checked_alternative(
    row: dict, options: dict, observations: dict, *, repo_root: Path | None = None
) -> dict | None:
    """A reader route supplements an access warning. Never excuse a dead link."""
    option = options.get(access_source(row["url"]))
    if not option or not _can_use_alternative(row):
        return None
    if option["url"] == PHILPEOPLE_SNAPSHOT_URL:
        if repo_root is None or row["url"] != PHILPEOPLE_PUBLICATIONS or option["coverage"] != "record":
            return None
        digest = philpeople_snapshot_digest(repo_root)
        return {**option, "verification": "pinned-site-snapshot", "sha256": digest} if digest else None
    target = observations.get(option["url"])
    direct = _checked_reader(option, target)
    if direct is not None:
        return direct

    # Only the exact Europe PMC chain may fall through. A missing probe or
    # third-party redirect cannot establish the condition for dated evidence.
    if (
        row["url"] != europe_pmc.BROWSER_SEARCH
        or option["url"] != europe_pmc.READER_SEARCH
        or not target or target.get("method") != "GET"
        or target.get("url") != europe_pmc.READER_SEARCH
        or not _can_use_alternative(target)
    ):
        return None
    pinned = options.get(europe_pmc.READER_SEARCH)
    if not pinned or (pinned["url"], pinned["coverage"]) != (europe_pmc.ARCHIVE, "record"):
        return None
    fallback = _checked_reader(pinned, observations.get(europe_pmc.ARCHIVE))
    if fallback is not None:
        fallback["via"] = europe_pmc.READER_SEARCH
    return fallback


def build(
    source: Path | None = None, *, repo_root: Path | None = None
) -> tuple[dict, str]:
    repo_root = REPO_ROOT if repo_root is None else repo_root
    source = source_report() if source is None else source
    payload = json.loads(source.read_text(encoding="utf-8"))
    options = access_options(repo_root)
    observations = {row["url"]: row for row in payload["results"]}
    coverage: Counter[str] = Counter()
    counts: Counter[str] = Counter()
    by_category: dict[str, list[dict]] = defaultdict(list)
    for row in payload["results"]:
        cat = category(row)
        enriched = {
            "url": row["url"],
            "status": row["status"],
            "ok": row["ok"],
            "category": cat,
            "sources": row.get("sources", []),
            "error": row.get("error", ""),
        }
        counts[cat] += 1
        if cat != "ok":
            alternative = checked_alternative(row, options, observations, repo_root=repo_root)
            if alternative:
                enriched["alternative"] = alternative
                enriched["access_guide"] = f"discovery.html#{access_anchor(row['url'])}"
                coverage[alternative["coverage"]] += 1
            else:
                coverage["uncovered"] += 1
            by_category[cat].append(enriched)
    triage = {
        "generated_at": payload.get("generated_at", source_date(source)),
        "source": str(source.relative_to(repo_root)),
        "checked_urls": payload["checked_urls"],
        "ok": counts["ok"],
        "warnings": payload["checked_urls"] - counts["ok"],
        "alternative_records": coverage["record"],
        "context_only": coverage["context"],
        "without_alternative": coverage["uncovered"],
        "categories": dict(sorted(counts.items())),
        "note": "Warnings classify observed network behavior; bot-protected and rate-limited sources are not automatically stale.",
        "warnings_by_category": {
            key: value for key, value in sorted(by_category.items())
        },
    }
    lines = [
        "# External Link Triage",
        "",
        "Scoped network-link triage for public-facing repository hubs.",
        "",
        f"- Source report: `{source.relative_to(repo_root)}`",
        f"- Checked URLs: {triage['checked_urls']}",
        f"- OK: {triage['ok']}",
        f"- Warnings: {triage['warnings']}",
        f"- Same record, work or query: {triage['alternative_records']}",
        f"- Related context only: {triage['context_only']}",
        f"- Without a checked alternative: {triage['without_alternative']}",
        "",
        "External alternatives require a successful GET in this scan. "
        "The site-hosted PhilPeople snapshot is checked against its reviewed content hash. "
        "The original warnings remain visible. "
        "See the [access directory](../discovery.html#access-alternatives) for limits and full texts.",
        "",
        "## Categories",
        "",
        "| Category | Count | Meaning |",
        "| --- | ---: | --- |",
    ]
    review = source.with_name(f"link_and_identifier_review_{source_date(source)}.md")
    if review.is_file():
        triage["review"] = str(review.relative_to(repo_root))
        start = lines.index("## Categories")
        lines[start:start] = [
            f"[Source review and access alternatives]({review.name})",
            "",
        ]
    meanings = {
        "ok": "Returned a 2xx/3xx response.",
        "bot-protected-or-rate-limited": "Likely blocks automated checks; verify manually before replacing.",
        "verified-via-doi-registry": "DOI landing page returned 403/429, but the doi.org handle registry confirms the DOI is registered; the page itself is unverified.",
        "needs-replacement": "Returned 404 (or the DOI handle registry reports the DOI as not found) and should be replaced or removed if no longer valid.",
        "upstream-transient": "Server-side outage or temporary upstream failure.",
        "timeout": "Timed out under the bounded checker timeout.",
        "connection-failure": "Could not connect during this run.",
        "review": "Unexpected status requiring manual review.",
    }
    for key, count in sorted(counts.items()):
        lines.append(
            f"| `{key}` | {count} | {meanings.get(key, 'Manual review needed.')} |"
        )
    for key, items in sorted(by_category.items()):
        lines.extend(
            ["", f"## {key}", "", "| Status | URL | Alternative | Sources |", "| ---: | --- | --- | --- |"]
        )
        for item in items:
            sources = ", ".join(list(dict.fromkeys(item["sources"]))[:3])
            alt = item.get("alternative")
            route = "Review required"
            if alt:
                guide = item["access_guide"]
                route = f"[{alt['label']}]({alt['url']}) ({alt['coverage']}) · [Source notes](../{guide})"
            lines.append(f"| {item['status']} | <{item['url']}> | {route} | {sources} |")
    return triage, "\n".join(lines).rstrip() + "\n"


def outputs(
    source: Path | None = None, *, repo_root: Path | None = None
) -> dict[Path, str]:
    repo_root = REPO_ROOT if repo_root is None else repo_root
    payload, markdown = build(source, repo_root=repo_root)
    date = source_date(repo_root / payload["source"])
    return {
        repo_root / "reports" / f"external_links_triage_{date}.json": json.dumps(
            payload, separators=(",", ":"), ensure_ascii=False
        )
        + "\n",
        repo_root / "reports" / f"external_links_triage_{date}.md": markdown,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Fail if triage outputs are stale"
    )
    args = parser.parse_args()
    stale = []
    for path, content in outputs().items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                stale.append(str(path.relative_to(REPO_ROOT)))
        else:
            path.write_text(content, encoding="utf-8")
    if stale:
        raise SystemExit("Stale external-link triage files: " + ", ".join(stale))
    print(("checked" if args.check else "wrote") + " external-link triage")


if __name__ == "__main__":
    main()
