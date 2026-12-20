"""Tests for the scoped external-link checker."""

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
import docxology_tools  # noqa: E402, F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)


from check_external_links import (  # noqa: E402
    PHILPEOPLE_SNAPSHOT_URL,
    access_anchor,
    access_body_error,
    access_options,
    build_report,
    cached_report_errors,
    clean_url,
    category,
    collect_urls,
    collect_urls_from_text,
    doi_from_url,
    lookup_doi_handle,
    request_url,
    scan_files,
)
import build_external_link_triage  # noqa: E402


def test_redirect_failure_retries_get_and_retains_the_transport_error(monkeypatch):
    url = "https://example.org/loop"
    calls = []

    def redirect_loop(args, **kwargs):
        assert "--compressed" in args
        assert args[args.index("--max-redirs") + 1] == "12"
        calls.append("HEAD" if "--head" in args else "GET")
        return subprocess.CompletedProcess(
            args, 47, f"302\t{url}", "curl: (47) Maximum redirects followed"
        )

    monkeypatch.setattr("check_external_links.subprocess.run", redirect_loop)
    row = request_url(url, 1)
    assert calls == ["HEAD", "GET"]
    assert row["method"] == "GET" and not row["ok"]
    assert row["status"] == 302 and "redirects" in row["error"]
    assert category(row) == build_external_link_triage.category(row) == "review"


def test_clean_url_strips_trailing_tab():
    assert clean_url("https://example.com/path\t") == "https://example.com/path"
    assert clean_url("https://example.com/path.\t\n\r") == "https://example.com/path"


def test_collect_urls_ignores_csp_source_expression_but_keeps_links():
    text = (
        '<meta http-equiv="Content-Security-Policy" '
        'content="frame-src https://www.youtube-nocookie.com;">'
        '<iframe src="https://www.youtube-nocookie.com/embed/demo"></iframe>'
        '<a href="https://example.org/working">working</a>'
    )

    assert collect_urls_from_text(text) == [
        "https://www.youtube-nocookie.com/embed/demo",
        "https://example.org/working",
    ]


def test_html_query_separators_share_one_link_with_the_markdown_source(tmp_path):
    target = "https://example.org/search?term=ice%26snow&notin=2&lang=en"
    html = target.replace("&lang=", "&amp;lang=")
    (tmp_path / "index.html").write_text(f'<a href="{html}">Search</a>', encoding="utf-8")
    (tmp_path / "README.md").write_text(f"[Search]({target})", encoding="utf-8")

    assert collect_urls(tmp_path) == {target: ["README.md", "index.html"]}
    assert collect_urls_from_text(html) == [html]


def test_html_ampersands_decode_once_and_keep_script_literals():
    text = (
        '<script type="application/ld+json">{"url":"https://example.org/?a&amp;b"}</script>'
        '<a href="https://example.org/?a&#38;b&#x26;c&amp;amp;d">search</a>'
    )
    assert collect_urls_from_text(text, html_source=True) == [
        "https://example.org/?a&amp;b",
        "https://example.org/?a&b&c&amp;d",
    ]


def test_script_source_is_an_html_attribute_while_the_body_preserves_literals():
    html = (
        '<SCRIPT src="https://example.org/a.js?id=1&amp;lang=en"></SCRIPT>'
        '<style>p {background: url("https://example.org/image?a&amp;b")}</style>'
    )
    assert collect_urls_from_text(html, html_source=True) == [
        "https://example.org/a.js?id=1&lang=en",
        "https://example.org/image?a&amp;b",
    ]


def test_scan_files_includes_root_html_but_not_nested_html(tmp_path: Path):
    (tmp_path / "redirect.html").write_text("<!doctype html>", encoding="utf-8")
    nested = tmp_path / "works"
    nested.mkdir()
    (nested / "index.html").write_text("<!doctype html>", encoding="utf-8")

    scope = scan_files(tmp_path)

    assert "redirect.html" in scope
    assert "works/index.html" not in scope


def test_build_report_accounting_when_limited():
    sources = {
        "https://a.example/1": ["index.html"],
        "https://a.example/2": ["index.html"],
        "https://a.example/3": ["README.md"],
    }

    def local_request(url: str, timeout: int) -> dict:
        assert timeout == 1
        ok = url.endswith("1")
        return {
            "url": url,
            "ok": ok,
            "status": 200 if ok else 404,
            "method": "HEAD",
            "final_url": url,
            "error": "",
        }

    report = build_report(
        timeout=1,
        workers=2,
        limit=2,
        url_sources=sources,
        request=local_request,
    )
    assert report["total_unique_urls"] == 3
    assert report["checked_urls"] == 2
    assert report["unchecked_urls"] == 1
    assert report["ok"] + report["warnings"] == report["checked_urls"]
    assert (
        report["checked_urls"] + report["unchecked_urls"] == report["total_unique_urls"]
    )
    assert report["ok"] + report["warnings"] == 2


def test_cached_report_check_rejects_stale_redirect_scope_and_url_coverage():
    stale_sources = {"https://example.org/old": ["index.html"]}

    def local_request(url: str, timeout: int) -> dict:
        return {
            "url": url,
            "ok": True,
            "status": 200,
            "method": "HEAD",
            "final_url": url,
            "error": "",
        }

    report = build_report(
        timeout=1,
        workers=1,
        limit=None,
        url_sources=stale_sources,
        request=local_request,
    )
    report["scope"] = ["index.html"]

    errors = cached_report_errors(
        report,
        url_sources={"https://example.org/new": ["redirect.html"]},
        scope=["index.html", "redirect.html"],
    )

    assert any("scope does not match" in error for error in errors)
    assert any("URL coverage does not match" in error for error in errors)


def test_footer_build_stamp_permalinks_are_out_of_scope():
    """A URL that changes on every regeneration cannot be a coverage contract.

    The footer stamp links to the payload-anchored commit, so each
    regeneration introduced one "missing" SHA and left the previous ones
    "unexpected" — the cached report could never be current for more than
    one commit, and the gate that depends on it was permanently red.
    """
    text = (
        '<p class="build-stamp">'
        '<a href="https://github.com/docxology/docxology/commit/3f7aa938">build 3f7aa938</a></p>'
        '<a href="https://github.com/docxology/docxology/releases/tag/v1">release</a>'
    )
    assert collect_urls_from_text(text) == [
        "https://github.com/docxology/docxology/releases/tag/v1",
    ]


class _Handle:
    """Stub handle-API transport that replays scripted (status, headers, body)."""

    def __init__(self, *responses):
        self.responses = list(responses)
        self.calls: list[str] = []

    def __call__(self, url: str, timeout: int):
        self.calls.append(url)
        return self.responses.pop(0)


_FOUND = (200, {}, '{"responseCode": 1}')
_DOI_URL = "https://doi.org/10.5281/zenodo.1"


def _doi_request(status: int):
    def request(url: str, timeout: int) -> dict:
        return {
            "url": url,
            "ok": 200 <= status < 400,
            "status": status,
            "method": "GET",
            "final_url": url,
            "error": "",
        }

    return request


def _report(transport, status=429, url=_DOI_URL, sleeps=None):
    return build_report(
        timeout=1,
        workers=1,
        limit=None,
        url_sources={url: ["index.html"]},
        request=_doi_request(status),
        registry_transport=transport,
        registry_sleep=(sleeps.append if sleeps is not None else lambda _s: None),
    )["results"][0]


def test_doi_from_url_only_accepts_doi_hosts():
    assert doi_from_url(_DOI_URL) == "10.5281/zenodo.1"
    assert doi_from_url("https://example.org/10.5281/zenodo.1") is None
    assert doi_from_url("https://doi.org/not-a-doi") is None


def test_429_then_handle_ok_is_verified_via_registry_but_never_ok():
    sleeps: list[float] = []
    transport = _Handle((429, {"Retry-After": "7"}, ""), _FOUND)
    row = _report(transport, sleeps=sleeps)
    assert row["category"] == "verified-via-doi-registry"
    assert row["registry_status"] == "registered"
    assert row["ok"] is False and row["status"] == 429
    assert sleeps == [7.0]  # Retry-After honored
    assert len(transport.calls) == 2


def test_handle_404_marks_doi_for_replacement():
    row = _report(_Handle((404, {}, "")), status=403)
    assert row["registry_status"] == "not-found"
    assert row["category"] == "needs-replacement"


def test_handle_unavailable_keeps_bot_protected_category_and_bounds_retries():
    transport = _Handle(*[(503, {}, "")] * 3)
    row = _report(transport)
    assert row["registry_status"] == "unavailable"
    assert row["category"] == "bot-protected-or-rate-limited"
    assert len(transport.calls) == 3  # one try plus two bounded retries


def test_retry_after_is_capped():
    sleeps: list[float] = []
    transport = _Handle((429, {"Retry-After": "9999"}, ""), _FOUND)
    assert lookup_doi_handle("10.1/x", 1, transport=transport, sleep=sleeps.append) == "registered"
    assert sleeps == [30.0]


def test_registry_lookup_skips_non_doi_and_non_blocked_rows():
    transport = _Handle()
    row = _report(transport, url="https://example.org/page")
    assert "registry_status" not in row
    row = _report(transport, status=404)
    assert "registry_status" not in row
    assert transport.calls == []


def test_triage_builder_uses_the_same_registry_category():
    row = {"url": _DOI_URL, "ok": False, "status": 429, "registry_status": "registered"}
    assert category(row) == build_external_link_triage.category(row)
    assert category({"url": _DOI_URL, "ok": False, "status": 429}) == "bot-protected-or-rate-limited"


def test_triage_connects_only_same_date_review_without_clearing_warnings(tmp_path):
    report = tmp_path / "external_links_2026-12-16.json"
    row = {
        "url": "https://example.org/",
        "ok": False,
        "status": 403,
        "sources": ["a.md", "a.md", "b.md"],
    }
    report.write_text(json.dumps({"checked_urls": 1, "results": [row]}))
    (tmp_path / "link_and_identifier_review_2026-12-15.md").touch()
    before, _ = build_external_link_triage.build(report, repo_root=tmp_path)
    assert "review" not in before
    review = tmp_path / "link_and_identifier_review_2026-12-16.md"
    review.touch()
    after, markdown = build_external_link_triage.build(report, repo_root=tmp_path)
    assert after["review"] == review.name and review.name in markdown
    assert after["warnings"] == before["warnings"] == 1
    assert "a.md, b.md" in markdown and "a.md, a.md" not in markdown


def test_access_options_are_scoped_and_doi_records_are_exact(tmp_path):
    root = Path(__file__).resolve().parents[2]
    options = access_options(root)
    sources = collect_urls(root)
    assert options and all(
        "pages/LINKS.md" in sources[url]
        for key, value in options.items() for url in (key, value["url"])
        if url != PHILPEOPLE_SNAPSHOT_URL
    )
    (tmp_path / "pages").mkdir()
    path = tmp_path / "pages/LINKS.md"
    heading = "# Links\n## Access alternatives\n"
    row = "| [DOI](https://doi.org/10.1234/a) | [Citation](https://api.crossref.org/works/10.1234/a) | Record | Article. |\n"
    path.write_text(heading + row)
    assert access_options(tmp_path)["https://doi.org/10.1234/a"]["coverage"] == "record"
    for bad in (row * 2, row.replace("works/10.1234/a", "works/10.1234/b"),
                row.replace("api.crossref.org/works", "doi.org"), row.replace("Record", "Other")):
        path.write_text(heading + bad)
        with pytest.raises(ValueError):
            access_options(tmp_path)


def test_access_get_rejects_challenges_and_wrong_metadata(monkeypatch):
    url = "https://api.crossref.org/works/10.1234/a"
    assert access_body_error(url, b'{"message":{"DOI":"10.1234/A"}}') == ""
    for bad in (b'{}', b'{"message":{"DOI":"10.1234/b"}}', b'not json', b''):
        assert access_body_error(url, bad)

    for title in (b"Client Challenge", b"Attention Required! | Cloudflare", b"Site - Security verification"):
        assert "challenge" in access_body_error("https://example.org", b"<title>" + title + b"</title>")

    def get(args, **kwargs):
        assert "--head" not in args
        Path(args[args.index("--output") + 1]).write_bytes(
            b"<title>Checking your browser - reCAPTCHA</title>"
        )
        return subprocess.CompletedProcess(args, 0, "200\thttps://example.org/post", "")

    monkeypatch.setattr(subprocess, "run", get)
    result = request_url("https://example.org/post", 2, alternative=True)
    assert not result["ok"] and result["status"] == 200
    assert "challenge" in result["access_error"] == result["error"]


def test_access_get_rejects_non_200_success_status(monkeypatch):
    url = "https://example.org/partial"

    def get(args, **kwargs):
        assert "--head" not in args
        Path(args[args.index("--output") + 1]).write_bytes(b"Partial response")
        return subprocess.CompletedProcess(args, 0, f"206\t{url}", "")

    monkeypatch.setattr(subprocess, "run", get)
    result = request_url(url, 2, alternative=True)
    assert not result["ok"] and result["status"] == 206
    assert "complete HTTP 200" in result["error"]


def test_access_triage_preserves_warnings_and_distinguishes_context(tmp_path):
    (tmp_path / "pages").mkdir()
    url, alt = "https://example.org/profile", "https://example.org/post"
    (tmp_path / "pages/LINKS.md").write_text(
        "# Links\n## Access alternatives\n"
        f"| [Profile]({url}) | [Post]({alt}) | Context | Byline only. |\n"
    )
    report = tmp_path / "external_links_2026-12-16.json"
    source = dict(url=url, ok=False, status=999)
    target = dict(url=alt, ok=True, method="GET", status=200, access_error="", final_url=alt)

    def triage(*rows):
        report.write_text(json.dumps({"checked_urls": len(rows), "results": rows}))
        return build_external_link_triage.build(report, repo_root=tmp_path)[0]

    data = triage(source, target)
    assert data["warnings"] == data["context_only"] == data["ok"] == 1
    assert data["without_alternative"] == data["alternative_records"] == 0
    row, = data["warnings_by_category"]["bot-protected-or-rate-limited"]
    assert row["access_guide"] == f"discovery.html#{access_anchor(url)}"
    assert access_anchor(url) == "access-7e6f89e71065"
    assert triage(source)["without_alternative"] == 1
    assert triage(dict(source, status=404), target)["without_alternative"] == 1
    for patch in (dict(status=404, ok=False), dict(status=302), dict(method="HEAD"),
                  dict(final_url=url), dict(access_error="challenge"), dict(access_error=None)):
        assert triage(source, {**target, **patch})["context_only"] == 0


def test_doi_alternative_also_requires_registered_handle():
    doi = "https://doi.org/10.1234/a"
    url = "https://api.crossref.org/works/10.1234/a"
    options = {doi: dict(url=url, coverage="record")}
    observations = {url: dict(ok=True, status=200, method="GET", final_url=url, access_error="")}
    row = dict(url=doi, status=403, ok=False)
    check = build_external_link_triage.checked_alternative
    for registry in ("not-found", "unavailable", None):
        assert check(dict(row, registry_status=registry), options, observations) is None
    assert check(dict(row, registry_status="registered"), options, observations)["coverage"] == "record"


def test_archived_europe_pmc_reader_link_is_pinned_and_checked():
    from docxology_tools import europe_pmc

    options = access_options(Path(__file__).resolve().parents[2])
    assert options[europe_pmc.BROWSER_SEARCH]["url"] == europe_pmc.READER_SEARCH
    assert options[europe_pmc.READER_SEARCH]["url"] == europe_pmc.ARCHIVE
    assert options[europe_pmc.BROWSER_SEARCH]["coverage"] == "record"
    assert options[europe_pmc.READER_SEARCH]["coverage"] == "record"
    assert "checksum" in access_body_error(europe_pmc.ARCHIVE, b'{"sections": []}')


def test_live_ebi_outage_retains_warning_and_requires_verified_dated_reader_copy():
    from build_external_link_triage import checked_alternative
    from docxology_tools import europe_pmc

    options = access_options(Path(__file__).resolve().parents[2])
    live = europe_pmc.READER_SEARCH
    archive = europe_pmc.ARCHIVE
    row = dict(url=live, ok=False, status=503, final_url=live)
    target = dict(ok=True, status=200, method="GET", final_url=archive, access_error="")
    result = checked_alternative(row, options, {archive: target})
    assert result and result["url"] == archive
    assert not row["ok"] and category(row) == "upstream-transient"
    assert checked_alternative(row, options, {}) is None
    assert checked_alternative(row, options, {archive: dict(target, access_error="checksum")}) is None
    assert checked_alternative(dict(row, status=404), options, {archive: target}) is None


def test_europe_pmc_browser_falls_back_only_after_observed_live_failure():
    from build_external_link_triage import checked_alternative
    from docxology_tools import europe_pmc

    options = access_options(Path(__file__).resolve().parents[2])
    browser = dict(url=europe_pmc.BROWSER_SEARCH, ok=False, status=403)
    live = europe_pmc.READER_SEARCH
    archive = europe_pmc.ARCHIVE

    def checked(url):
        return dict(url=url, status=200, ok=True, method="GET", final_url=url, access_error="")

    observations = {live: checked(live), archive: checked(archive)}
    assert checked_alternative(browser, options, observations)["url"] == live
    observations[live].update(ok=False, status=503, method="HEAD")
    assert checked_alternative(browser, options, observations) is None
    observations[live]["method"] = "GET"
    result = checked_alternative(browser, options, observations)
    assert result["url"] == archive and result["via"] == live
    observations[live].update(ok=False, status=200, access_error="query mismatch")
    assert checked_alternative(browser, options, observations)["url"] == archive
    observations[live]["status"] = 206
    assert checked_alternative(browser, options, observations)["url"] == archive
    observations[live]["final_url"] = "https://example.org/login"
    assert checked_alternative(browser, options, observations) is None
    assert checked_alternative(observations[live], options, observations) is None
    observations[live]["final_url"] = live
    assert checked_alternative(browser | {"status": 404}, options, observations) is None
    observations[live].update(status=404)
    assert checked_alternative(browser, options, observations) is None
    observations.pop(live)
    assert checked_alternative(browser, options, observations) is None
    observations[live] = checked(live) | {"ok": False, "status": 503}
    observations[archive]["access_error"] = "checksum mismatch"
    assert checked_alternative(browser, options, observations) is None


def test_europe_pmc_live_reader_requires_exact_query_and_complete_page():
    from docxology_tools import europe_pmc

    url = europe_pmc.READER_SEARCH
    payload = {
        "request": {"queryString": europe_pmc.QUERY},
        "hitCount": 1,
        "resultList": {"result": [{"title": "Example", "id": "1", "source": "MED"}]},
    }
    assert access_body_error(url, json.dumps(payload).encode()) == ""
    for invalid in (
        payload | {"request": {"queryString": "another author"}},
        payload | {"hitCount": 2},
        payload | {"errCode": 500},
    ):
        assert "Invalid Europe PMC reader results" in access_body_error(
            url, json.dumps(invalid).encode(),
        )
    assert "Invalid Europe PMC reader results" in access_body_error(url, b"not json")


def test_europe_pmc_alternatives_are_fixed_to_the_reviewed_chain(tmp_path):
    from docxology_tools import europe_pmc

    (tmp_path / "pages").mkdir()
    path = tmp_path / "pages/LINKS.md"
    for original, wrong in (
        (europe_pmc.BROWSER_SEARCH, europe_pmc.ARCHIVE),
        (europe_pmc.READER_SEARCH, "https://example.org/index"),
    ):
        path.write_text(
            "# Links\n## Access alternatives\n"
            f"| [Europe PMC]({original}) | [Results]({wrong}) | Record | Evidence. |\n"
        )
        with pytest.raises(ValueError, match="Mismatched Europe PMC alternative"):
            access_options(tmp_path)


def test_access_alternative_requires_the_record_owners_orcid(tmp_path):
    identifier = "0000-0001-6232-9096"
    api = "https://pub.orcid.org/v3.0/" + identifier
    original = "https://orcid.org/" + identifier
    options = access_options(Path(__file__).resolve().parents[2])
    assert options[original]["url"] == api and options[original]["coverage"] == "record"
    scholar = next(u for u in options if u.startswith("https://scholargps.com/"))
    assert options[scholar]["url"] == api and options[scholar]["coverage"] == "context"
    xml = (
        f'<record xmlns="http://www.orcid.org/ns/record" path="/{identifier}">'
        f'<orcid-identifier xmlns="http://www.orcid.org/ns/common"><path>{identifier}</path>'
        '</orcid-identifier></record>'
    ).encode()
    assert access_body_error(api, xml) == ""
    for bad in (
        b"<html>Redirect</html>", b"truncated", xml.replace(b"/0000", b"/1111"),
        xml.replace(b">0000", b">1111"), xml.replace(b"orcid-identifier", b"work"),
    ):
        assert access_body_error(api, bad)
    (tmp_path / "pages").mkdir()
    (tmp_path / "pages/LINKS.md").write_text(
        f"# Links\n## Access alternatives\n| [ORCID]({original}) | [XML]({api}1) | Record | Wrong. |\n"
    )
    with pytest.raises(ValueError, match="ORCID"):
        access_options(tmp_path)


def test_access_directory_matches_the_public_routes_and_escapes_notes(tmp_path):
    from html import escape

    from check_external_links import access_anchor, access_rows
    from sync_site_facts import render_access_rows

    repo = Path(__file__).resolve().parents[2]
    rows = render_access_rows(repo)
    assert rows in (repo / "discovery.html").read_text()
    for original, source in access_rows(repo).items():
        anchor = f'<tr id="{access_anchor(original)}">'
        (row,) = (line for line in rows.splitlines() if anchor in line)
        assert row.index(f'href="{escape(source["url"])}"') < row.index(f'href="{escape(original)}"')
        if source["note"].startswith("[Read the full text]"):
            assert row.index('>Read full text</a>') < row.index(f'href="{escape(source["url"])}"')
    assert 'href="papers/' in rows and 'href="pages/BIBLIOGRAPHY.md"' in rows
    (tmp_path / "pages").mkdir()
    (tmp_path / "pages/LINKS.md").write_text(
        "# Links\n## Access alternatives\n"
        "| [A&B](https://example.org/a) | [Copy](https://example.org/b) | Context | <img> |\n"
    )
    rows = render_access_rows(tmp_path)
    assert "&lt;img&gt;" in rows and "A&amp;B" in rows and "<img>" not in rows


def test_accepted_without_profile_content_uses_a_checked_fallback(monkeypatch):
    from build_external_link_triage import checked_alternative

    profile = "https://dblp.org/pid/346/2173.html"
    xml = "https://api.dblp.org/v1/pid/346/2173.xml"

    def accepted(args, **kwargs):
        assert "--head" not in args
        Path(args[args.index("--output") + 1]).write_bytes(b"<title>Client Challenge</title>")
        return subprocess.CompletedProcess(args, 0, f"202\t{profile}", "")

    monkeypatch.setattr(subprocess, "run", accepted)
    row = request_url(profile, 2)
    assert row["status"] == 202 and row["method"] == "GET" and not row["ok"]
    assert category(row) == "bot-protected-or-rate-limited"
    choices = access_options(Path(__file__).resolve().parents[2])
    target = {xml: dict(ok=True, status=200, method="GET", final_url=xml, access_error="")}
    assert checked_alternative(row, choices, target)["coverage"] == "record"
    assert checked_alternative(dict(row, status=404), choices, target) is None
    assert checked_alternative(dict(row, status=503), choices, target) is not None
    assert checked_alternative(row, choices, {xml: dict(target[xml], status=202)}) is None


def test_supplemental_alternative_must_match_the_reviewed_route_and_scope(tmp_path):
    (tmp_path / "pages").mkdir()
    path = tmp_path / "pages/LINKS.md"
    from docxology_tools.supplemental_profiles import DBLP, SEMANTIC_SCHOLAR

    for route, url, coverage in (
        (DBLP, "https://example.org/other-profile", "Record"),
        (SEMANTIC_SCHOLAR, SEMANTIC_SCHOLAR.url, "Record"),
    ):
        path.write_text(
            "# Links\n## Access alternatives\n"
            f"| [Original]({route.original_url}) | [Alternate]({url}) | {coverage} | Evidence. |\n"
        )
        with pytest.raises(ValueError, match="Mismatched supplemental profile alternative"):
            access_options(tmp_path)


@pytest.mark.parametrize(
    ("original", "markers"),
    [
        ("https://medium.com/@curiocards/daniel-friedman-decentralized-beauty-nft-art-and-ants-7dc664b72534", (
            'id="post-title"', "Daniel Friedman: Drawing Decentralized Beauty From Biology",
            "2022-08-21", "A form for success", "Decentralized Science",
        )),
        ("https://troncale.sched.com/", (
            "Celebrating Dr. Len Troncale: Print Schedule", "2025-09-17",
            "Active Inference and Systems Process", "Daniel Ari Friedman",
            'id="c091ab33fb97fc9fd0419b1fa329c7b7"',
        )),
    ],
)
def test_reviewed_external_routes_require_record_markers(original, markers):
    repo = Path(__file__).resolve().parents[2]
    option = access_options(repo)[original]
    assert option["coverage"] == "record"
    assert not access_body_error(option["url"], "<p>".join(markers).encode())
    for marker in markers:
        incomplete = "<p>".join(value for value in markers if value != marker).encode()
        assert access_body_error(option["url"], incomplete)


def test_philpeople_snapshot_cannot_cover_a_different_record_or_changed_bytes(tmp_path):
    from check_external_links import PHILPEOPLE_PUBLICATIONS, PHILPEOPLE_SNAPSHOT_PATH

    repo = Path(__file__).resolve().parents[2]
    options = access_options(repo)
    option = options[PHILPEOPLE_PUBLICATIONS]
    original = {"url": PHILPEOPLE_PUBLICATIONS, "status": 403, "ok": False}
    check = build_external_link_triage.checked_alternative
    assert check(original, options, {}, repo_root=tmp_path) is None

    snapshot = tmp_path / PHILPEOPLE_SNAPSHOT_PATH
    snapshot.parent.mkdir()
    snapshot.write_bytes((repo / PHILPEOPLE_SNAPSHOT_PATH).read_bytes())
    result = check(original, options, {}, repo_root=tmp_path)
    assert result["coverage"] == "record"
    assert result["verification"] == "pinned-site-snapshot" and "status" not in result
    assert check({**original, "status": 404}, options, {}, repo_root=tmp_path) is None
    assert check({**original, "url": "https://example.org"}, {"https://example.org": option},
                 {}, repo_root=tmp_path) is None

    snapshot.write_bytes(snapshot.read_bytes() + b"\n")
    assert check(original, options, {}, repo_root=tmp_path) is None
    snapshot.write_bytes(b" " * 32_769)
    assert check(original, options, {}, repo_root=tmp_path) is None


@pytest.mark.parametrize(
    "url",
    [
        "https://linkedin.com/in/danielarifriedman",
        "https://www.linkedin.com/in/danielarifriedman/",
    ],
)
def test_linkedin_profile_body_and_redirect_are_checked(monkeypatch, url):
    profile = "https://www.linkedin.com/in/danielarifriedman"
    title = b"<title>Daniel Ari Friedman | LinkedIn</title>"
    profile_html = b"<html><head>" + title + b"</head></html>"

    def request(body, final_url):
        def get(args, **kwargs):
            assert "--head" not in args
            Path(args[args.index("--output") + 1]).write_bytes(body)
            return subprocess.CompletedProcess(args, 0, f"200\t{final_url}", "")

        monkeypatch.setattr(subprocess, "run", get)
        return request_url(url, 2)

    challenge = request(b"<title>Checking your browser - reCAPTCHA</title>", url)
    assert challenge["status"] == 200 and challenge["method"] == "GET"
    assert not challenge["ok"] and "challenge" in challenge["access_error"]
    login = b"<title>Sign Up | LinkedIn</title>"
    assert not request(login, url)["ok"]
    assert not request(login + b"<!-- " + title + b" -->", url)["ok"]
    assert not request(login + b"<script>const name = '" + title + b"';</script>", url)["ok"]
    assert not request(b"<head><template>" + title + b"</template></head>", url)["ok"]
    assert not request(b"<template>" + profile_html + b"</template>", url)["ok"]
    assert not request(b"<head></HEAD><body><svg>" + title + b"</svg></body>", url)["ok"]
    assert not request(profile_html, "https://www.linkedin.com/")["ok"]
    assert request(profile_html, profile)["ok"]


def test_linkedin_alias_shares_only_the_canonical_profile_context(tmp_path):
    profile = "https://www.linkedin.com/in/danielarifriedman"
    alias = "https://linkedin.com/in/danielarifriedman"
    post = "https://www.linkedin.com/posts/danielarifriedman_example"
    (tmp_path / "pages").mkdir()
    (tmp_path / "pages/LINKS.md").write_text(
        "# Links\n## Access alternatives\n"
        f"| [Profile]({profile}) | [Post]({post}) | Context | Byline only. |\n"
    )
    source = tmp_path / "external_links_2026-12-20.json"
    blocked = {"url": alias, "status": 200, "ok": False, "access_error": "reCAPTCHA"}
    target = {"url": post, "status": 200, "ok": True, "access_error": "",
              "method": "GET", "final_url": post}
    source.write_text(json.dumps({"checked_urls": 2, "results": [blocked, target]}))
    doc, _ = build_external_link_triage.build(source, repo_root=tmp_path)
    warning, = doc["warnings_by_category"]["bot-protected-or-rate-limited"]
    assert warning["url"] == alias
    assert warning["alternative"]["coverage"] == "context"
    assert warning["access_guide"] == f"discovery.html#{access_anchor(profile)}"
    options = access_options(tmp_path)
    check = build_external_link_triage.checked_alternative
    assert not check({**blocked, "status": 404}, options, {post: target})
    assert not check({**blocked, "url": alias + "-other"}, options, {post: target})


def test_cached_linkedin_profile_needs_body_checked_get_evidence():
    url = "https://linkedin.com/in/danielarifriedman"
    sources = {url: ["index.html"]}
    row = {"url": url, "status": 200, "ok": True, "method": "GET", "final_url": url,
           "access_error": "", "sources": sources[url]}
    payload = {"scope": ["index.html"], "total_unique_urls": 1, "checked_urls": 1,
               "unchecked_urls": 0, "results": [row]}

    def errors(**patch):
        return cached_report_errors(
            {**payload, "results": [{**row, **patch}]}, url_sources=sources, scope=payload["scope"]
        )

    assert not errors()
    assert not errors(ok=False, access_error="challenge")
    for patch in ({"method": "HEAD"}, {"access_error": None}, {"access_error": "challenge"},
                  {"final_url": "https://www.linkedin.com/"}, {"status": 206}):
        assert "LinkedIn profile lacks body-checked GET evidence" in errors(**patch)[0]


def test_linkedin_access_rows_require_canonical_profile_spelling(tmp_path):
    (tmp_path / "pages").mkdir()
    profile = "https://www.linkedin.com/in/danielarifriedman"
    alias = "https://linkedin.com/in/danielarifriedman"
    table = tmp_path / "pages/LINKS.md"
    header = "# Links\n## Access alternatives\n"
    table.write_text(header + f"| [Profile]({alias}) | [Post](https://example.org/post) | Context | Byline only. |\n")
    with pytest.raises(ValueError, match="canonical LinkedIn profile"):
        access_options(tmp_path)
    table.write_text(header + f"| [Profile]({profile}) | [Alias]({alias}) | Record | Same request. |\n")
    with pytest.raises(ValueError, match="circular access alternative"):
        access_options(tmp_path)
