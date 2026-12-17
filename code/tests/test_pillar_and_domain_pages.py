"""Tests for high-authority pillar pages and domain page builders."""

from __future__ import annotations

import subprocess
import sys
from dataclasses import replace
from pathlib import Path

# docxology_tools owns the canonical bootstrap; this locate makes the package importable.
_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))

REPO_ROOT = Path(__file__).resolve().parents[2]
ORCHESTRATORS = REPO_ROOT / "code" / "orchestrators"

import docxology_tools  # noqa: E402,F401
import build_domain_pages  # noqa: E402
import generate_pillar_pages  # noqa: E402
from docxology_tools.generated_outputs import stale_output_paths, write_output_texts  # noqa: E402

PILLAR_FILES = [
    "cognitive-security.html",
    "computational-entomology.html",
    "insect-cognition.html",
    "active-inference.html",
    "neurosymbolic-ai.html",
    "questions.html",
]

DOMAIN_FILES = [
    "domain-active-inference.html",
    "domain-aii-ecosystem.html",
    "domain-art-synergetics.html",
    "domain-biomedicine.html",
    "domain-cognitive-security.html",
    "domain-computational.html",
    "domain-entomology.html",
    "domain-presentations-media.html",
    "synergetics.html",
]


def test_generate_pillar_pages_check_runs_cleanly():
    res = subprocess.run(
        [sys.executable, str(ORCHESTRATORS / "generate_pillar_pages.py"), "--check"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    assert "checked 6 shared-rendered pillar pages" in res.stdout
    for name in PILLAR_FILES:
        path = REPO_ROOT / name
        assert path.is_file(), f"Expected pillar page {name} to exist"
        content = path.read_text(encoding="utf-8")
        assert "<!DOCTYPE html>" in content
        assert "schema.org" in content
        assert "FAQPage" in content
        assert "BreadcrumbList" in content


def test_pillar_check_detects_stale_output_without_writing(tmp_path):
    outputs = generate_pillar_pages.render_outputs(output_root=tmp_path)
    write_output_texts(outputs, repo_root=tmp_path)
    assert stale_output_paths(outputs, repo_root=tmp_path) == ()
    stale = next(iter(outputs))
    stale.write_text("stale", encoding="utf-8")
    assert stale_output_paths(outputs, repo_root=tmp_path) == (stale,)


def test_build_domain_pages_check_runs_cleanly_without_rewriting_the_repository():
    res = subprocess.run(
        [sys.executable, str(ORCHESTRATORS / "build_domain_pages.py"), "--check"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    assert "checked 11 domain pages" in res.stdout
    for name in DOMAIN_FILES:
        path = REPO_ROOT / name
        assert path.is_file(), f"Expected domain page {name} to exist"
        content = path.read_text(encoding="utf-8")
        assert "<!DOCTYPE html>" in content
        assert "BreadcrumbList" in content


def test_domain_pages_and_markdown_follow_the_same_curated_order():
    works = build_domain_pages.load_json("data/works.json")["works"]
    outputs = build_domain_pages.render_outputs()
    markdown = outputs[REPO_ROOT / "pages" / "DOMAINS.md"]
    for config in build_domain_pages.DOMAINS:
        domain_works = [work for work in works if work["domain"] in config.domains]
        selected = build_domain_pages.select_featured_works(config, domain_works)
        assert tuple(work["num"] for work in selected) == config.featured_work_numbers
        html = outputs[REPO_ROOT / f"domain-{config.slug}.html"]
        html_section = html.split("<h2>Selected Works</h2>", 1)[1].split("</section>", 1)[0]
        html_positions = [html_section.index(f'works/{work["citation_key"]}.html') for work in selected]
        assert html_positions == sorted(html_positions)
        md_section = markdown.split(f"## {config.emoji} [{config.title}]", 1)[1]
        md_section = md_section.split("**Selected works**", 1)[1].split("**Selected repositories**", 1)[0]
        md_positions = [
            md_section.index(f"- {work['year']} — [{work['title']}]({work['url']})")
            for work in selected[:6]
        ]
        assert md_positions == sorted(md_positions)


def test_art_blake_and_synergetics_have_distinct_topic_routes():
    outputs = build_domain_pages.render_outputs()
    domain_index = outputs[REPO_ROOT / "domains.html"]
    combined = outputs[REPO_ROOT / "domain-art-synergetics.html"]
    markdown = outputs[REPO_ROOT / "pages" / "DOMAINS.md"]
    topics = [
        ("Art", "art.html"),
        ("William Blake", "blake-pathway.html"),
        ("Synergetics", "synergetics.html"),
    ]
    for label, path in topics:
        card_link = f'<h2><a href="{path}">{label}</a></h2>'
        assert card_link in domain_index
        assert card_link in combined
        assert f"[{label}](https://danielarifriedman.com/{path})" in markdown
    assert 'href="domain-art-synergetics.html"' in domain_index

    synergetics = outputs[REPO_ROOT / "synergetics.html"]
    assert '<link rel="canonical" href="https://danielarifriedman.com/synergetics.html">' in synergetics
    assert '<h1>Synergetics</h1>' in synergetics
    assert 'href="works/Friedman2025QuadMathAnalyticalReview4D018.html"' in synergetics
    assert 'href="works/Friedman2026FourfoldVisionWilliamBlake196.html"' in synergetics
    assert 'href="software/docxology--quadmath.html"' in synergetics
    assert 'href="software/docxology--cascadian_synergetics.html"' in synergetics
    assert 'href="blake-pathway.html"' in synergetics
    assert "Friedman2024WritingCurioCardsNFT044.html" not in synergetics


def test_domain_recent_work_links_are_canonical_and_follow_catalog_addition_order():
    config = replace(build_domain_pages.DOMAINS[0], featured_work_numbers=(8,))
    domain = config.domains[0]
    works = [
        {
            "num": number,
            "citation_key": f"Work{number}",
            "domain": domain,
            "title": f"Work {number}",
            "year": 2020 if number == 7 else 2026,
            "venue": "Example",
            "type": "Paper",
            "url": f"https://example.org/{number}",
        }
        for number in (2, 7, 1, 6, 4, 5, 8, 3)
    ]
    works.append({**works[0], "num": 9, "domain": "Other", "citation_key": "Work9"})

    page = build_domain_pages.render_domain_page(config, works, [])
    section = page.split('id="recent-works"', 1)[1].split("</section>", 1)[0]
    positions = [
        section.index(f'href="works/Work{number}.html"') for number in (7, 6, 5, 4, 3)
    ]
    assert positions == sorted(positions)
    assert section.count('href="works/') == 5


def test_domain_software_links_catalog_card_companion_work_and_exact_release():
    config = replace(
        build_domain_pages.DOMAINS[0], featured_work_numbers=(1,), repo_names=("Sample",)
    )
    work = {
        "num": 1,
        "citation_key": "CompanionWork",
        "domain": config.domains[0],
        "title": "Companion work",
        "year": 2026,
        "venue": "Example",
        "type": "Paper",
        "url": "https://example.org/work",
        "docs_path": "papers/sample/",
    }
    repo = {
        "name": "Sample",
        "owner": "Example",
        "url": "https://github.com/Example/Sample",
        "description": "Companion software.",
        "language": "Python",
        "stars": 0,
        "paper_path": "papers/sample",
        "release_tag": "v1.2.3",
        "release_url": "https://github.com/Example/Sample/releases/tag/v1.2.3",
    }

    page = build_domain_pages.render_domain_page(config, [work], [repo])
    section = page.split("<h2>Related Software</h2>", 1)[1].split("</section>", 1)[0]
    assert '<a href="software.html#repo-example--sample">Sample</a>' in section
    assert '<a href="works/CompanionWork.html">Companion Paper</a>' in section
    assert f'<a href="{repo["release_url"]}">Release v1.2.3</a>' in section


# Hardcoded repository links that the inventory does not list but that the
# link report resolved with HTTP 200. Add an entry only after a live check.
_REVIEWED_UNINVENTORIED_REPO_LINKS = frozenset(
    {
        "ActiveInferenceInstitute/ActiveInferAnts",
        "ActiveInferenceInstitute/fep_lean",
    }
)


def test_domain_builder_repo_links_resolve_to_inventory_or_reviewed_allowlist():
    import json
    import re

    inventory = json.loads(
        (REPO_ROOT / "data" / "github-repositories.json").read_text(encoding="utf-8")
    )
    known = {repo["full_name"] for repo in inventory["repositories"]}
    source = (ORCHESTRATORS / "build_domain_pages.py").read_text(encoding="utf-8")
    links = set(
        re.findall(
            r"https://github\.com/((?:docxology|ActiveInferenceInstitute)/[A-Za-z0-9_.-]+)",
            source,
        )
    )
    assert links, "expected hardcoded repository links in build_domain_pages.py"
    unknown = sorted(
        link
        for link in links
        if link not in known and link not in _REVIEWED_UNINVENTORIED_REPO_LINKS
    )
    assert not unknown, f"hardcoded repo links absent from inventory and allowlist: {unknown}"
