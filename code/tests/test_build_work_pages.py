from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

# docxology_tools owns the canonical bootstrap; this locate makes the package importable.
_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))


from docxology_tools.generated_outputs import UnsafeGeneratedOutputPathError  # noqa: E402
from docxology_tools.site_nav import (  # noqa: E402
    BREADCRUMB_CSS,
    breadcrumb_jsonld_script,
    domain_page_href,
    render_breadcrumb,
)
from build_domain_pages import DOMAINS  # noqa: E402
import build_work_pages as bwp  # noqa: E402


def _work(**overrides: object) -> dict:
    work = {
        "citation_key": "Friedman2026Example001",
        "year": 2026,
        "title": "Example Work",
        "venue": "Zenodo",
        "url": "https://doi.org/10.5281/zenodo.123456",
        "doi": "10.5281/zenodo.123456",
    }
    work.update(overrides)
    return work


def test_every_configured_domain_symbol_links_to_its_hub():
    for config in DOMAINS:
        for symbol in config.domains:
            for depth in (0, 1, 2):
                assert domain_page_href(symbol, depth=depth) == (
                    "../" * depth + f"domain-{config.slug}.html"
                )
    assert domain_page_href("unknown") == ""


def test_work_without_ranked_neighbors_still_links_to_its_hub():
    work = _work(domain="🔍", domain_name="Other", related=[])
    html = bwp.related_works_html(work)
    assert 'class="related-hub-link" href="../domain-cognitive-security.html"' in html
    assert "Cognitive Security" in html
    assert "related-list" not in html
    assert work["domain_name"] == "Other"
    assert bwp.related_works_html(_work(related=[])) == ""


def test_related_resources_html_renders_only_safe_public_links():
    resources = bwp.PaperResources(
        repo_root=Path.cwd(),
        metadata={
            "related_resources": [
                {
                    "type": "accepted_manuscript",
                    "label": "Accepted manuscript",
                    "url": "https://example.org/manuscript?download=1",
                },
                {
                    "type": "web",
                    "label": "Unsafe",
                    "url": "javascript:alert(1)",
                },
                {
                    "type": "web",
                    "label": "Credentials",
                    "url": "https://user:secret@example.org/source",
                },
                {
                    "type": "repository",
                    "label": "Repository",
                    "url": "https://github.com/example/repo",
                },
            ]
        },
    )

    html = bwp.related_resources_html(resources)

    assert "Accepted manuscript" in html
    assert "https://example.org/manuscript?download=1" in html
    assert "javascript:" not in html
    assert "user:secret" not in html
    assert "github.com/example/repo" not in html


def test_reviewed_leanpub_listing_adds_a_link_without_changing_citations():
    work = next(
        work for work in bwp.load_works()
        if work["citation_key"] == "Friedman2026WhiteLineTypedLedger202"
    )
    without_listing = {key: value for key, value in work.items() if key != "_leanpub_url"}
    url = "https://leanpub.com/white-line"
    assert f'href="{url}">View on Leanpub</a>' in bwp.render_work_page(work)
    assert url not in bwp.render_work_page(without_listing)
    assert bwp.page_head(work) == bwp.page_head(without_listing)
    assert bwp.citation_text(work) == bwp.citation_text(without_listing)


@pytest.fixture
def edition_registry(tmp_path):
    subprocess.run(
        ["git", "init", "--quiet", str(tmp_path)], check=True, stdin=subprocess.DEVNULL
    )
    path = tmp_path / "data" / "published-editions.json"
    path.parent.mkdir()
    return path


def _edition(**overrides):
    work = _work()
    return {
        "citation_key": work["citation_key"],
        "doi": work["doi"],
        "provider": "leanpub",
        "url": "https://leanpub.com/example-work",
        **overrides,
    }


@pytest.mark.parametrize(
    ("entries", "error"),
    [
        ([_edition(citation_key="UnknownWork")], "Unknown citation key"),
        ([_edition(doi="10.5281/zenodo.999")], "DOI mismatch"),
        ([_edition(provider="unreviewed")], "provider or URL"),
        ([_edition(url="http://leanpub.com/example-work")], "provider or URL"),
        ([_edition(url="https://leanpub.com@other.test/example-work")], "provider or URL"),
        ([_edition(url="https://leanpub.com/example-work?download=secret")], "provider or URL"),
        ([_edition(url="https://leanpub.com/store/example-work")], "provider or URL"),
        ([_edition(url="https://leanpub.com:443/example-work")], "provider or URL"),
        ([_edition(extra="unexpected")], "Invalid published edition association"),
        ([_edition(), _edition()], "Duplicate published edition association"),
        (
            [_edition(), _edition(url="https://leanpub.com/other-slug")],
            "Duplicate published edition association",
        ),
        (
            [_edition(), _edition(citation_key="OtherWork", doi="10.5281/zenodo.789")],
            "Duplicate published edition association",
        ),
    ],
)
def test_published_edition_registry_rejects_unbound_or_unsafe_links(
    edition_registry, entries, error
):
    edition_registry.write_text(
        json.dumps({"schema_version": 1, "editions": entries}), encoding="utf-8"
    )
    works = [_work(), _work(citation_key="OtherWork", doi="10.5281/zenodo.789")]
    with pytest.raises(ValueError, match=error):
        bwp.load_published_editions(edition_registry.parent.parent, works)


@pytest.mark.parametrize(
    "payload",
    [
        '{"schema_version":true,"editions":[]}',
        '{"schema_version":1,"editions":{}}',
        '{"schema_version":1,"editions":[],"editions":[]}',
    ],
)
def test_published_edition_registry_rejects_malformed_schema(edition_registry, payload):
    edition_registry.write_text(payload, encoding="utf-8")
    with pytest.raises(ValueError, match="published edition"):
        bwp.load_published_editions(edition_registry.parent.parent, [_work()])


def test_citation_text_includes_doi_and_full_url():
    citation = bwp.citation_text(_work())

    assert "DOI: 10.5281/zenodo.123456." in citation
    assert "URL: https://doi.org/10.5281/zenodo.123456." in citation


def test_citation_text_falls_back_to_work_page_url():
    citation = bwp.citation_text(_work(url="", doi=""))

    assert "DOI:" not in citation
    assert (
        "URL: https://danielarifriedman.com/works/Friedman2026Example001.html."
        in citation
    )


def test_citation_preserves_verified_author_order_and_collectives():
    names = ["Tickles, Dean", "Friedman, Daniel", "Research Collective"]
    work = _work(authors=names, type="Paper", domain_name="Entomology")
    citation = bwp.citation_text(work)
    assert citation.startswith(
        "Tickles, Dean; Friedman, Daniel; Research Collective. 2026."
    )
    schema = json.loads(bwp.json_ld(work))
    assert [entity["name"] for entity in schema["author"]] == [
        "Dean Tickles", "Daniel Ari Friedman", "Research Collective"
    ]
    assert "citation" not in schema


def test_citation_does_not_invent_an_author_when_none_are_recorded():
    work = _work(type="Paper", domain_name="Entomology")
    assert bwp.citation_text(work).startswith("2026. Example Work.")
    head = bwp.page_head(work)
    assert '<meta name="citation_title" content="Example Work">' in head
    assert '<meta name="citation_publication_date" content="2026">' in head
    assert '<meta name="citation_doi" content="10.5281/zenodo.123456">' in head
    assert '<meta name="citation_author"' not in head


def test_unsigned_science_item_uses_its_reviewed_issue_date():
    head = bwp.page_head(_work(
        doi="10.1126/science.aag1520", year=2016,
        title="Full speed ahead to the City on the Hill", type="Paper",
        domain_name="Ecology",
    ))
    assert '<meta name="citation_publication_date" content="2016/05/20">' in head
    assert '<meta name="citation_doi" content="10.1126/science.aag1520">' in head
    assert '<meta name="citation_author"' not in head


def test_authorless_work_keeps_its_verified_doi_and_selected_pdf(tmp_path):
    pdf = tmp_path / "papers/2026_Example/paper.pdf"
    pdf.parent.mkdir(parents=True)
    pdf.write_bytes(b"%PDF-1.7")
    work = _work(
        type="Paper",
        domain_name="Ecology",
        authors=[],
        _resources=bwp.PaperResources(
            repo_root=tmp_path, files=(pdf,), primary_pdf=pdf
        ),
    )
    head = bwp.page_head(work)
    assert '<meta name="citation_doi" content="10.5281/zenodo.123456">' in head
    assert (
        '<meta name="citation_pdf_url" content="https://danielarifriedman.com/papers/2026_Example/paper.pdf">'
        in head
    )
    assert '<meta name="citation_author"' not in head


def test_unverified_source_suppresses_doi_and_pdf_metadata(tmp_path):
    pdf = tmp_path / "papers/2026_Example/paper.pdf"
    pdf.parent.mkdir(parents=True)
    pdf.write_bytes(b"%PDF-1.7")
    work = _work(
        citation_key="Friedman2021Disinforge157",
        type="Paper",
        domain_name="Ecology",
        authors=[],
        _resources=bwp.PaperResources(
            repo_root=tmp_path, files=(pdf,), primary_pdf=pdf
        ),
    )
    head = bwp.page_head(work)
    assert '<meta name="citation_' not in head


def test_first_and_latest_dates_preserve_precision_and_the_selected_citation():
    work = _work(
        num=1,
        type="Paper",
        domain_name="Ecology",
        publication_date="2025-11",
        latest_update_date="2026-02-22",
        _catalog_software=[("Example", "repo-docxology--example")],
    )
    page = bwp.render_work_page(work)
    assert 'First published <time datetime="2025-11">2025-11</time>' in page
    assert 'Latest documented update <time datetime="2026-02-22">2026-02-22</time>' in page
    assert 'href="years/2025.html#work-Friedman2026Example001">2025 publication archive</a>' in page
    assert 'href="../software/docxology--example.html">Example software page</a>' in page
    assert '<meta name="citation_publication_date" content="2026">' in page
    schema = json.loads(bwp.json_ld(work))
    assert schema["datePublished"] == "2025-11"
    assert schema["dateModified"] == "2026-02-22"
    work["latest_update_date"] = None
    assert "dateModified" not in json.loads(bwp.json_ld(work))
    assert "Latest documented update" not in bwp.render_work_page(work)


@pytest.mark.parametrize("num", [157, 163, 164])
def test_work_with_unverified_source_keeps_catalog_title_without_citation_tags(num):
    work = next(work for work in bwp.load_works() if int(work["num"]) == num)
    rendered = bwp.render_work_page(work)
    assert work["title"] in rendered
    assert '<meta name="citation_' not in rendered


@pytest.mark.parametrize("num", [71, 79, 89])
def test_cogsec_books_keep_document_verified_editor_credits(num):
    work = next(work for work in bwp.load_works() if int(work["num"]) == num)
    assert work["contributor_role"] == "editor"
    rendered = bwp.render_work_page(work)
    assert rendered.count('<meta name="citation_editor"') == len(work["authors"])
    assert '<meta name="citation_author"' not in rendered


def test_work_page_ownership_requires_an_explicit_renderer_marker(tmp_path: Path):
    manual = tmp_path / "curated.html"
    manual.write_text(
        "<!DOCTYPE html>\n<html><body>Curated by hand</body></html>\n", encoding="utf-8"
    )
    owned = tmp_path / "generated.html"
    owned.write_text(
        bwp.mark_generated_page("<!DOCTYPE html>\n<html></html>\n"), encoding="utf-8"
    )

    assert not bwp.is_owned_generated_page(manual, repo_root=tmp_path)
    assert bwp.is_owned_generated_page(owned, repo_root=tmp_path)


def test_work_page_ownership_read_rejects_a_symlinked_page(tmp_path: Path):
    outside = tmp_path / "outside.html"
    outside.write_text("manual outside content\n", encoding="utf-8")
    target = tmp_path / "works" / "generated.html"
    target.parent.mkdir()
    target.symlink_to(outside)

    with pytest.raises(UnsafeGeneratedOutputPathError):
        bwp.is_owned_generated_page(target, repo_root=tmp_path)


def test_work_page_uses_shared_breadcrumb_css_markup_and_jsonld():
    work = bwp.load_works()[0]
    trail = bwp.breadcrumb_trail(work)
    rendered = bwp.render_work_page(work)

    assert trail == [
        ("Home", ""),
        ("Works", "works/"),
        (work["title"], f"works/{work['citation_key']}.html"),
    ]
    assert BREADCRUMB_CSS in rendered
    assert breadcrumb_jsonld_script(trail) in rendered
    assert render_breadcrumb(trail, depth=1) in rendered


def test_citation_dates_and_journal_fields_are_source_backed():
    from docxology_tools.citation_metadata import journal_fields, publication_date

    work = _work()
    meta = {
        "doi": work["doi"],
        "publication_date": "2026-10-12",
        "citation_metadata": {
            "doi": work["doi"],
            "resource_type": "journal-article",
            "publication_date": "2026-09-01",
            "journal_title": "Methods & Evidence",
            "volume": "12",
            "issue": "3",
            "pages": "45–52",
            "issn": "1234-5678",
        },
    }
    assert publication_date(work, meta) == "2026-09-01"
    assert journal_fields(work, meta) == {
        "journal_title": "Methods & Evidence",
        "volume": "12",
        "issue": "3",
        "issn": "1234-5678",
        "firstpage": "45",
        "lastpage": "52",
    }
    meta["citation_metadata"]["publication_date"] = "2025-09-01"
    assert publication_date(work, meta) == "2026"  # Keep the selected citation year.
    meta["citation_metadata"]["doi"] = "10.5281/zenodo.999999"
    assert journal_fields(work, meta) == {}
    assert publication_date(work, meta) == "2026-10-12"
    meta["doi"] = "10.5281/zenodo.999999"
    assert publication_date(work, meta) == "2026"


@pytest.mark.parametrize("value", ["2026-02-30", "2026-13-01", "2026-10", "", None])
def test_citation_date_does_not_invent_precision(value):
    from docxology_tools.citation_metadata import publication_date

    work = _work()
    assert (
        publication_date(work, {"doi": work["doi"], "publication_date": value})
        == "2026"
    )


def test_deposit_is_not_invented_as_journal():
    from docxology_tools.citation_metadata import journal_fields

    work = _work()
    assert (
        journal_fields(
            work,
            {
                "citation_metadata": {
                    "doi": work["doi"],
                    "resource_type": "posted-content",
                    "journal_title": "Zenodo",
                }
            },
        )
        == {}
    )


@pytest.mark.parametrize(
    "metadata",
    [
        {"citation_metadata": "invalid"},
        {"citation_metadata": None},
        {"citation_metadata": {"doi": 1}},
        {"doi": 1},
    ],
)
def test_invalid_citation_source_types_fail_explicitly(metadata):
    from docxology_tools.citation_metadata import publication_date

    with pytest.raises(ValueError, match="citation_metadata|citation DOI"):
        publication_date(_work(), metadata)


def test_journal_metadata_block_and_doi_types_fail_explicitly():
    from docxology_tools.citation_metadata import journal_fields

    for metadata in (
        {"citation_metadata": "invalid"},
        {"citation_metadata": {"doi": 1}},
    ):
        with pytest.raises(ValueError, match="citation_metadata|citation DOI"):
            journal_fields(_work(), metadata)


def test_redacted_repository_marker_never_becomes_a_platform_link():
    work = _work(publishing={
        "present_platforms": ["GitHub", "IPFS/Software-Heritage"],
        "identifiers": {"github": "[non-public repository]"},
    })
    assert bwp.platform_link("GitHub", work) == ""
    assert bwp.platform_link("IPFS/Software-Heritage", work) == ""
    assert bwp.present_platform_urls(work) == []
    assert "[non-public repository]" not in bwp.platform_availability_card(work)


def test_blake_pathway_works_link_back_to_the_pathway_hub(monkeypatch):
    monkeypatch.setattr(bwp, "_BLAKE_KEYS", frozenset({"Friedman2026Blake001"}))
    button = bwp.blake_pathway_button({"citation_key": "Friedman2026Blake001"})
    assert 'href="../blake-pathway.html"' in button
    assert bwp.blake_pathway_button({"citation_key": "Friedman2026Other002"}) == ""


def test_blake_pathway_keys_come_from_the_committed_index():
    keys = bwp.load_blake_pathway_keys()
    index = json.loads((bwp.REPO_ROOT / "data" / "blake-index.json").read_text())
    assert keys == {item["citation_key"] for item in index["works"]}


def test_video_series_work_page_includes_payload_overview_and_recent_sessions():
    works = bwp.load_works()
    series_work = next(
        work
        for work in works
        if work["citation_key"] == "Friedman2026ActiveInferenceJournal500002"
    )
    series_work["enrichment"] = bwp.enrichment_for(series_work)
    rendered = bwp.render_work_page(series_work)
    assert "Recent archived sessions" in rendered
    assert "Overview source:" in rendered
    assert "Cached YouTube channel index" in rendered
    assert "../videos.html" in rendered
    assert "766 archived video records" in rendered


def _social_cover() -> dict:
    return {
        "path": "assets/work-covers/Friedman2026Example001.webp",
        "width": 384,
        "height": 202,
        "bytes": 1,
        "sha256": "0" * 64,
        "og_path": "assets/work-og/Friedman2026Example001.jpg",
        "og_width": 1200,
        "og_height": 630,
        "og_bytes": 2,
        "og_sha256": "1" * 64,
        "source_kind": "PAPER FIGURE",
        "source_ref": "papers/2026_Example/images/page3_img1.png",
    }


def test_work_page_social_metadata_uses_the_1200x630_jpeg(monkeypatch):
    monkeypatch.setattr(bwp, "_cover_entry_for", lambda work: _social_cover())
    work = _work(num=1, type="Paper", domain_name="Computational", domain="💻")
    head = bwp.page_head(work)
    assert (
        '<meta property="og:image" content="https://danielarifriedman.com/assets/work-og/Friedman2026Example001.jpg">'
        in head
    )
    assert '<meta property="og:image:width" content="1200">' in head
    assert '<meta property="og:image:height" content="630">' in head
    assert (
        '<meta name="twitter:image" content="https://danielarifriedman.com/assets/work-og/Friedman2026Example001.jpg">'
        in head
    )
    assert "paper figure from the archived paper folder" in head
    assert "papers/2026_Example/images/page3_img1.png" in head
    assert "assets/work-covers/Friedman2026Example001.webp" not in head

    page = bwp.render_work_page(work)
    assert 'src="../assets/work-covers/Friedman2026Example001.webp"' in page
    assert 'src="../assets/work-og/Friedman2026Example001.jpg"' not in page
    assert 'alt="Visual cover card for Example Work — paper figure' in page
    schema = json.loads(bwp.json_ld(work))
    assert (
        schema["image"]
        == "https://danielarifriedman.com/assets/work-og/Friedman2026Example001.jpg"
    )


def test_works_index_thumbnails_use_provenance_alt_text(monkeypatch):
    monkeypatch.setattr(
        bwp,
        "load_work_covers_manifest",
        lambda root: {"Friedman2026Example001": _social_cover()},
    )
    work = _work(num=1, type="Paper", domain_name="Computational", domain="💻")
    index = bwp.render_index([work])
    assert (
        'alt="Visual cover card for Example Work — paper figure from the archived '
        'paper folder: papers/2026_Example/images/page3_img1.png"'
        in index
    )
    assert 'aria-hidden="true"' not in index


def test_legacy_cover_entry_falls_back_to_a_1200x630_jpeg(monkeypatch):
    legacy = {
        "path": "assets/work-covers/Friedman2026Example001.webp",
        "width": 384,
        "height": 202,
        "bytes": 1,
        "sha256": "0" * 64,
        "source_kind": "PAPER FIGURE",
        "source_ref": "",
    }
    monkeypatch.setattr(bwp, "_cover_entry_for", lambda work: legacy)
    url, width, height = bwp._cover_image_meta(_work())
    assert url == "https://danielarifriedman.com/og-publications.jpg"
    assert (width, height) == (1200, 630)


def test_json_ld_exposes_only_safe_related_resource_links(tmp_path):
    work = _work(
        type="Paper",
        domain_name="Active Inference",
        domain="🧠",
        _resources=bwp.PaperResources(
            repo_root=tmp_path,
            metadata={
                "related_resources": [
                    {
                        "type": "discussion",
                        "label": "alphaXiv AI Track discussion",
                        "url": "https://www.alphaxiv.org/abs/2612.example",
                    },
                    {"type": "web", "label": "Unsafe", "url": "javascript:alert(1)"},
                    {
                        "type": "web",
                        "label": "Credentials",
                        "url": "https://user:secret@example.org/source",
                    },
                    {
                        "type": "source",
                        "label": "Duplicate",
                        "url": "https://www.alphaxiv.org/abs/2612.example",
                    },
                ]
            },
        )
    )

    schema = json.loads(bwp.json_ld(work))

    assert schema["relatedLink"] == ["https://www.alphaxiv.org/abs/2612.example"]
