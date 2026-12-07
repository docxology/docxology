#!/usr/bin/env python3
"""Build a full public GitHub repository inventory and searchable HTML page."""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import docxology_tools  # noqa: E402,F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)

REPO_ROOT = Path(__file__).resolve().parents[2]
JSON_OUT = REPO_ROOT / "data" / "github-repositories.json"
PRIMARY_HTML_OUT = REPO_ROOT / "repositories.html"
FORKS_HTML_OUT = REPO_ROOT / "repositories-forks.html"

from docxology_tools.build_stamp import footer_build_stamp_html, reuse_on_disk_stamp  # noqa: E402
from docxology_tools.software_table import iter_software_rows  # noqa: E402
from docxology_tools.site_nav import (  # noqa: E402
    BREADCRUMB_CSS,
    HEAD_EXTRAS,
    INTERACTIVE_SCRIPTS,
    MENU_ESC_SCRIPT,
    breadcrumb_jsonld_script,
    render_breadcrumb,
    render_nav,
)

REPO_INVENTORY_SCRIPT = '<script src="/js/repo-inventory.js?v=20260813" defer></script>'

_PRIMARY_BREADCRUMB = [("Home", ""), ("Repositories", "repositories.html")]
_FORKS_BREADCRUMB = [
    ("Home", ""),
    ("Repositories", "repositories.html"),
    ("Forks", "repositories-forks.html"),
]


def _webpage_ld(path: str, name: str, description: str) -> dict[str, Any]:
    return {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "@id": f"https://danielarifriedman.com/{path}#page",
        "name": name,
        "description": description,
        "url": f"https://danielarifriedman.com/{path}",
        "isPartOf": {"@id": "https://danielarifriedman.com/#website"},
    }


def _head_extra(breadcrumb: list[tuple[str, str]], webpage_ld: dict[str, Any]) -> str:
    return (
        f"    <style>{BREADCRUMB_CSS}</style>\n"
        f'    <script type="application/ld+json">\n{json.dumps(webpage_ld, indent=4, ensure_ascii=False)}\n    </script>\n'
        f"{breadcrumb_jsonld_script(breadcrumb)}\n"
    )


OWNERS = ("docxology", "ActiveInferenceInstitute")
USER_AGENT = "docxology-github-inventory/1.0 (+https://danielarifriedman.com/)"
BASELINE_PATH = REPO_ROOT / "data" / "github-repositories-baseline.json"


def request_json(url: str, timeout: int = 30) -> Any:
    headers = {"Accept": "application/vnd.github+json", "User-Agent": USER_AGENT}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))


def fetch_profile(owner: str) -> dict[str, Any]:
    data = request_json(f"https://api.github.com/users/{owner}")
    return {
        "login": data.get("login", owner),
        "html_url": data.get("html_url", f"https://github.com/{owner}"),
        "public_repos": data.get("public_repos", 0),
        "updated_at": data.get("updated_at", ""),
    }


# Finite request budget, shared contract with paired-publication readers.
MAX_GITHUB_PAGES = 20


def is_explicitly_public(repo: object) -> bool:
    return (
        isinstance(repo, dict)
        and repo.get("private") is False
        and repo.get("visibility") == "public"
    )


def fetch_repositories(owner: str) -> list[dict[str, Any]]:
    repos: list[dict[str, Any]] = []
    seen: set[int] = set()
    for page in range(1, MAX_GITHUB_PAGES + 1):
        url = f"https://api.github.com/users/{owner}/repos?per_page=100&page={page}&sort=updated&direction=desc"
        batch = request_json(url)
        if not isinstance(batch, list) or len(batch) > 100:
            raise RuntimeError("GitHub repository page must be a bounded records list")
        for item in batch:
            if (
                not isinstance(item, dict)
                or type(item.get("id")) is not int
                or item["id"] <= 0
            ):
                raise RuntimeError(
                    "GitHub repository record needs an exact positive numeric identity"
                )
            if item["id"] in seen:
                raise RuntimeError("GitHub repository pagination repeated an identity")
            if not isinstance(item.get("name"), str) or not item["name"].strip():
                raise RuntimeError("GitHub repository record needs a nonempty name")
            if not is_explicitly_public(item):
                raise RuntimeError(
                    "GitHub inventory source contains a repository without explicit public visibility"
                )
            seen.add(item["id"])
        repos.extend(batch)
        if len(batch) < 100:
            return repos
    raise RuntimeError(
        f"GitHub repository pagination reached its {MAX_GITHUB_PAGES}-page request bound incomplete"
    )


def curated_keys(path: Path = REPO_ROOT / "pages" / "SOFTWARE.md") -> set[str]:
    if not path.is_file():
        raise SystemExit("Missing software catalog source")
    return {f"{row.owner}/{row.name}".lower() for row in iter_software_rows(path)}


def normalize_repo(
    repo: dict[str, Any], curated: set[str], generated_at: str
) -> dict[str, Any]:
    owner = repo.get("owner", {}).get("login", "")
    name = repo.get("name", "")
    key = f"{owner.lower()}/{name.lower()}"
    pushed_at = repo.get("pushed_at") or ""
    updated_at = repo.get("updated_at") or ""
    recent_since = dt.datetime.fromisoformat(
        generated_at.replace("Z", "+00:00")
    ) - dt.timedelta(days=90)
    try:
        updated_dt = dt.datetime.fromisoformat(updated_at.replace("Z", "+00:00"))
        recently_updated = updated_dt >= recent_since
    except ValueError:
        recently_updated = False
    return {
        # ``full_name`` is mutable: a repository can be transferred, deleted,
        # and recreated under the same owner/name.  Preserve both immutable
        # GitHub identities so downstream review decisions cannot accidentally
        # acknowledge a different repository with a recycled path.
        "github_id": repo.get("id") if isinstance(repo.get("id"), int) else None,
        "github_node_id": (
            repo.get("node_id") if isinstance(repo.get("node_id"), str) else ""
        ),
        "name": name,
        "full_name": repo.get("full_name", f"{owner}/{name}"),
        "owner": owner,
        "html_url": repo.get("html_url", ""),
        "description": repo.get("description") or "",
        "homepage": repo.get("homepage") or "",
        "language": repo.get("language") or "",
        "stars": repo.get("stargazers_count", 0),
        "forks": repo.get("forks_count", 0),
        "watchers": repo.get("watchers_count", 0),
        "open_issues": repo.get("open_issues_count", 0),
        "visibility": repo.get("visibility"),
        "private": repo.get("private"),
        "fork": bool(repo.get("fork", False)),
        "archived": bool(repo.get("archived", False)),
        "disabled": bool(repo.get("disabled", False)),
        "is_template": bool(repo.get("is_template", False)),
        "topics": repo.get("topics") or [],
        "license": (repo.get("license") or {}).get("spdx_id", ""),
        "default_branch": repo.get("default_branch", ""),
        "created_at": repo.get("created_at", ""),
        "updated_at": updated_at,
        "pushed_at": pushed_at,
        "curated": key in curated,
        "recently_updated": recently_updated,
    }


def count_repositories(repositories: list[dict[str, Any]]) -> dict[str, int]:
    return {
        "total": len(repositories),
        "docxology": sum(1 for repo in repositories if repo["owner"] == "docxology"),
        "ActiveInferenceInstitute": sum(
            1 for repo in repositories if repo["owner"] == "ActiveInferenceInstitute"
        ),
        "curated": sum(1 for repo in repositories if repo["curated"]),
        "uncataloged": sum(1 for repo in repositories if not repo["curated"]),
        "forks": sum(1 for repo in repositories if repo["fork"]),
        "archived": sum(1 for repo in repositories if repo["archived"]),
        "public": sum(1 for repo in repositories if not repo["private"]),
        "private": sum(1 for repo in repositories if repo["private"]),
        "recently_updated": sum(1 for repo in repositories if repo["recently_updated"]),
    }


def build_payload() -> dict[str, Any]:
    generated_at = (
        dt.datetime.now(dt.timezone.utc)
        .replace(microsecond=0)
        .isoformat()
        .replace("+00:00", "Z")
    )
    curated = curated_keys()
    profiles = {}
    repositories = []
    warnings = []
    for owner in OWNERS:
        profile = fetch_profile(owner)
        repos = fetch_repositories(owner)
        profiles[owner] = profile
        if profile["public_repos"] != len(repos):
            warnings.append(
                f"{owner} profile public_repos={profile['public_repos']} but fetched {len(repos)} repositories"
            )
        repositories.extend(
            normalize_repo(repo, curated, generated_at) for repo in repos
        )
    repositories.sort(key=lambda repo: (repo["owner"].lower(), repo["name"].lower()))
    primary_repositories = [repo for repo in repositories if not repo["fork"]]
    fork_repositories = [repo for repo in repositories if repo["fork"]]
    counts = count_repositories(repositories)
    counts["primary_total"] = len(primary_repositories)
    counts["primary_docxology"] = sum(
        1 for repo in primary_repositories if repo["owner"] == "docxology"
    )
    counts["primary_ActiveInferenceInstitute"] = sum(
        1
        for repo in primary_repositories
        if repo["owner"] == "ActiveInferenceInstitute"
    )
    counts["fork_docxology"] = sum(
        1 for repo in fork_repositories if repo["owner"] == "docxology"
    )
    counts["fork_ActiveInferenceInstitute"] = sum(
        1 for repo in fork_repositories if repo["owner"] == "ActiveInferenceInstitute"
    )
    languages = sorted(
        {repo["language"].strip().lower() for repo in repositories if repo["language"]}
    )
    return {
        "generated_at": generated_at,
        "source": "GitHub REST API /users/{owner}/repos",
        "owners": list(OWNERS),
        "profiles": profiles,
        "counts": counts,
        "warnings": warnings,
        "repositories": repositories,
        "languages": languages,
    }


def h(value: object) -> str:
    return html.escape(str(value), quote=True)


VISUAL_EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF\ufe0f]")


def strip_visual_emoji(value: str) -> str:
    return re.sub(r"\s{2,}", " ", VISUAL_EMOJI_RE.sub("", value)).strip()


def render_rows(repositories: list[dict[str, Any]]) -> str:
    rows = []
    for repo in repositories:
        description = strip_visual_emoji(repo["description"])
        flags = []
        if repo["curated"]:
            flags.append("curated")
        if repo["fork"]:
            flags.append("fork")
        if repo["archived"]:
            flags.append("archived")
        if repo["recently_updated"]:
            flags.append("recent")
        flag_text = ", ".join(flags) if flags else "uncataloged"
        searchable = " ".join(
            [
                repo["name"],
                repo["full_name"],
                description,
                repo["language"].lower(),
                repo["owner"],
                flag_text,
                " ".join(repo.get("topics", [])),
            ]
        ).lower()
        rows.append(
            f"""                    <tr data-owner="{h(repo["owner"])}" data-curated="{str(repo["curated"]).lower()}" data-fork="{str(repo["fork"]).lower()}" data-archived="{str(repo["archived"]).lower()}" data-recent="{str(repo["recently_updated"]).lower()}" data-visibility="{h("private" if repo["private"] else "public")}" data-language="{h((repo["language"] or "").lower())}" data-search="{h(searchable)}">
                        <td><a href="{h(repo["html_url"])}">{h(repo["full_name"])}</a><span>{h(description)}</span></td>
                        <td>{h(repo["language"] or "—")}</td>
                        <td>{h(repo["stars"])}</td>
                        <td>{h(repo["forks"])}</td>
                        <td>{h(repo["updated_at"][:10])}</td>
                        <td>{h(flag_text)}</td>
                    </tr>"""
        )
    return "\n".join(rows)


def render_html(
    payload: dict[str, Any], *, forks: bool = False, existing_html: str | None = None
) -> str:
    footer_stamp = footer_build_stamp_html()
    all_counts = payload["counts"]
    repositories = [repo for repo in payload["repositories"] if repo["fork"] is forks]
    counts = count_repositories(repositories)
    rows = render_rows(repositories)
    path = "repositories-forks.html" if forks else "repositories.html"
    canonical_url = f"https://danielarifriedman.com/{path}"
    breadcrumb = _FORKS_BREADCRUMB if forks else _PRIMARY_BREADCRUMB
    page_title = (
        "Forked GitHub Repositories — Daniel Ari Friedman & AII"
        if forks
        else "Primary GitHub Repositories — Daniel Ari Friedman & AII"
    )
    page_description = (
        f"Fork archive for {counts['total']} public GitHub forks from docxology and AII, separated from the primary repository inventory."
        if forks
        else f"Search {counts['total']} primary public GitHub repositories from docxology and AII, excluding forks."
    )
    h1 = (
        "Forked GitHub Repository Archive"
        if forks
        else "Primary GitHub Repository Inventory"
    )
    sub = (
        "Forked repositories are separated from the primary software inventory so upstream-origin mirrors do not crowd the project list."
        if forks
        else "Searchable non-fork software map for Daniel Ari Friedman, docxology, and Active Inference Institute repositories."
    )
    route_blurb = (
        "Forks are preserved here for provenance and discovery, while the main inventory stays focused on primary repositories."
        if forks
        else "Route from the primary GitHub inventory into curated publications, software, domain pages, and machine-readable exports."
    )
    fork_route_card = (
        '<a class="inventory-route-card" href="repositories.html"><strong>Primary repository inventory</strong><span>Return to non-fork docxology and Active Inference Institute repositories.</span></a>'
        if forks
        else '<a class="inventory-route-card" href="repositories-forks.html"><strong>Fork archive</strong><span>Forked repositories are indexed separately for provenance and upstream tracking.</span></a>'
    )
    coverage_label = (
        "Fork Repository Coverage" if forks else "Primary Repository Coverage"
    )
    coverage_blurb = (
        "Generated from the GitHub REST API; forks are intentionally split away from the primary repository list."
        if forks
        else "Generated from the GitHub REST API and cross-marked against the curated software catalog; forks are listed separately."
    )
    related_count_card = (
        f'<div><strong>{all_counts["primary_total"]}</strong><a href="repositories.html">Primary repos</a></div>'
        if forks
        else f'<div><strong>{all_counts["forks"]}</strong><a href="repositories-forks.html">Forks archived separately</a></div>'
    )
    search_heading = (
        "Search and Filter Forks" if forks else "Search and Filter Primary Repositories"
    )
    search_blurb = (
        "Filter forked repositories by owner, curation status, language, recency, and text across names, topics, and descriptions."
        if forks
        else "Filter primary repositories by owner, curation status, language, recency, and text across names, topics, and descriptions."
    )
    webpage_ld = _webpage_ld(path, page_title, page_description)
    warning = ""
    if payload["warnings"]:
        warning = f'<p class="note">Warnings: {h("; ".join(payload["warnings"]))}</p>'
    language_options = "\n".join(
        f'                <option value="{h(language)}">{h(language)}</option>'
        for language in sorted(
            {
                repo["language"].strip().lower()
                for repo in repositories
                if repo["language"]
            }
        )
    )
    rendered = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{h(page_title)}</title>
    <meta name="description" content="{h(page_description)}">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="{h(canonical_url)}">
    <link rel="icon" type="image/x-icon" href="/favicon.ico">
    <link rel="manifest" href="/manifest.json">
    <link rel="alternate" type="application/json" href="/data/github-repositories.json" title="GitHub repositories JSON">
{HEAD_EXTRAS}
    <meta property="og:type" content="website">
    <meta property="og:title" content="{h(page_title)}">
    <meta property="og:description" content="{h(page_description)}">
    <meta property="og:url" content="{h(canonical_url)}">
    <meta property="og:image" content="https://danielarifriedman.com/og-software.jpg">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:image:alt" content="{h(page_title)}">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{h(page_title)}">
    <meta name="twitter:description" content="{h(page_description)}">
    <meta name="twitter:image" content="https://danielarifriedman.com/og-software.jpg">
    <meta name="twitter:image:alt" content="{h(page_title)}">
    <link rel="stylesheet" href="style.css?v=site-20261103a">
    <style>
        .inventory-controls{{display:flex;flex-wrap:wrap;gap:.65rem;align-items:center;margin:1rem 0}}
        .inventory-search{{flex:1 1 260px;min-width:0;background:var(--bg-card);border:1px solid var(--border);border-radius:8px;color:var(--text-primary);padding:.75rem .9rem}}
        .filter-chip{{border:1px solid var(--border);background:var(--bg-card);color:var(--text-secondary);border-radius:8px;padding:.62rem .78rem;cursor:pointer}}
        .filter-chip.active{{border-color:var(--gold);color:var(--gold)}}
        .inventory-table-wrap{{overflow:auto;border:1px solid var(--border);border-radius:8px;background:var(--bg-card)}}
        .inventory-table{{width:100%;border-collapse:collapse;min-width:840px}}
        .inventory-table th,.inventory-table td{{border-bottom:1px solid var(--border);padding:.75rem;text-align:left;vertical-align:top}}
        .inventory-table th{{font-size:.74rem;text-transform:uppercase;letter-spacing:.08em;color:var(--text-muted);background:rgba(255,255,255,.03)}}
        .inventory-table td{{font-size:.86rem;color:var(--text-secondary)}}
        .inventory-table td:first-child a{{display:block;color:var(--gold);font-weight:700}}
        .inventory-table td:first-child span{{display:block;margin-top:.25rem;max-width:680px;line-height:1.45}}
        .inventory-counts{{display:grid;grid-template-columns:repeat(auto-fit,minmax(145px,1fr));gap:.75rem;margin-top:1rem}}
        .inventory-counts div{{border:1px solid var(--border);border-radius:8px;padding:.85rem;background:var(--bg-card)}}
        .inventory-counts strong{{display:block;color:#fff;font-size:1.35rem}}
        .note{{color:var(--text-muted);font-size:.84rem}}
        .inventory-select{{padding:.62rem .78rem;border-radius:8px;border:1px solid var(--border);background:var(--bg-card);color:var(--text-secondary)}}
        .inventory-route-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:.85rem;margin-top:1.25rem}}
        .inventory-route-card{{display:block;border:1px solid var(--border);border-radius:8px;background:var(--bg-card);padding:1rem;text-decoration:none}}
        .inventory-route-card strong{{display:block;color:var(--gold);font-size:.95rem;margin-bottom:.25rem}}
        .inventory-route-card span{{display:block;color:var(--text-secondary);font-size:.82rem;line-height:1.45}}
        .topic-routes{{display:flex;flex-wrap:wrap;gap:.55rem;margin:1rem 0 0}}
        .topic-routes a{{display:inline-flex;border:1px solid var(--border);border-radius:999px;padding:.35rem .7rem;background:rgba(255,255,255,.03);font-size:.78rem;color:var(--text-secondary);text-decoration:none}}
        .topic-routes a:hover{{border-color:var(--gold);color:var(--gold)}}
    </style>
{_head_extra(breadcrumb, webpage_ld)}</head>
<body>
    <a href="#main" class="skip-link">Skip to main content</a>
{render_nav()}
{render_breadcrumb(breadcrumb)}
    <header class="page-hero">
        <h1>{h(h1)}</h1>
        <p class="sub">{h(sub)}</p>
    </header>
    <main id="main" class="main">
        <section class="section">
            <div class="section-header">
                <h2>Open Source Research Software</h2>
                <p>{h(route_blurb)}</p>
                <div class="section-divider"></div>
            </div>
            <div class="inventory-route-grid" aria-label="Repository inventory routes">
                <a class="inventory-route-card" href="software.html"><strong>Curated software catalog</strong><span>Owned projects and Active Inference Institute contributions with publication links.</span></a>
                <a class="inventory-route-card" href="publications.html"><strong>Publication catalog</strong><span>Search works across Active Inference, entomology, cognitive security, art, and biology.</span></a>
                <a class="inventory-route-card" href="works/"><strong>Per-work landing pages</strong><span>Canonical pages for bibliography entries, citations, abstracts, and related works.</span></a>
                <a class="inventory-route-card" href="domain-active-inference.html"><strong>Active Inference software</strong><span>GNN, CEREBRUM, FEP formalization, belief sharing, and educational infrastructure.</span></a>
                <a class="inventory-route-card" href="domain-computational.html"><strong>Computational methods</strong><span>Reproducible research templates, MDKV, discovery engines, and developer tooling.</span></a>
                <a class="inventory-route-card" href="catalog.html"><strong>Data catalog</strong><span>JSON exports for works, software, people, organizations, claims, and repository inventory.</span></a>
                {fork_route_card}
            </div>
            <div class="topic-routes" aria-label="High-interest repository searches">
                <a href="search.html?q=active%20inference" rel="nofollow">Active Inference</a>
                <a href="search.html?q=mdkv" rel="nofollow">MDKV</a>
                <a href="search.html?q=p3if" rel="nofollow">P3IF</a>
                <a href="search.html?q=cognitive%20security" rel="nofollow">Cognitive security</a>
                <a href="search.html?q=computational%20biology" rel="nofollow">Computational biology</a>
                <a href="search.html?q=SpikingBrain" rel="nofollow">SpikingBrain</a>
            </div>
        </section>
        <section class="section section-alt">
            <div class="section-header">
                <h2>{h(coverage_label)}</h2>
                <p>{h(coverage_blurb)}</p>
                <div class="section-divider"></div>
            </div>
            <div class="inventory-counts">
                <div><strong>{counts["total"]}</strong>{"Fork repos" if forks else "Primary repos"}</div>
                <div><strong>{counts["docxology"]}</strong>docxology</div>
                <div><strong>{counts["ActiveInferenceInstitute"]}</strong>AII</div>
                <div><strong>{counts["curated"]}</strong>Curated in software catalog</div>
                <div><strong>{counts["public"]}</strong>Public visibility</div>
                <div><strong>{counts["private"]}</strong>Private visibility</div>
                {related_count_card}
                <div><strong>{counts["archived"]}</strong>Archived</div>
                <div><strong>{counts["recently_updated"]}</strong>Updated in 90 days</div>
            </div>
            {warning}
        </section>
        <section class="section">
            <div class="section-header">
                <h2>{h(search_heading)}</h2>
                <p>{h(search_blurb)}</p>
                <div class="section-divider"></div>
            </div>
            <div class="inventory-controls">
                <input id="inventorySearch" class="inventory-search" type="search" aria-label="Search repositories" placeholder="Search repositories, languages, descriptions, topics..." autocomplete="off">
                <select id="inventoryLanguage" class="inventory-select" aria-label="Filter by language">
                    <option value="">All languages</option>
{language_options}
                </select>
                <button class="filter-chip active" data-filter="all">All</button>
                <button class="filter-chip" data-filter="docxology">docxology</button>
                <button class="filter-chip" data-filter="aii">AII</button>
                <button class="filter-chip" data-filter="curated">Curated</button>
                <button class="filter-chip" data-filter="uncataloged">Uncataloged</button>
                <button class="filter-chip" data-filter="archived">Archived</button>
                <button class="filter-chip" data-filter="recent">Recent</button>
                <button class="filter-chip" data-filter="public">Public</button>
                <button class="filter-chip" data-filter="private">Private</button>
            </div>
            <p id="inventoryResultCount" class="note"></p>
            <div class="inventory-table-wrap">
                <table class="inventory-table">
                    <thead><tr><th>Repository</th><th>Language</th><th>Stars</th><th>Forks</th><th>Updated</th><th>Flags</th></tr></thead>
                    <tbody id="inventoryRows">
{rows}
                    </tbody>
                </table>
            </div>
            <p class="note">Generated at {h(payload["generated_at"])}. Curated flags are derived from <a href="software.html">software.html</a> / <a href="pages/SOFTWARE.md">pages/SOFTWARE.md</a>.</p>
        </section>
    </main>
    <footer role="contentinfo">
        <div class="footer-rule" aria-hidden="true"></div>
        <p>Daniel Ari Friedman, PhD · <a href="data/github-repositories.json">github-repositories.json</a></p>
        {footer_stamp}
    </footer>
{REPO_INVENTORY_SCRIPT}
{INTERACTIVE_SCRIPTS}
{MENU_ESC_SCRIPT}</body>
</html>
"""
    return reuse_on_disk_stamp(rendered, existing_html)


def require_public_inventory(payload: dict[str, Any]) -> None:
    repositories = payload.get("repositories")
    if not isinstance(repositories, list):
        raise SystemExit("GitHub inventory must contain a repositories list")
    if not all(is_explicitly_public(repo) for repo in repositories):
        raise SystemExit(
            "GitHub inventory contains a repository without explicit public visibility"
        )


def write_outputs(payload: dict[str, Any]) -> None:
    require_public_inventory(payload)
    JSON_OUT.parent.mkdir(parents=True, exist_ok=True)
    JSON_OUT.write_text(
        json.dumps(payload, separators=(",", ":"), ensure_ascii=False) + "\n", encoding="utf-8"
    )
    write_cached_html_outputs(payload)


def write_cached_html_outputs(
    payload: dict[str, Any],
    *,
    primary_html_out: Path = PRIMARY_HTML_OUT,
    forks_html_out: Path = FORKS_HTML_OUT,
) -> None:
    """Render deterministic inventory pages from an already-refreshed cache."""
    require_public_inventory(payload)
    existing_primary = (
        primary_html_out.read_text(encoding="utf-8")
        if primary_html_out.exists()
        else None
    )
    existing_forks = (
        forks_html_out.read_text(encoding="utf-8") if forks_html_out.exists() else None
    )
    primary_html_out.write_text(
        render_html(payload, existing_html=existing_primary), encoding="utf-8"
    )
    forks_html_out.write_text(
        render_html(payload, forks=True, existing_html=existing_forks), encoding="utf-8"
    )


def load_cached_payload(json_out: Path = JSON_OUT) -> dict[str, Any]:
    """Load the immutable-in-process inventory input for local page rendering."""
    if not json_out.is_file():
        raise SystemExit("Missing GitHub inventory JSON cache")
    try:
        payload = json.loads(json_out.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise SystemExit(f"Invalid GitHub inventory JSON cache: {exc}") from exc
    if not isinstance(payload, dict):
        raise SystemExit("GitHub inventory JSON cache must contain a repositories list")
    require_public_inventory(payload)
    return payload


def has_immutable_repository_identity(repo: dict[str, Any]) -> bool:
    """Return whether a normalized repository retains both GitHub identities."""
    return (
        isinstance(repo.get("github_id"), int)
        and not isinstance(repo.get("github_id"), bool)
        and repo["github_id"] > 0
        and isinstance(repo.get("github_node_id"), str)
        and bool(repo["github_node_id"].strip())
    )


def render_cached_inventory_outputs(
    *,
    json_out: Path = JSON_OUT,
    primary_html_out: Path = PRIMARY_HTML_OUT,
    forks_html_out: Path = FORKS_HTML_OUT,
) -> None:
    """Refresh local catalog flags and rebuild pages without contacting GitHub."""
    payload = load_cached_payload(json_out)
    projected = project_curated_membership(
        payload, curated_keys(json_out.parent.parent / "pages" / "SOFTWARE.md")
    )
    if projected != payload:
        json_out.write_text(
            json.dumps(projected, separators=(",", ":"), ensure_ascii=False) + "\n", encoding="utf-8"
        )
    write_cached_html_outputs(
        projected,
        primary_html_out=primary_html_out,
        forks_html_out=forks_html_out,
    )


def project_curated_membership(
    payload: dict[str, Any], curated: set[str]
) -> dict[str, Any]:
    """Derive catalog membership without changing retained API observations."""
    repositories = [
        dict(repo, curated=f"{repo['owner']}/{repo['name']}".lower() in curated)
        for repo in payload["repositories"]
    ]
    return {
        **payload,
        "repositories": repositories,
        "counts": {**payload["counts"], **count_repositories(repositories)},
    }


def check_outputs(
    *,
    json_out: Path = JSON_OUT,
    primary_html_out: Path = PRIMARY_HTML_OUT,
    forks_html_out: Path = FORKS_HTML_OUT,
    baseline_path: Path = BASELINE_PATH,
) -> None:
    if (
        not json_out.exists()
        or not primary_html_out.exists()
        or not forks_html_out.exists()
    ):
        raise SystemExit("Missing GitHub inventory outputs")
    payload = load_cached_payload(json_out)
    if not payload.get("repositories"):
        raise SystemExit("GitHub inventory has no repositories")
    missing_identity = [
        str(repo.get("full_name") or "<unnamed>")
        for repo in payload["repositories"]
        if not isinstance(repo, dict) or not has_immutable_repository_identity(repo)
    ]
    if missing_identity:
        raise SystemExit(
            "GitHub inventory is missing immutable github_id/github_node_id for: "
            + ", ".join(missing_identity)
        )
    if payload != project_curated_membership(
        payload, curated_keys(json_out.parent.parent / "pages" / "SOFTWARE.md")
    ):
        raise SystemExit(
            "GitHub inventory curated membership is stale; run render_github_inventory.py"
        )
    counts = payload.get("counts", {})
    if (
        counts.get("docxology", 0) <= 0
        or counts.get("ActiveInferenceInstitute", 0) <= 0
    ):
        raise SystemExit("GitHub inventory is missing one of the required owners")
    if baseline_path.exists():
        baseline = json.loads(baseline_path.read_text(encoding="utf-8"))
        base_counts = baseline.get("counts", {})
        for key in [
            "total",
            "docxology",
            "ActiveInferenceInstitute",
            "forks",
            "archived",
        ]:
            delta = counts.get(key, 0) - base_counts.get(key, 0)
            if delta:
                print(
                    f"warning: github inventory count delta for {key}: {base_counts.get(key, 0)} -> {counts.get(key, 0)} ({delta:+})"
                )
    all_counts = payload.get("counts", {})
    primary_repos = [
        repo for repo in payload.get("repositories", []) if not repo.get("fork")
    ]
    fork_repos = [repo for repo in payload.get("repositories", []) if repo.get("fork")]
    primary_counts = count_repositories(primary_repos)
    fork_counts = count_repositories(fork_repos)
    html_text = primary_html_out.read_text(encoding="utf-8")
    forks_html = forks_html_out.read_text(encoding="utf-8")
    expected_html = render_html(payload, existing_html=html_text)
    expected_forks_html = render_html(payload, forks=True, existing_html=forks_html)
    if html_text != expected_html:
        raise SystemExit(
            "repositories.html is stale relative to data/github-repositories.json; "
            "run render_github_inventory.py to rebuild deterministic pages"
        )
    if forks_html != expected_forks_html:
        raise SystemExit(
            "repositories-forks.html is stale relative to data/github-repositories.json; "
            "run render_github_inventory.py to rebuild deterministic pages"
        )
    if (
        "Primary GitHub Repository Inventory" not in html_text
        or "github-repositories.json" not in html_text
    ):
        raise SystemExit("repositories.html missing expected inventory markers")
    if (
        "Forked GitHub Repository Archive" not in forks_html
        or "github-repositories.json" not in forks_html
    ):
        raise SystemExit("repositories-forks.html missing expected inventory markers")
    if 'data-fork="true"' in html_text:
        raise SystemExit("repositories.html contains fork rows")
    if fork_counts["total"] > 0 and 'data-fork="true"' not in forks_html:
        raise SystemExit("repositories-forks.html is missing fork rows")
    for key in [
        "total",
        "docxology",
        "ActiveInferenceInstitute",
        "curated",
        "archived",
    ]:
        if f"<strong>{primary_counts.get(key)}</strong>" not in html_text:
            raise SystemExit(
                f"repositories.html rendered primary count is stale for {key}"
            )
        if f"<strong>{fork_counts.get(key)}</strong>" not in forks_html:
            raise SystemExit(
                f"repositories-forks.html rendered fork count is stale for {key}"
            )
    if f"<strong>{all_counts.get('forks')}</strong>" not in html_text:
        raise SystemExit("repositories.html missing fork archive count")
    if f"<strong>{all_counts.get('primary_total')}</strong>" not in forks_html:
        raise SystemExit("repositories-forks.html missing primary inventory count")
    if (
        "js/repo-inventory.js" not in html_text
        or "js/repo-inventory.js" not in forks_html
    ):
        raise SystemExit("inventory HTML missing external repo-inventory.js (CSP)")
    if (
        "<script>\n        const rows = Array.from" in html_text
        or "<script>\n        const rows = Array.from" in forks_html
    ):
        raise SystemExit(
            "inventory HTML still embeds inline filter script (blocked by CSP)"
        )
    print("checked GitHub repository inventory")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--check", action="store_true", help="Validate cached inventory outputs"
    )
    mode.add_argument(
        "--render-cached",
        action="store_true",
        help="Render the deterministic HTML pages from data/github-repositories.json without a network request",
    )
    args = parser.parse_args()
    if args.check:
        check_outputs()
        return
    if args.render_cached:
        render_cached_inventory_outputs()
        print("rendered GitHub repository inventory pages from cached data")
        return
    payload = build_payload()
    if payload.get("warnings"):
        raise SystemExit(
            "Refusing GitHub inventory with source count warnings; previous outputs preserved"
        )
    write_outputs(payload)
    counts = payload["counts"]
    print(
        "wrote GitHub inventory: "
        f"{counts['primary_total']} primary + {counts['forks']} forks "
        f"({counts['docxology']} docxology, {counts['ActiveInferenceInstitute']} AII total)"
    )


if __name__ == "__main__":
    main()
