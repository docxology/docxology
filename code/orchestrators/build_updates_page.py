#!/usr/bin/env python3
"""Generate updates.html from CHANGELOG.md."""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import docxology_tools  # noqa: E402,F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)

REPO_ROOT = Path(__file__).resolve().parents[2]
SOURCE = REPO_ROOT / "CHANGELOG.md"
THINKING_LOG = REPO_ROOT / "pages" / "THINKING_LOG.md"
OUT = REPO_ROOT / "updates.html"

from docxology_tools.generated_outputs import stale_output_paths, write_output_texts  # noqa: E402
from docxology_tools.build_stamp import footer_build_stamp_html  # noqa: E402
from docxology_tools.site_nav import (  # noqa: E402
    BREADCRUMB_CSS,
    HEAD_EXTRAS,
    INTERACTIVE_SCRIPTS,
    MENU_ESC_SCRIPT,
    breadcrumb_jsonld_script,
    render_breadcrumb,
)

_BREADCRUMB = [("Home", ""), ("Updates", "updates.html")]


def _head_extra() -> str:
    return f"    <style>{BREADCRUMB_CSS}</style>\n{breadcrumb_jsonld_script(_BREADCRUMB)}\n"


def h(value: object) -> str:
    return html.escape(str(value), quote=True)


VISUAL_EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF\ufe0f]")


def strip_visual_emoji(value: str) -> str:
    return re.sub(r"\s{2,}", " ", VISUAL_EMOJI_RE.sub("", value)).strip()


def inline_md(value: str) -> str:
    escaped = h(strip_visual_emoji(value))
    # Code spans are set aside first so an asterisk inside one (a glob such as
    # papers/*/metadata.json) never opens or closes emphasis.
    spans: list[str] = []

    def hold(match: re.Match[str]) -> str:
        spans.append(f"<code>{match.group(1)}</code>")
        return f"\x00{len(spans) - 1}\x00"

    escaped = re.sub(r"`([^`]+)`", hold, escaped)
    escaped = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', escaped)
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", escaped)
    return re.sub(r"\x00(\d+)\x00", lambda m: spans[int(m.group(1))], escaped)


def plain_md(value: str) -> str:
    """Inline markdown reduced to plain text for JSON-LD descriptions."""
    spans: list[str] = []

    def hold(match: re.Match[str]) -> str:
        spans.append(match.group(1))
        return f"\x00{len(spans) - 1}\x00"

    text = re.sub(r"`([^`]+)`", hold, strip_visual_emoji(value))
    text = re.sub(r"\[([^\]]+)\]\([^)\s]+\)", r"\1", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"\*([^*]+)\*", r"\1", text)
    return re.sub(r"\x00(\d+)\x00", lambda m: spans[int(m.group(1))], text)


def parse_changelog(text: str | None = None) -> list[dict]:
    if text is None:
        text = SOURCE.read_text(encoding="utf-8")
    matches = list(re.finditer(r"^##\s+(.+?)\s*$", text, flags=re.M))
    sections = []
    for i, match in enumerate(matches):
        title = match.group(1).strip()
        start = match.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        bullets = []
        for line in text[start:end].splitlines():
            stripped = line.strip()
            if stripped.startswith("- "):
                bullets.append(stripped[2:])
            elif stripped and bullets and line[:1].isspace():
                # Hard-wrapped continuation of the preceding bullet.
                bullets[-1] = f"{bullets[-1]} {stripped}"
        if bullets:
            sections.append({"date": title, "items": bullets})
    return sections


THINKING_ENTRY_RE = re.compile(r"^- (\d{4}-\d{2}-\d{2}): (.+)$", re.M)


def parse_thinking_log() -> list[dict]:
    try:
        text = THINKING_LOG.read_text(encoding="utf-8")
    except OSError:
        return []
    return [
        {"date": match.group(1), "item": match.group(2).strip()}
        for match in THINKING_ENTRY_RE.finditer(text)
        if match.group(2).strip()
    ]


def changelog_date(sections: list[dict]) -> str | None:
    """Use the first dated entry, preserving the complete titles for display."""
    for section in sections:
        match = re.match(
            r"^(?:\[[0-9][^\]]*\]\s+[-–—]\s+)?(\d{4}-\d{2}-\d{2})(?=\s|$)",
            section["date"],
        )
        if match:
            try:
                return date.fromisoformat(match[1]).isoformat()
            except ValueError:
                continue
    return None


def json_ld(sections: list[dict]) -> str:
    data = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "@id": "https://danielarifriedman.com/updates.html#webpage",
        "url": "https://danielarifriedman.com/updates.html",
        "name": "Updates — Daniel Ari Friedman",
        "description": "On-my-mind thinking updates and human-readable changelog for the docxology public research and software index.",
        "isPartOf": {"@id": "https://danielarifriedman.com/#website"},
        "about": {"@id": "https://danielarifriedman.com/#person"},
        "mainEntity": {
            "@type": "ItemList",
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": idx + 1,
                    "name": section["date"],
                    "description": plain_md(" ".join(section["items"]))[:500],
                }
                for idx, section in enumerate(sections)
            ],
        },
    }
    if modified := changelog_date(sections):
        data["dateModified"] = modified
    return json.dumps(data, indent=4, ensure_ascii=False)


def render() -> str:
    footer_stamp = footer_build_stamp_html()
    sections = parse_changelog()
    thinking = parse_thinking_log()
    mind_band = ""
    if thinking:
        cards = "\n".join(
            f"""                <article class="update-card">
                    <h2>{h(entry["date"])}</h2>
                    <ul><li>{inline_md(entry["item"])}</li></ul>
                </article>"""
            for entry in thinking
        )
        mind_band = (
            '<section class="section" aria-labelledby="on-my-mind-heading">'
            '<h2 class="section-title" id="on-my-mind-heading">On my mind</h2>'
            '<div class="updates-list">\n' + cards + "\n    </div></section>\n    "
        )
    body = "\n".join(
        f"""            <article class="update-card">
                <h2>{h(section["date"])}</h2>
                <ul>{"".join(f"<li>{inline_md(item)}</li>" for item in section["items"])}</ul>
            </article>"""
        for section in sections
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Updates — Daniel Ari Friedman</title>
    <meta name="description" content="On-my-mind thinking updates alongside human-readable updates for the docxology public research, software, citation, evidence, and discovery index.">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="https://danielarifriedman.com/updates.html">
    <link rel="icon" type="image/x-icon" href="/favicon.ico">
    <link rel="manifest" href="/manifest.json">
    <link rel="alternate" type="application/rss+xml" href="/feed.xml" title="Daniel Ari Friedman updates">
    <link rel="search" type="application/opensearchdescription+xml" href="/opensearch.xml" title="Daniel Ari Friedman">
    <link rel="alternate" type="text/markdown" href="/CHANGELOG.md" title="Changelog source">
    {HEAD_EXTRAS}
    <meta property="og:type" content="website">
    <meta property="og:title" content="Updates — Daniel Ari Friedman">
    <meta property="og:description" content="Recent thinking and recent changes to the public research and software index.">
    <meta property="og:url" content="https://danielarifriedman.com/updates.html">
    <meta property="og:image" content="https://danielarifriedman.com/og-discovery.jpg">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:image:alt" content="Updates — Daniel Ari Friedman">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="Updates — Daniel Ari Friedman">
    <meta name="twitter:description" content="Recent thinking and recent changes to the public research and software index.">
    <meta name="twitter:image" content="https://danielarifriedman.com/og-discovery.jpg">
    <meta name="twitter:image:alt" content="Updates — Daniel Ari Friedman">
    <link rel="stylesheet" href="style.css?v=site-20261103a">
    <style>.updates-list{{display:grid;grid-template-columns:minmax(0,1fr);gap:1rem;max-width:920px;margin:0 auto}}.update-card{{background:var(--bg-card);border:1px solid var(--border);border-radius:8px;padding:1.15rem;overflow-wrap:anywhere}}.update-card h2{{font-size:1.1rem;color:var(--gold);margin-bottom:.7rem}}.update-card li{{margin:.45rem 0;color:var(--text-secondary);line-height:1.65}}.update-card code{{font-size:.86em;color:var(--silver-bright);background:rgba(255,255,255,.05);border:1px solid var(--border);border-radius:4px;padding:.05rem .24rem;overflow-wrap:anywhere}}</style>
    <script type="application/ld+json">
{json_ld(sections)}
    </script>
{_head_extra()}</head>
<body>
    <a href="#main" class="skip-link">Skip to main content</a>
    <nav role="navigation" aria-label="Main navigation">
        <a href="./" class="nav-logo">Daniel Ari Friedman</a>
        <button class="menu-btn" aria-label="Toggle menu" aria-expanded="false">☰</button>
        <div class="nav-links"><a href="publications.html">Publications</a><a href="works/">Works</a><a href="search.html">Search</a><a href="discovery.html">Discovery</a><a href="updates.html" class="active">Updates</a><a href="data/agent-index.json">Agent Map</a>
        </div>
    </nav>
{render_breadcrumb(_BREADCRUMB)}
    <header class="page-hero"><h1>Updates</h1><p class="sub">Recent changes to the public research, software, citation, evidence, and discovery index.</p></header>
    <main id="main" class="main">{mind_band}<section class="section"><div class="updates-list">
{body}
    </div></section></main>
    <footer role="contentinfo"><div class="footer-rule" aria-hidden="true"></div><p>Daniel Ari Friedman, PhD · <a href="CHANGELOG.md">CHANGELOG.md</a> · <a href="feed.xml">RSS feed</a></p>{footer_stamp}</footer>
{INTERACTIVE_SCRIPTS}
{MENU_ESC_SCRIPT}</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="Fail if updates.html is stale"
    )
    args = parser.parse_args()
    content = render()
    rendered_outputs = {OUT: content}
    if args.check:
        if stale_output_paths(rendered_outputs, repo_root=REPO_ROOT):
            raise SystemExit("Stale updates.html")
    else:
        write_output_texts(rendered_outputs, repo_root=REPO_ROOT)
    print(("checked" if args.check else "wrote") + " updates.html")


if __name__ == "__main__":
    main()
