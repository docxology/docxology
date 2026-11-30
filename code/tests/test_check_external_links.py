"""Tests for the scoped external-link checker."""

from __future__ import annotations

import sys
from pathlib import Path

# docxology_tools owns the canonical bootstrap; this locate makes the package importable.
_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))
import docxology_tools  # noqa: E402, F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)


from check_external_links import (  # noqa: E402
    build_report,
    cached_report_errors,
    clean_url,
    category,
    collect_urls_from_text,
    doi_from_url,
    lookup_doi_handle,
    scan_files,
)
import build_external_link_triage  # noqa: E402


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
