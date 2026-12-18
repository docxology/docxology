from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))
import docxology_tools  # noqa: E402,F401
import refresh_public_source_inventory as inventory  # noqa: E402


def test_external_output_finishes_and_reports_source_warnings(
    tmp_path, monkeypatch, capsys
):
    output = tmp_path / "inventory.json"
    payload = {"sections": [{"label": "restricted source", "ok": False}]}
    monkeypatch.setattr(inventory, "build_report", lambda **kwargs: payload)
    monkeypatch.setattr(sys, "argv", ["inventory", "--output", str(output)])

    inventory.main()

    assert json.loads(output.read_text()) == payload
    printed = capsys.readouterr().out
    assert f"wrote {output} with 1 sections" in printed
    assert "warnings: restricted source" in printed


class Response:
    def __init__(self, status, body):
        self.status, self.body = status, body

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self, bound):
        return self.body[:bound]


@pytest.mark.parametrize(
    "status,body",
    [
        (202, b"<title>Making sure you are not a bot</title>"),
        (202, b""),
        (200, b""),
        (200, b"<html><body>unavailable</body></html>"),
        (200, b"<title>   </title>"),
    ],
)
def test_incomplete_advisory_response_is_unavailable(monkeypatch, status, body):
    monkeypatch.setattr(
        inventory.urllib.request,
        "urlopen",
        lambda *args, **kwargs: Response(status, body),
    )
    result = inventory.public_page("https://example.org/author", "author advisory")
    assert result["ok"] is False
    assert result["items"] == []
    assert "error" in result


def test_complete_advisory_page_retains_observed_title(monkeypatch):
    monkeypatch.setattr(
        inventory.urllib.request,
        "urlopen",
        lambda *args, **kwargs: Response(
            200, b"<html><title>Author profile</title></html>"
        ),
    )
    assert inventory.public_page("https://example.org/author", "author advisory") == {
        "label": "author advisory",
        "url": "https://example.org/author",
        "ok": True,
        "items": [{"status": 200, "title": "Author profile"}],
    }


def _blocked_response(*args, **kwargs):
    return Response(202, b"<title>Making sure you are not a bot</title>")


def test_supplemental_dblp_preserves_blocked_original_and_verifies_exact_record(
    monkeypatch,
):
    from docxology_tools import supplemental_profiles as profiles

    route = profiles.DBLP

    class RecordResponse(Response):
        def geturl(self):
            return route.url

    calls = []

    def open_url(request, *, timeout):
        calls.append((request.full_url, request.get_method(), timeout))
        if request.full_url == route.original_url:
            return _blocked_response()
        return RecordResponse(
            200,
            (
                b'<dblpperson name="Daniel Ari Friedman" pid="346/2173" n="1">'
                b'<person><author pid="346/2173">Daniel Ari Friedman</author></person>'
                b"</dblpperson>"
            ),
        )

    monkeypatch.setattr(inventory.urllib.request, "urlopen", open_url)
    section = inventory.dblp_author_profile()
    assert (section["url"], section["ok"], section["status"], section["items"]) == (
        route.original_url,
        False,
        202,
        [],
    )
    alt = section["alternative"]
    assert (
        alt["ok"] is True and alt["coverage"] == "record" and alt["mode"] == "live-api"
    )
    assert alt["evidence"] == {"pid": "346/2173", "name": "Daniel Ari Friedman"}
    assert calls == [(route.original_url, "GET", 20), (route.url, "GET", 20)]
    assert not profiles.supplemental_section_errors([section], alt["checked_at"])
    assert profiles.supplemental_section_errors([section], "2026-01-01T00:00:00Z")

    for field, changed in [
        ("mode", "dated-archive"),
        ("status", 202),
        ("final_url", route.original_url),
        ("url", route.original_url),
        ("coverage", "context"),
        ("evidence", {"pid": "346/0000", "name": "Daniel Ari Friedman"}),
    ]:
        assert profiles.supplemental_section_errors(
            [dict(section, alternative=dict(alt, **{field: changed}))],
            alt["checked_at"],
        )


@pytest.mark.parametrize(
    "kind,header,title,meta,extra",
    [
        (
            "RESEARCHGATE",
            "Fri, 18 Sep 2026 02:14:42 GMT",
            "Daniel FRIEDMAN | Stanford University",
            '<meta name="twitter:title" content="Daniel Ari Friedman">',
            '<a href="https://orcid.org/0000-0001-6232-9096">ORCID</a>',
        ),
        (
            "PHILPEOPLE",
            "Sat, 13 Sep 2025 01:48:17 GMT",
            "Daniel Friedman (Stanford University) - PhilPeople",
            "",
            "",
        ),
    ],
)
def test_archive_checks_canonical_profile_and_capture_header(
    monkeypatch, kind, header, title, meta, extra
):
    from urllib.error import HTTPError

    from docxology_tools import supplemental_profiles as profiles

    route = getattr(profiles, kind)

    class ArchiveResponse(Response):
        headers = {"Memento-Datetime": header}

        def geturl(self):
            return route.url

    body = (
        f"<head><title>{title}</title>"
        f'<link rel="canonical" href="{route.url}">{meta}</head>'
        f"<body>{extra}</body>"
    ).encode()

    def open_url(request, *, timeout):
        if request.full_url == route.original_url:
            raise HTTPError(route.original_url, 403, "Forbidden", {}, None)
        return ArchiveResponse(200, body)

    monkeypatch.setattr(inventory.urllib.request, "urlopen", open_url)
    section = inventory.supplemental_profile(route)
    assert (
        section["ok"] is False and section["status"] == 403 and section["items"] == []
    )
    assert section["alternative"]["ok"] is True
    assert section["alternative"]["capture_date"] == route.capture_date
    assert section["alternative"]["evidence"]["title"] == title
    assert not profiles.supplemental_alternative_body_error(route.url, body)
    assert profiles.supplemental_alternative_body_error(
        route.url, body.replace(route.url.encode(), b"https://example.org/profile")
    )
    ArchiveResponse.headers = {"Memento-Datetime": "Fri, 18 Sep 2020 02:14:42 GMT"}
    bad = inventory.supplemental_profile(route)
    assert bad["alternative"]["ok"] is False and "date" in bad["alternative"]["error"]


def test_semantic_scholar_retains_distinct_qualified_candidates_without_metrics():
    from docxology_tools import supplemental_profiles as profiles

    route = profiles.SEMANTIC_SCHOLAR
    candidates = [
        {
            "authorId": str(identity),
            "name": "D. Friedman",
            "url": f"https://www.semanticscholar.org/author/{identity}",
            "externalIds": {"DBLP": ["Daniel Ari Friedman"]},
            "paperCount": 500,
        }
        for identity in (123, 456)
    ]
    payload = {"offset": 0, "total": 2, "data": candidates}
    body = json.dumps(payload).encode()
    assert not profiles.supplemental_alternative_body_error(route.url, body)
    content = profiles.supplemental_evidence(route, body)
    assert route.coverage == "context"
    assert [a["id"] for a in content["candidates"]] == ["123", "456"]
    assert all(
        set(row) == {"id", "name", "url", "dblp_name"} for row in content["candidates"]
    )
    for changed in [
        {**payload, "data": [candidates[0]] * 2},
        {
            **payload,
            "data": [
                dict(row, externalIds={"DBLP": ["Wrong name"]}) for row in candidates
            ],
        },
        {**payload, "total": False},
        {**payload, "offset": 1},
    ]:
        assert profiles.supplemental_alternative_body_error(
            route.url, json.dumps(changed).encode()
        )
    assert profiles.supplemental_alternative_body_error(
        route.url, b"<title>Just a moment</title>"
    )
    assert not profiles.supplemental_alternative_body_error(
        "https://example.org/", b"other"
    )


def test_supplemental_original_requires_profile_contents():
    from docxology_tools import supplemental_profiles as profiles

    route = profiles.DBLP
    assert profiles.supplemental_profile_html_error(
        route.original_url, b"<title>dblp: Daniel Ari Friedman</title>"
    )
    body = (
        "<title>dblp: Daniel Ari Friedman</title>"
        f'<link href="{route.original_url}" rel="canonical">'
    ).encode()
    assert not profiles.supplemental_profile_html_error(route.original_url, body)
    query = profiles.SEMANTIC_SCHOLAR.original_url
    assert profiles.supplemental_profile_html_error(
        query, b"<title>Semantic Scholar</title><main>Daniel Ari Friedman</main>"
    )
    metadata_only = b'<title>Semantic Scholar</title><p>Daniel Ari Friedman</p><a href="/author/123">Another Name</a>'
    assert profiles.supplemental_profile_html_error(query, metadata_only)
    body = b'<title>Semantic Scholar</title><a href="/author/123">Daniel Ari Friedman</a>'
    assert not profiles.supplemental_profile_html_error(query, body)
