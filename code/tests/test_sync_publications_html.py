"""Tests for publications.html sync orchestrator."""

from __future__ import annotations

import html
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

# docxology_tools owns the canonical bootstrap; this locate makes the package importable.
_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))

REPO_ROOT = Path(__file__).resolve().parents[2]

from docxology_tools.generated_outputs import stale_output_paths, write_output_texts  # noqa: E402
from docxology_tools.site_nav import canonical_work_key  # noqa: E402
from docxology_tools.work_identifiers import key_for_num, load_registry  # noqa: E402
from export_bibliography import render_outputs as render_bibliography, row_to_work, source_paths  # noqa: E402
from sync_publications_html import (  # noqa: E402
    PUBLICATIONS_HTML,
    PUBLICATIONS_LD_JSON,
    PUBLICATIONS_TEMPLATE,
    RECENT_CATALOG_ROWS,
    build_collection_page,
    canonical_link_url,
    load_source_template,
    load_rows,
    render_outputs,
    render_outputs_from_template,
    work_schema_type,
    validate_rows,
)


def test_dry_run_cli():
    rows = load_rows()
    result = subprocess.run(
        [sys.executable, "code/orchestrators/sync_publications_html.py"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0
    assert f"OK dry-run: {len(rows)} rows" in result.stdout
    assert (
        f"publications-ld.json would have {len(rows)} mainEntity items" in result.stdout
    )


def test_check_cli_reports_exact_source_rendered_status_without_writing():
    before = {
        PUBLICATIONS_HTML: PUBLICATIONS_HTML.read_bytes(),
        PUBLICATIONS_LD_JSON: PUBLICATIONS_LD_JSON.read_bytes(),
    }
    expected_stale = stale_output_paths(render_outputs(), repo_root=REPO_ROOT)
    result = subprocess.run(
        [sys.executable, "code/orchestrators/sync_publications_html.py", "--check"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert {path: path.read_bytes() for path in before} == before
    if expected_stale:
        assert result.returncode != 0
        assert "Stale source-rendered publication outputs" in result.stderr
        for path in expected_stale:
            assert str(path.relative_to(REPO_ROOT)) in result.stderr
    else:
        assert result.returncode == 0, result.stderr
        assert "Checked 2 publication outputs" in result.stdout


def test_collection_page_entity_count():
    rows = load_rows()
    validate_rows(rows)
    collection = build_collection_page(rows)
    assert collection["@type"] == "CollectionPage"
    assert len(collection["mainEntity"]) == len(rows)
    assert f"{len(rows)} works" in collection["description"]


def test_generated_publications_surfaces():
    rows = load_rows()
    html = PUBLICATIONS_HTML.read_text(encoding="utf-8")
    assert f"{len(rows)} Research Works" in html
    assert '<script type="application/ld+json">' in html
    assert 'src="/data/publications-ld.json"' not in html
    og_match = re.search(r'<meta property="og:title" content="([^"]*)">', html)
    twitter_match = re.search(r'<meta name="twitter:title" content="([^"]*)">', html)
    assert og_match and twitter_match
    assert og_match.group(1) == twitter_match.group(1)

    ld = json.loads(PUBLICATIONS_LD_JSON.read_text(encoding="utf-8"))
    assert ld["@type"] == "CollectionPage"
    assert len(ld["mainEntity"]) == len(rows)
    for entity in ld["mainEntity"]:
        assert entity.get("headline")
        assert entity.get("@type")


def test_recent_works_are_static_canonical_links():
    rows = load_rows()
    registry = load_registry()
    rendered = render_outputs(rows)[PUBLICATIONS_HTML]
    recent_list = rendered.split('id="pub-recent-list"', 1)[1].split('</ul>', 1)[0]
    expected = [
        f"works/{canonical_work_key(key_for_num(row.num, registry))}.html"
        for row in list(reversed(rows))[:RECENT_CATALOG_ROWS]
    ]
    assert re.findall(r'href="([^"]+)"', recent_list) == expected
    assert render_outputs_from_template(rows, rendered)[PUBLICATIONS_HTML] == rendered


def _temporary_publication_outputs(
    tmp_path: Path, rendered: dict[Path, str]
) -> dict[Path, str]:
    """Map canonical source-rendered text to isolated real output files."""
    return {
        tmp_path / "publications.html": rendered[PUBLICATIONS_HTML],
        tmp_path / "data" / "publications-ld.json": rendered[PUBLICATIONS_LD_JSON],
    }


def _replace_in_static_tbody(html_text: str, old: str, new: str) -> str:
    tbody_start = html_text.index('<tbody id="pub-tbody">')
    head, tbody = html_text[:tbody_start], html_text[tbody_start:]
    assert old in tbody
    return head + tbody.replace(old, new, 1)


@pytest.mark.parametrize(
    ("cell_template", "doi", "url_suffix"),
    [
        ("[Primary]({url}); [Prior](https://doi.org/10.1000/prior)", "10.1000/explicit;", ""),
        ("[Primary]({url})", "10.1000/explicit.", ""),
        ("[Primary]({url})", "10.1000/explicit,", ""),
        ("[Primary](<{url}>)", "10.1000/explicit;", ""),
        ('[Primary]({url} "Source title")', "10.1000/explicit;", ""),
        ("[Primary]({url} 'Source title')", "10.1000/explicit:", ""),
        ("[Primary](<{url}> (Source title))", "10.1000/explicit!", ""),
        ("[Primary]({url}?)", "10.1000/explicit", "?"),
        ("[Primary]({url}?x=1&y=2#part)", "10.1000/encoded%3F%23;", "?x=1&y=2#part"),
        ("[DOI [Preprint]]({url}); [Prior](https://doi.org/10.1000/prior)", "10.1000/probe;", ""),
        (r"[DOI \[Preprint\]]({url})", "10.1000/probe!", ""),
        ('[DOI [Preprint [v2]]](<{url}> "Source title")', "10.1000/probe,", ""),
        ("[DOI]({url})", "10.1000/a(b(c)d)e(f)", ""),
        ("[DOI]({url}?x=1&amp;y=2&#x26;z=3)", "10.1000/probe;", "?x=1&y=2&z=3"),
        ('[![Cover](https://example.org/cover "Figure ]")]({url})', "10.1000/probe:", ""),
        ("[Outer [Inner]({url})](https://example.org/outer)", "10.1000/probe;", ""),
        ('![Cover](https://example.org/cover.png "Cover thumbnail") [DOI]({url})', "10.1000/review;", ""),
        ("![Cover [Credit](https://example.org/credit)](https://example.org/cover.png) [DOI]({url})", "10.1000/review", ""),
        ("[DOI]({url}?note=a&#10;b;)", "10.1000/review", "?note=a%0Ab;"),
        ("[DOI]({url}?note=a&#13;&Tab;&#x2028;b;)", "10.1000/review", "?note=a%0D%09%E2%80%A8b;"),
    ],
)
def test_explicit_doi_destination_and_identifier(cell_template, doi, url_suffix):
    doi_url = f"https://doi.org/{doi}"
    url = doi_url + url_suffix
    row = load_rows()[0]._replace(link_cell=cell_template.format(url=doi_url))

    outputs = render_outputs([row])
    (entity,) = json.loads(outputs[PUBLICATIONS_LD_JSON])["mainEntity"]
    assert entity["sameAs"] == url
    assert entity["identifier"]["url"] == doi_url
    assert entity["identifier"]["value"] == doi
    assert "citation" not in entity
    tbody = outputs[PUBLICATIONS_HTML].split('<tbody id="pub-tbody">', 1)[1]
    assert f'href="{html.escape(url)}" target="_blank" rel="noopener">→ Link</a>' in tbody

    work = row_to_work(row, visible_source_paths=source_paths())
    exports = {p.name: text for p, text in render_bibliography([work]).items()}
    (work_record,) = json.loads(exports["works.json"])["works"]
    (csl,) = json.loads(exports["bibliography.csl.json"])
    assert work_record["url"] == csl["URL"] == url
    assert work_record["doi"] == csl["DOI"] == doi
    assert f"  doi = {{{doi}}},\n  url = {{{url}}}," in exports["bibliography.bib"]
    assert f"\nDO  - {doi}\nUR  - {url}\n" in exports["bibliography.ris"]


def test_static_publication_href_preserves_a_decoded_literal_backslash():
    url = r"https://doi.org/10.1000/probe?x=\n&y=2"
    row = load_rows()[0]._replace(
        link_cell="[DOI](https://doi.org/10.1000/probe?x=&bsol;n&amp;y=2)"
    )

    outputs = render_outputs([row])
    (entity,) = json.loads(outputs[PUBLICATIONS_LD_JSON])["mainEntity"]
    assert entity["sameAs"] == url
    assert entity["identifier"]["value"] == "10.1000/probe"
    tbody = outputs[PUBLICATIONS_HTML].split('<tbody id="pub-tbody">', 1)[1]
    assert f'href="{html.escape(url)}" target="_blank" rel="noopener">→ Link</a>' in tbody


def test_course_metadata_decodes_the_first_explicit_destination_once():
    url = "https://education.example.org/course(a)</script>?x=1&y=2&keep=&amp;&notit;"
    row = load_rows()[0]._replace(
        typ="Course",
        link_cell=(
            '[Course [2026]](<https://education.example.org/course(a)&lt;/script&gt;?x=1&amp;y=2&amp;keep=&amp;amp;&notit;> "Syllabus")'
            "; [Archive](https://education.example.org/previous)"
        ),
    )
    outputs = render_outputs([row])
    (entity,) = json.loads(outputs[PUBLICATIONS_LD_JSON])["mainEntity"]
    tbody = outputs[PUBLICATIONS_HTML].split('<tbody id="pub-tbody">', 1)[1]
    assert f'href="{html.escape(url)}" target="_blank" rel="noopener">→ Link</a>' in tbody
    assert entity["@type"] == "Course"
    assert entity["sameAs"] == url
    assert "identifier" not in entity
    scripts = re.findall(
        r'<script type="application/ld\+json">(.*?)</script>',
        outputs[PUBLICATIONS_HTML],
        re.DOTALL,
    )
    (inline,) = [
        payload for script in scripts
        if (payload := json.loads(script))["@type"] == "CollectionPage"
    ]
    assert inline["mainEntity"] == [entity]


def test_render_and_check_detect_stale_doi_static_row_and_json_ld(tmp_path: Path):
    """Every generated publication surface must fail an exact no-write check.

    These are the regressions that a count-only dry run misses: a stale DOI
    link, a hand-edited static table row, and a mismatched downloadable JSON-LD
    document.  The HTML cases also prove the renderer replaces the source-owned
    table body instead of preserving its stale contents.
    """
    rendered = render_outputs()
    canonical_html = rendered[PUBLICATIONS_HTML]
    targets = _temporary_publication_outputs(tmp_path, rendered)
    write_output_texts(targets, repo_root=tmp_path)

    tbody = canonical_html[canonical_html.index('<tbody id="pub-tbody">') :]
    doi_match = re.search(r'href="(https://doi\.org/[^"]+)"', tbody)
    assert doi_match
    stale_doi = _replace_in_static_tbody(
        canonical_html,
        doi_match.group(1),
        "https://doi.org/10.0000/stale-static-doi",
    )
    assert (
        render_outputs_from_template(None, stale_doi)[PUBLICATIONS_HTML]
        == canonical_html
    )

    stale_row = _replace_in_static_tbody(
        canonical_html,
        '<td class="td-num">1</td>',
        '<td class="td-num">999</td>',
    )
    assert (
        render_outputs_from_template(None, stale_row)[PUBLICATIONS_HTML]
        == canonical_html
    )

    stale_json_ld = rendered[PUBLICATIONS_LD_JSON].replace(
        '"CollectionPage"', '"StaleCollectionPage"', 1
    )

    html_target, json_target = tuple(targets)
    cases = {
        "stale DOI in static tbody": {html_target: stale_doi},
        "stale static tbody row": {html_target: stale_row},
        "stale JSON-LD": {json_target: stale_json_ld},
    }
    for label, changed in cases.items():
        original = {path: path.read_text(encoding="utf-8") for path in changed}
        try:
            for path, stale in changed.items():
                path.write_text(stale, encoding="utf-8")
            assert stale_output_paths(targets, repo_root=tmp_path) == tuple(changed), (
                label
            )
        finally:
            for path, content in original.items():
                path.write_text(content, encoding="utf-8")


def test_source_owned_template_detects_hand_authored_body_framing_drift(tmp_path: Path):
    """A changed body frame cannot become the check-mode render template.

    Before the source-template split, ``render_outputs()`` read
    ``publications.html`` directly, so a changed navigation/header/body frame
    was preserved in its expected output and the no-write check passed.
    """
    template = load_source_template()
    assert PUBLICATIONS_TEMPLATE.is_file()
    assert "{{PUBLICATIONS_INLINE_LD}}" in template
    assert "{{PUBLICATIONS_STATIC_TBODY}}" in template

    rendered = render_outputs()
    canonical_html = rendered[PUBLICATIONS_HTML]
    assert "{{PUBLICATIONS_STATIC_TBODY}}" not in canonical_html
    targets = _temporary_publication_outputs(tmp_path, rendered)
    write_output_texts(targets, repo_root=tmp_path)
    html_target = tmp_path / "publications.html"

    stale_frame = canonical_html.replace(
        '<header class="page-hero">',
        '<header class="page-hero" data-unowned-frame-drift="true">',
        1,
    )
    assert stale_frame != canonical_html
    html_target.write_text(stale_frame, encoding="utf-8")

    assert stale_output_paths(targets, repo_root=tmp_path) == (html_target,)
    assert render_outputs()[PUBLICATIONS_HTML] == canonical_html


def test_apply_mapping_normalizes_publication_targets(tmp_path: Path):
    """The exact mapping used by ``--apply`` restores every checked target."""
    targets = _temporary_publication_outputs(tmp_path, render_outputs())
    write_output_texts(targets, repo_root=tmp_path)
    html_target, json_target = tuple(targets)
    html_target.write_text(
        targets[html_target] + "\n<!-- stale -->\n", encoding="utf-8"
    )
    json_target.write_text("{}\n", encoding="utf-8")

    assert stale_output_paths(targets, repo_root=tmp_path) == (html_target, json_target)
    write_output_texts(targets, repo_root=tmp_path)
    assert stale_output_paths(targets, repo_root=tmp_path) == ()


def test_render_refuses_a_missing_generated_static_table_body():
    canonical_html = render_outputs()[PUBLICATIONS_HTML]
    missing_tbody = re.sub(
        r'<tbody id="pub-tbody">[\s\S]*?</tbody>',
        "",
        canonical_html,
        count=1,
    )
    with pytest.raises(ValueError, match=r"#pub-tbody"):
        render_outputs_from_template(None, missing_tbody)


def test_canonical_link_url_handles_markdown_doi_and_isbn():
    assert canonical_link_url(
        "[10.5281/zenodo.1](https://doi.org/10.5281/zenodo.1)", "Zenodo"
    ) == ("https://doi.org/10.5281/zenodo.1")
    assert (
        canonical_link_url("10.5281/zenodo.2", "Zenodo")
        == "https://doi.org/10.5281/zenodo.2"
    )
    assert (
        canonical_link_url("978-0-12-345678-9", "Publisher")
        == "https://www.worldcat.org/isbn/978-0-12-345678-9"
    )
    assert canonical_link_url("978-0-12-345678-9", "COGSEC.org") == "https://cogsec.org"
    assert canonical_link_url("—", "Zenodo") == ""


def test_collection_omits_unsigned_science_contributors():
    row = next(row for row in load_rows() if row.num == 156)
    assert not row.authors
    outputs = render_outputs([row])
    page = json.loads(outputs[PUBLICATIONS_LD_JSON])
    (entity,) = page["mainEntity"]
    assert page["author"]["name"] == "Daniel Ari Friedman"
    assert "author" not in entity
    assert "editor" not in entity


def test_version_entity_uses_same_identity_in_collection_and_work_page():
    from build_work_pages import json_ld

    row = next(row for row in load_rows() if row.num == 162)
    outputs = render_outputs([row])
    (collection_entity,) = json.loads(outputs[PUBLICATIONS_LD_JSON])["mainEntity"]
    work = row_to_work(row, visible_source_paths=source_paths())
    from dataclasses import asdict

    version = asdict(work)
    version["publishing"] = {"present_platforms": ["Zenodo (DOI)"]}
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(
            "build_work_pages.present_platform_urls",
            lambda _: ["https://doi.org/10.5281/zenodo.13273681"],
        )
        work_entity = json.loads(json_ld(version))
    assert work_entity["sameAs"] == ["https://doi.org/10.5281/zenodo.13273682"]
    for field in ("@id", "url", "mainEntityOfPage", "@type"):
        assert collection_entity[field] == work_entity[field]
    assert work_entity["url"].endswith(
        "Friedman2024CommentsNationalDigitalTwins033.html#citation-"
        "Friedman2024CommentsSubmittedByBlockScience162"
    )
    assert collection_entity["identifier"]["value"] == work.doi


def test_work_schema_type_maps_known_types():
    assert work_schema_type("Paper") == "ScholarlyArticle"
    assert work_schema_type("Book") == "Book"
    assert work_schema_type("Presentation") == "PresentationDigitalDocument"
    assert work_schema_type("Course") == "Course"
    assert work_schema_type("Series") == "CreativeWorkSeries"
    assert work_schema_type("Unknown Type") == "CreativeWork"


def test_publications_template_includes_report_filter_button():
    template = (REPO_ROOT / "code" / "templates" / "publications.html.tmpl").read_text(
        encoding="utf-8"
    )
    assert 'data-type-filter="Report"' in template
