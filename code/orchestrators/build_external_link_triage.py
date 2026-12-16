#!/usr/bin/env python3
"""Build JSON and Markdown summaries from the scoped external-link report."""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import docxology_tools  # noqa: E402,F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)

REPO_ROOT = Path(__file__).resolve().parents[2]

from docxology_tools.report_paths import latest_report  # noqa: E402


def source_report() -> Path:
    return latest_report("external_links_[0-9]*.json")


def source_date(path: Path) -> str:
    return path.stem.removeprefix("external_links_")


def category(row: dict) -> str:
    host = urlparse(row["url"]).netloc.lower()
    status = int(row.get("status") or 0)
    if row.get("ok"):
        return "ok"
    registry = row.get("registry_status")
    if registry == "registered" and status in {403, 429}:
        return "verified-via-doi-registry"
    if registry == "not-found":
        return "needs-replacement"
    if status == 404:
        return "needs-replacement"
    if status in {401, 402, 403, 429, 999} or host in {
        "linkedin.com",
        "www.linkedin.com",
        "www.researchgate.net",
    }:
        return "bot-protected-or-rate-limited"
    if status in {500, 502, 503, 504}:
        return "upstream-transient"
    if status == 0 and "timed out" in row.get("error", "").lower():
        return "timeout"
    if status == 0:
        return "connection-failure"
    return "review"


def build(
    source: Path | None = None, *, repo_root: Path | None = None
) -> tuple[dict, str]:
    repo_root = REPO_ROOT if repo_root is None else repo_root
    source = source_report() if source is None else source
    payload = json.loads(source.read_text(encoding="utf-8"))
    rows = []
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
        rows.append(enriched)
        counts[cat] += 1
        if cat != "ok":
            by_category[cat].append(enriched)
    triage = {
        "generated_at": payload.get("generated_at", source_date(source)),
        "source": str(source.relative_to(repo_root)),
        "checked_urls": payload["checked_urls"],
        "ok": counts["ok"],
        "warnings": payload["checked_urls"] - counts["ok"],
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
        "",
        "## Categories",
        "",
        "| Category | Count | Meaning |",
        "| --- | ---: | --- |",
    ]
    review = source.with_name(f"link_and_identifier_review_{source_date(source)}.md")
    if review.is_file():
        triage["review"] = str(review.relative_to(repo_root))
        lines[8:8] = [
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
            ["", f"## {key}", "", "| Status | URL | Sources |", "| ---: | --- | --- |"]
        )
        for item in items[:80]:
            sources = ", ".join(list(dict.fromkeys(item["sources"]))[:3])
            lines.append(f"| {item['status']} | <{item['url']}> | {sources} |")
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
