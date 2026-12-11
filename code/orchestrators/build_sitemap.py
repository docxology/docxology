#!/usr/bin/env python3
"""Generate sitemap.xml from index-priority static pages and work landing pages."""

from __future__ import annotations

import argparse
import html
import json
import re
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import docxology_tools  # noqa: E402,F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)

REPO_ROOT = Path(__file__).resolve().parents[2]
OUT = REPO_ROOT / "sitemap.xml"

from docxology_tools.sitemap_policy import INDEX_PRIORITY_STATIC, SITE_ORIGIN  # noqa: E402

from docxology_tools.art_collections import load_collections  # noqa: E402
from docxology_tools.artwork_pages import page_rel_path, sitemap_paths  # noqa: E402

from docxology_tools.report_paths import report_date_string  # noqa: E402
from docxology_tools.redirect_stubs import declared_stubs  # noqa: E402
from docxology_tools.software_project_pages import software_project_path  # noqa: E402
from docxology_tools.software_table import iter_software_rows  # noqa: E402
from build_work_years import year_archive_paths  # noqa: E402


def loc(rel: str) -> str:
    return SITE_ORIGIN + rel


def existing_lastmod(output: Path = OUT) -> str | None:
    if not output.exists():
        return None
    matches = re.findall(
        r"<lastmod>([^<]+)</lastmod>", output.read_text(encoding="utf-8")
    )
    return max(matches) if matches else None


def _fs_path(rel: str) -> str:
    """Map a sitemap rel path to the file whose git history dates it."""
    if rel == "" or rel.endswith("/"):
        return rel + "index.html"
    return rel


_BATCH_LATEST: dict[str, str] | None = None


def _batch_latest_map(repo_root: Path) -> dict[str, str]:
    """One newest-first ``git log --name-only`` walk; first mention of a path
    is the same commit ``git log -1 -- <path>`` reports (PERF-001 verified the
    principle; this machine walks the full history in under a second, versus
    ~1,374 per-URL subprocesses). Falls back to per-path probing if the walk
    fails so the caller keeps its fallback semantics.

    Depth contract: the walk sees only fetched commits. In a shallow checkout
    it ends at the boundary commit, so paths changed inside the window keep
    their in-window date and every other path is absent from the map (the
    caller then uses the global date). ``--check`` blanks ``<lastmod>`` before
    comparing, so the gate tolerates that; a run that *writes* sitemap.xml must
    fetch history deep enough to reach each file's last touch."""
    global _BATCH_LATEST
    if _BATCH_LATEST is not None:
        return _BATCH_LATEST
    try:
        result = subprocess.run(
            ["git", "log", "--name-only", "--format=%cs"],
            cwd=repo_root,
            capture_output=True,
            text=True,
            timeout=300,
        stdin=subprocess.DEVNULL)
    except OSError, subprocess.SubprocessError:
        _BATCH_LATEST = {}
        return _BATCH_LATEST
    latest: dict[str, str] = {}
    current_date: str | None = None
    for line in result.stdout.splitlines():
        if not line.strip():
            continue
        if len(line) >= 10 and line[4] == "-" and line[:4].isdigit():
            current_date = line
        elif line not in latest:
            latest[line] = current_date or ""
    _BATCH_LATEST = latest
    return _BATCH_LATEST


@lru_cache(maxsize=None)
def git_lastmod(rel: str, repo_root: Path = REPO_ROOT) -> str | None:
    """Last commit date (YYYY-MM-DD) for a path, or None if git is unavailable.

    Gives each URL an accurate per-page <lastmod> instead of one shared date.
    Uses the batch walk when available (see :func:`_batch_latest_map`); falls
    back to a per-path probe (and then to None). A path beyond a shallow
    boundary or outside git resolution returns None, so the caller keeps the
    global build date instead of inventing a per-file date.
    """
    batch = _batch_latest_map(repo_root)
    if batch:
        return batch.get(_fs_path(rel)) or None
    try:
        result = subprocess.run(
            ["git", "log", "-1", "--format=%cs", "--", _fs_path(rel)],
            cwd=repo_root,
            capture_output=True,
            text=True,
            timeout=60,
        stdin=subprocess.DEVNULL)
    except OSError, subprocess.SubprocessError:
        return None
    date = result.stdout.strip()
    return date or None


def url_entry(
    rel_path: str,
    changefreq: str,
    priority: str,
    lastmod: str,
    *,
    repo_root: Path = REPO_ROOT,
) -> str:
    entry_lastmod = git_lastmod(rel_path, repo_root) or lastmod
    return f"  <url><loc>{html.escape(loc(rel_path))}</loc><lastmod>{entry_lastmod}</lastmod><changefreq>{changefreq}</changefreq><priority>{priority}</priority></url>"


def generated_url_entry(
    rel_path: str, changefreq: str, priority: str, lastmod: str
) -> str:
    return f"  <url><loc>{html.escape(loc(rel_path))}</loc><lastmod>{lastmod}</lastmod><changefreq>{changefreq}</changefreq><priority>{priority}</priority></url>"


def catalog_routes(repo_root: Path) -> list[tuple[str, str, str]]:
    """Promote only year and project routes produced from the public catalogs."""
    routes: list[tuple[str, str, str]] = []
    works = repo_root / "data/works.json"
    if works.is_file():
        paths = year_archive_paths(json.loads(works.read_text(encoding="utf-8"))["works"])
        routes.extend((path, "monthly", "0.6") for path in paths)
    software = repo_root / "pages/SOFTWARE.md"
    if software.is_file():
        paths = {software_project_path(row.url) for row in iter_software_rows(software)}
        routes.extend((path, "monthly", "0.45") for path in sorted(paths - {""}))
    return routes


def sitemap_locs(
    lastmod: str | None = None, *, repo_root: Path = REPO_ROOT
) -> list[str]:
    """Absolute URLs included in sitemap.xml (for IndexNow and tests)."""
    date = lastmod or report_date_string()
    _ = date
    redirects = declared_stubs()
    locs = [loc(rel_path) for rel_path, _, _ in INDEX_PRIORITY_STATIC]
    locs.extend(loc(rel_path) for rel_path, _, _ in catalog_routes(repo_root))
    works_dir = repo_root / "works"
    if works_dir.exists():
        for path in sorted(works_dir.glob("*.html")):
            if path.name == "index.html" or f"works/{path.name}" in redirects:
                continue
            locs.append(loc(f"works/{path.name}"))
    videos_dir = repo_root / "videos"
    if videos_dir.exists():
        for path in sorted(videos_dir.glob("*.html")):
            if path.name == "index.html":
                continue
            locs.append(loc(f"videos/{path.name}"))
    payload = _artwork_payload(repo_root)
    locs.extend(loc(rel_path) for rel_path in sitemap_paths(payload))
    for collection in load_collections():
        locs.append(loc(f"art-collections/{collection.slug}.html"))
    return locs


def _artwork_payload(repo_root: Path) -> dict:
    """Load the artwork export the same way for both loc listing and rendering."""
    artwork_json = repo_root / "data" / "artworks.json"
    if not artwork_json.exists():
        return {"artworks": []}
    return json.loads(artwork_json.read_text(encoding="utf-8"))


def _artwork_lastmods(payload: dict, fallback: str) -> dict[str, str]:
    """Artwork page rel path -> lastmod date from the Flickr upload stamp."""
    return {
        page_rel_path(record): (str(record.get("date_upload", ""))[:10] or fallback)
        for record in payload.get("artworks", [])
    }


def render(lastmod: str | None = None, *, repo_root: Path = REPO_ROOT) -> str:
    date = lastmod or report_date_string()
    redirects = declared_stubs()
    entries = [
        url_entry(*row, date, repo_root=repo_root) for row in INDEX_PRIORITY_STATIC
    ]
    entries.extend(url_entry(*row, date, repo_root=repo_root) for row in catalog_routes(repo_root))
    works_dir = repo_root / "works"
    if works_dir.exists():
        for path in sorted(works_dir.glob("*.html")):
            if path.name == "index.html" or f"works/{path.name}" in redirects:
                continue
            entries.append(
                url_entry(
                    f"works/{path.name}",
                    "yearly",
                    "0.45",
                    date,
                    repo_root=repo_root,
                )
            )
    # Paper folder index.html pages are already covered by paper_pages builder;
    # full_text.md is NOT sitemapped (SEO invariant forbids /papers/ URLs in sitemap).
    videos_dir = repo_root / "videos"
    if videos_dir.exists():
        for path in sorted(videos_dir.glob("*.html")):
            if path.name == "index.html":
                continue
            entries.append(
                url_entry(
                    f"videos/{path.name}", "yearly", "0.35", date, repo_root=repo_root
                )
            )
    # Artwork pages: data-driven URL set (thin noindex pages excluded), with
    # <lastmod> taken from the Flickr upload date. Curated collection hubs are
    # git-dated like other static entries.
    payload = _artwork_payload(repo_root)
    lastmods = _artwork_lastmods(payload, date)
    for rel_path in sitemap_paths(payload):
        entries.append(
            generated_url_entry(
                rel_path, "monthly", "0.5", lastmods.get(rel_path, date)
            )
        )
    for collection in load_collections():
        entries.append(
            url_entry(
                f"art-collections/{collection.slug}.html",
                "monthly",
                "0.6",
                date,
                repo_root=repo_root,
            )
        )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(entries)
        + "\n</urlset>\n"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Fail if sitemap.xml is stale"
    )
    args = parser.parse_args()
    content = render(existing_lastmod() if args.check else None)
    if args.check:
        if not OUT.exists():
            raise SystemExit("Stale generated sitemap.xml: missing")

        import re as _re

        def _norm(s: str) -> str:
            """Blank out <lastmod> values: they are anchored to HEAD at
            generation time, so a lastmod-only difference is not staleness
            (mirrors build-stamp reuse semantics)."""
            return _re.sub(r"<lastmod>[^<]+</lastmod>", "<lastmod/>", s)

        on_disk = OUT.read_text(encoding="utf-8")
        if _norm(on_disk) == _norm(content):
            print("checked sitemap.xml (lastmod-only drift tolerated)")
            return
        if on_disk != content:
            # One bounded retry: under heavy machine load an individual
            # git_lastmod probe can hit its timeout and fall back to the build
            # date, making a single render non-deterministic. Re-render once
            # before declaring staleness so load-induced flakes don't fail the
            # gate (a genuinely stale sitemap still fails both renders).
            content = render(existing_lastmod())
            if _norm(OUT.read_text(encoding="utf-8")) != _norm(content):
                raise SystemExit("Stale generated sitemap.xml")
    else:
        OUT.write_text(content, encoding="utf-8")
    print(("checked" if args.check else "wrote") + " sitemap.xml")


if __name__ == "__main__":
    main()
