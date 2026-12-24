"""Tests for SEO invariant enforcement."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

# docxology_tools owns the canonical bootstrap; this locate makes the package importable.
_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))

REPO_ROOT = Path(__file__).resolve().parents[2]

from docxology_tools import seo_invariants  # noqa: E402
from docxology_tools.seo_invariants import (  # noqa: E402
    REDIRECT_STUBS,
    check_paper_pages,
    check_sitemap_policy,
    check_social_meta,
    check_work_descriptions,
    check_public_html_security,
    collect_seo_errors,
)
from build_sitemap import sitemap_locs  # noqa: E402
from docxology_tools.site_nav import CSP_META_TAG, META_INVALID_CSP_DIRECTIVES  # noqa: E402


def test_collect_seo_errors_empty_on_repo():
    assert collect_seo_errors(REPO_ROOT) == []


def test_paper_pages_no_json_ld():
    errors = check_paper_pages(REPO_ROOT)
    assert not any("JSON-LD" in err for err in errors)


def test_sitemap_matches_policy():
    assert check_sitemap_policy(REPO_ROOT) == []


def test_redirect_stub_list_covers_known_stubs():
    rels = {stub.path for stub in REDIRECT_STUBS}
    assert "about.html" in rels
    assert "nft.html" in rels


def test_indexable_pages_have_twitter_and_og_alt():
    assert check_social_meta(REPO_ROOT) == []


def test_work_descriptions_not_truncated_midword():
    assert check_work_descriptions(REPO_ROOT) == []


def test_public_html_security_metadata():
    assert check_public_html_security(REPO_ROOT) == []


def test_public_html_security_ignores_local_dependency_html(tmp_path):
    """The same scope used by the SEO writer is used by the read-only gate."""
    (tmp_path / "index.html").write_text(
        '<meta http-equiv="Content-Security-Policy" content="frame-src https://www.youtube-nocookie.com">'
        '<meta name="referrer" content="strict-origin-when-cross-origin">',
        encoding="utf-8",
    )
    dependency_page = tmp_path / ".venv" / "lib" / "package" / "dashboard.html"
    dependency_page.parent.mkdir(parents=True)
    dependency_page.write_text("<html><head></head></html>", encoding="utf-8")

    assert check_public_html_security(tmp_path) == []


def test_meta_csp_carries_no_header_only_directives():
    """A <meta> CSP must not declare directives the spec makes it ignore.

    `frame-ancestors`, `report-uri` and `sandbox` only take effect in an HTTP
    response header. Shipped in a meta policy they protect nothing and make
    Chromium log a console error on every page, which is what previously forced
    browser_qa.py to filter console errors.
    """
    for directive in META_INVALID_CSP_DIRECTIVES:
        assert directive not in CSP_META_TAG


def test_no_tracked_html_ships_a_header_only_csp_directive():
    """Every tracked page, not just the ones deploy_seo_security.py rewrites.

    docs/design/components/*.html are hand-authored and outside that script's
    scope, yet they are published in the Pages artifact — they kept the ignored
    directive for months after the generated pages would have dropped it.
    """
    tracked = subprocess.run(
        ["git", "ls-files", "*.html"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.split()
    offenders = []
    for relative in tracked:
        path = REPO_ROOT / relative
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for policy in re.findall(
            r'http-equiv="Content-Security-Policy"\s+content="([^"]*)"', text
        ):
            for directive in META_INVALID_CSP_DIRECTIVES:
                if directive in policy:
                    offenders.append(f"{relative}: {directive}")
    assert offenders == []


# --- Negative-fixture coverage ------------------------------------------------
# These construct violated fixtures in tmp_path to prove each detector actually
# flags a problem, rather than only asserting the already-clean repo returns [].
# A detector that regressed to vacuously returning [] must fail these.


def test_social_meta_flaggs_missing_twitter_card(tmp_path):
    (tmp_path / "index.html").write_text(
        '<html><head><meta property="og:image" content="x"></head></html>',
        encoding="utf-8",
    )
    errors = check_social_meta(tmp_path)
    assert any("twitter:card" in e for e in errors)


def test_work_descriptions_flag_gt160_chars(tmp_path):
    (tmp_path / "works").mkdir()
    (tmp_path / "works" / "a.html").write_text(
        '<head><meta name="description" content="' + "x" * 200 + '"></head>',
        encoding="utf-8",
    )
    errors = check_work_descriptions(tmp_path)
    assert errors and ">160" in errors[0]


def test_sitemap_policy_flags_papers_url(tmp_path):
    locs = sitemap_locs()
    xml = (
        "<urlset>"
        + "".join(f"<loc>{loc}</loc>" for loc in locs)
        + "<loc>https://danielarifriedman.com/papers/2026_X/</loc>"
        + "</urlset>"
    )
    (tmp_path / "sitemap.xml").write_text(xml, encoding="utf-8")
    errors = check_sitemap_policy(tmp_path)
    assert any("/papers/" in e for e in errors)


def test_paper_pages_flags_json_ld(tmp_path):
    (tmp_path / "data").mkdir()
    (tmp_path / "data" / "works.json").write_text(
        json.dumps(
            {
                "works": [
                    {"docs_path": "papers/2026_X", "citation_key": "Friedman2026X001"}
                ]
            }
        ),
        encoding="utf-8",
    )
    (tmp_path / "papers" / "2026_X").mkdir(parents=True)
    (tmp_path / "papers" / "2026_X" / "index.html").write_text(
        "<html><head>"
        '<meta name="robots" content="noindex, follow">'
        '<link rel="canonical" href="https://danielarifriedman.com/works/Friedman2026X001.html">'
        '<script type="application/ld+json">{}</script>'
        "</head></html>",
        encoding="utf-8",
    )
    errors = check_paper_pages(tmp_path)
    assert any("JSON-LD" in e for e in errors)


def test_paper_pages_require_noindex_follow(tmp_path):
    (tmp_path / "data").mkdir()
    (tmp_path / "data" / "works.json").write_text(
        json.dumps(
            {
                "works": [
                    {"docs_path": "papers/2026_X", "citation_key": "Friedman2026X001"}
                ]
            }
        ),
        encoding="utf-8",
    )
    page = tmp_path / "papers" / "2026_X" / "index.html"
    page.parent.mkdir(parents=True)
    page.write_text(
        '<html><head><link rel="canonical" href="https://danielarifriedman.com/works/Friedman2026X001.html"></head></html>',
        encoding="utf-8",
    )

    assert any(
        "expected robots noindex, follow" in error
        for error in check_paper_pages(tmp_path)
    )


def test_page_cache_serves_repeat_reads_but_not_a_rewritten_file(tmp_path):
    """The cache is keyed by file revision, never by path alone."""
    page = tmp_path / "page.html"
    page.write_text("first", encoding="utf-8")
    seo_invariants.clear_page_cache()
    assert seo_invariants._read(page) == "first"
    assert seo_invariants._read(page) == "first"

    # A rewrite in place must be observed, not served from the cache.
    page.write_text("second body", encoding="utf-8")
    assert seo_invariants._read(page) == "second body"

    # So must an atomic replace, which swaps in a different inode.
    replacement = tmp_path / "page.html.new"
    replacement.write_text("third body!", encoding="utf-8")
    replacement.replace(page)
    assert seo_invariants._read(page) == "third body!"


def test_seo_metadata_reads_real_head_independent_of_attribute_format():
    page = """<html><head>
      <!-- <link rel="canonical" href="https://wrong.example/"> -->
      <template><meta name="robots" content="noindex"></template>
      <LINK HREF='https://danielarifriedman.com/?a=1&amp;b=2' REL='canonical'>
      <META CONTENT='index, follow' NAME='ROBOTS'>
      <meta content='Methods &amp; Evidence' name='description'>
      <meta content='Methods &amp; Evidence' property='og:title'>
      </head><body><meta name="robots" content="noindex">
      <link rel="canonical" href="https://wrong.example/"></body></html>"""
    assert seo_invariants._canonical(page) == "https://danielarifriedman.com/?a=1&b=2"
    assert seo_invariants._meta_robots(page) == "index, follow"
    assert seo_invariants._meta_description(page) == "Methods & Evidence"
    assert seo_invariants._property_meta(page, "og:title") == "Methods & Evidence"


def test_seo_metadata_rejects_duplicate_elements_and_ignores_inert_spoofs():
    assert (
        seo_invariants._canonical("""<head>
      <link rel="canonical" href="https://danielarifriedman.com/">
      <link rel="canonical" href="https://other.example/">
      </head>""")
        is None
    )
    assert (
        seo_invariants._meta_robots("""<head>
      <meta name="robots" content="index, follow">
      <meta name="robots" content="noindex">
      </head>""")
        is None
    )
    assert (
        seo_invariants._canonical("""<head>
      <script>const example = '<link rel="canonical" href="https://fake.example/">';</script>
      </head><body><head><link rel="canonical" href="https://fake.example/"></head>""")
        is None
    )
    assert (
        seo_invariants._meta_description("""<head><meta name="description"
      content="first" content="second"></head>""")
        == "first"
    )


def test_description_entities_are_decoded_exactly_once(tmp_path):
    works = tmp_path / "works"
    works.mkdir()
    # A visible literal entity is five characters; decoding twice hides a
    # description which actually exceeds the rendered-character limit.
    (works / "Example.html").write_text(
        '<head><meta name="description" content="' + "x" * 156 + '&amp;amp;"></head>'
    )
    assert check_work_descriptions(tmp_path)


def test_canonical_gate_covers_all_public_families_and_ignores_dependency_html(
    tmp_path,
):
    video = tmp_path / "videos/one.html"
    video.parent.mkdir()
    video.write_text("""<head>
      <link rel="canonical" href="https://danielarifriedman.com/videos/one.html">
      <link rel="canonical" href="https://danielarifriedman.com/videos/two.html">
      </head>""")
    dependency = tmp_path / ".venv/diagnostic.html"
    dependency.parent.mkdir()
    dependency.write_text("<html>not a public page</html>")
    assert seo_invariants.check_head_canonicals(tmp_path) == [
        "videos/one.html: expected exactly one nonempty head canonical"
    ]
    video.write_text("""<head><link rel="canonical" href="https://www.danielarifriedman.com/videos/one.html?q=1">
      <meta name="robots" content="index"><meta name="robots" content="noindex"></head>""")
    errors = seo_invariants.check_head_canonicals(tmp_path)
    assert (
        len(errors) == 2
        and "apex HTTPS" in errors[0]
        and "duplicate head robots" in errors[1]
    )


def test_one_seo_pass_reads_each_page_once_across_the_eight_checks(monkeypatch):
    """Eight checks over overlapping page sets must not re-decode the site.

    ``check_canonical_integrity`` alone walked every HTML file twice, and works
    pages were read by four separate checks; the shared page cache collapses
    that into one read per file per pass.
    """
    reads: list[str] = []
    real_read_text = Path.read_text

    def counting_read_text(self, *args, **kwargs):
        text = real_read_text(self, *args, **kwargs)
        reads.append(str(self))
        return text

    monkeypatch.setattr(Path, "read_text", counting_read_text)
    seo_invariants.clear_page_cache()
    assert collect_seo_errors(REPO_ROOT) == []
    assert reads, "the SEO pass must actually read the site"
    assert len(reads) == len(set(reads)), (
        "a page was decoded more than once in a single SEO pass: "
        + ", ".join(sorted({p for p in reads if reads.count(p) > 1})[:5])
    )


def test_unverified_citation_fields_are_rejected(tmp_path):
    from docxology_tools.seo_invariants import check_work_citations

    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    (tmp_path / "data").mkdir()
    (tmp_path / "works").mkdir()
    key = "Friedman2021Disinforge157"
    work = {"citation_key": key, "title": "Disinforge", "year": 2021}
    (tmp_path / "data/works.json").write_text(json.dumps({"works": [work]}))
    page = tmp_path / f"works/{key}.html"
    page.write_text("<head><title>Disinforge</title></head>")
    assert check_work_citations(tmp_path) == []
    page.write_text('<head><meta name="citation_title" content="Disinforge"></head>')
    assert any("citation_title differs" in error for error in check_work_citations(tmp_path))


def test_work_citation_identity_rejects_collapsed_doi_missing_author_and_wrong_pdf(
    tmp_path,
):
    from docxology_tools.seo_invariants import check_work_citations

    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    (tmp_path / "data").mkdir()
    (tmp_path / "works").mkdir()
    folder = tmp_path / "papers/2026_Example"
    folder.mkdir(parents=True)
    (folder / "primary.pdf").write_bytes(b"%PDF-primary")
    (folder / "other.pdf").write_bytes(b"%PDF-other")
    (folder / "metadata.json").write_text(json.dumps({"primary_pdf": "primary.pdf"}))
    work = {
        "citation_key": "Example",
        "title": "Methods & Evidence",
        "year": 2026,
        "doi": "10.5281/zenodo.12345",
        "authors": ["First, Alice", "Second, Bob"],
        "docs_path": "papers/2026_Example/",
    }
    (tmp_path / "data/works.json").write_text(json.dumps({"works": [work]}))
    page = tmp_path / "works/Example.html"
    correct = """<html><head><meta name="citation_title" content="Methods &amp; Evidence">
    <meta name="citation_author" content="Alice First">
    <meta name="citation_author" content="Bob Second">
    <meta name="citation_publication_date" content="2026">
    <meta name="citation_doi" content="10.5281/zenodo.12345">
    <meta name="citation_pdf_url" content="https://danielarifriedman.com/papers/2026_Example/primary.pdf"></head><body></body></html>"""
    page.write_text(correct)
    assert check_work_citations(tmp_path) == []
    page.write_text(correct.replace("10.5281/zenodo.12345", "10.5281/zenodo.99999"))
    assert any("citation_doi" in e for e in check_work_citations(tmp_path))
    page.write_text(
        correct.replace('<meta name="citation_author" content="Bob Second">', "")
    )
    assert any("citation_author" in e for e in check_work_citations(tmp_path))
    page.write_text(correct.replace("/primary.pdf", "/other.pdf"))
    assert any("citation_pdf_url" in e for e in check_work_citations(tmp_path))
    page.write_text(
        correct.replace(
            '<meta name="citation_author" content="Bob Second">',
            '<!-- <meta name="citation_author" content="Bob Second"> -->',
        )
    )
    assert any("citation_author" in e for e in check_work_citations(tmp_path))
    page.write_text(
        correct.replace(
            "</head>", '</head><meta name="citation_author" content="Fake Author">'
        )
    )
    assert (
        check_work_citations(tmp_path) == []
    )  # Body metadata cannot change head identity.
    page.write_text(correct)
    (folder / "primary.pdf").unlink()
    import pytest

    with pytest.raises(ValueError, match="Unavailable primary_pdf"):
        check_work_citations(tmp_path)


def test_work_citation_identity_accepts_authorless_verified_doi_and_pdf(tmp_path):
    from docxology_tools.seo_invariants import check_work_citations

    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    (tmp_path / "data").mkdir()
    (tmp_path / "works").mkdir()
    folder = tmp_path / "papers/2026_Example"
    folder.mkdir(parents=True)
    (folder / "primary.pdf").write_bytes(b"%PDF-primary")
    (folder / "metadata.json").write_text(json.dumps({"primary_pdf": "primary.pdf"}))
    work = {
        "citation_key": "Example",
        "title": "Methods & Evidence",
        "type": "Paper",
        "year": 2026,
        "doi": "10.5281/zenodo.12345",
        "authors": [],
        "docs_path": "papers/2026_Example/",
    }
    (tmp_path / "data/works.json").write_text(json.dumps({"works": [work]}))
    page = tmp_path / "works/Example.html"
    page.write_text(
        """<html><head><meta name="citation_title" content="Methods &amp; Evidence">
    <meta name="citation_publication_date" content="2026">
    <meta name="citation_doi" content="10.5281/zenodo.12345">
    <meta name="citation_pdf_url" content="https://danielarifriedman.com/papers/2026_Example/primary.pdf"></head><body></body></html>"""
    )
    assert check_work_citations(tmp_path) == []
    page.write_text(
        page.read_text().replace(
            '<meta name="citation_doi" content="10.5281/zenodo.12345">', ""
        )
    )
    assert any("citation_doi" in error for error in check_work_citations(tmp_path))


def _crawl_site(tmp_path, pages: dict[str, str]):
    for rel, body in pages.items():
        path = tmp_path / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, encoding="utf-8")
    return tmp_path


def test_crawl_hygiene_requires_nofollow_on_internal_query_links(tmp_path):
    from docxology_tools.seo_invariants import check_crawl_hygiene

    root = _crawl_site(
        tmp_path,
        {
            "works/a.html": '<a href="../collections.html?add=a">Add</a>'
            '<a href="../research-map.html?node=w" rel="nofollow">Map</a>'
            '<a href="https://example.org/?q=x">External</a>',
            "videos/v.html": '<a href="../search.html?q=x" rel="external nofollow">S</a>',
        },
    )
    errors = check_crawl_hygiene(root)
    assert len(errors) == 1
    assert "works/a.html" in errors[0] and "collections.html?add=a" in errors[0]


def test_crawl_hygiene_rejects_index_html_homepage_links(tmp_path):
    from docxology_tools.seo_invariants import check_crawl_hygiene

    root = _crawl_site(
        tmp_path,
        {
            "about.html": '<a href="index.html#about">About</a><a href="./">Home</a>',
            "works/b.html": '<a href="../index.html">Home</a><a href="index.html">Works index</a>'
            '<a href="../">Home</a>',
            "works/index.html": '<a href="/index.html">Home</a>',
        },
    )
    errors = sorted(check_crawl_hygiene(root))
    assert len(errors) == 3
    assert any(e.startswith("about.html") for e in errors)
    assert any(e.startswith("works/b.html") and "../index.html" in e for e in errors)
    assert any(e.startswith("works/index.html") for e in errors)


def test_crawl_hygiene_requires_timezone_qualified_video_upload_dates(tmp_path):
    from docxology_tools.seo_invariants import check_crawl_hygiene

    root = _crawl_site(
        tmp_path,
        {
            "videos/ok.html": '{"uploadDate": "2026-10-06T00:00:00+00:00"}',
            "videos/bad.html": '{"uploadDate": "2026-10-06"}',
            "videos/index.html": '{"uploadDate": "2026-10-06"}',
        },
    )
    errors = check_crawl_hygiene(root)
    assert errors == [
        "videos/bad.html: uploadDate needs a time-zone-qualified datetime, got '2026-10-06'"
    ]


def test_repository_passes_crawl_hygiene():
    from docxology_tools.seo_invariants import check_crawl_hygiene

    assert check_crawl_hygiene(REPO_ROOT) == []


def test_meta_description_gate_rejects_missing_and_long_but_ignores_noindex(tmp_path):
    (tmp_path / "ok.html").write_text(
        '<head><meta name="description" content="Useful page summary"></head>',
        encoding="utf-8",
    )
    (tmp_path / "missing.html").write_text("<head><title>No summary</title></head>", encoding="utf-8")
    (tmp_path / "long.html").write_text(
        '<head><meta name="description" content="' + "x" * 161 + '"></head>',
        encoding="utf-8",
    )
    (tmp_path / "noindex.html").write_text(
        '<head><meta name="robots" content="noindex, follow">'
        '<meta name="description" content="' + "x" * 200 + '"></head>',
        encoding="utf-8",
    )

    errors = seo_invariants.check_meta_descriptions(tmp_path)

    assert any("missing.html: missing meta description" in error for error in errors)
    assert any("long.html: meta description 161 rendered chars (>160)" in error for error in errors)
    assert not any("ok.html" in error or "noindex.html" in error for error in errors)


def test_jsonld_syntax_gate_rejects_malformed_blocks_on_indexable_pages(tmp_path):
    (tmp_path / "good.html").write_text(
        '<head><script type="application/ld+json">{"@type": "WebPage"}</script></head>',
        encoding="utf-8",
    )
    (tmp_path / "bad.html").write_text(
        '<head><script type="application/ld+json">{"@type": </script></head>',
        encoding="utf-8",
    )

    errors = seo_invariants.check_jsonld_syntax(tmp_path)

    assert len(errors) == 1
    assert "bad.html: JSON-LD block 1 is invalid JSON" in errors[0]
