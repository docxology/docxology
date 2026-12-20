"""Validate access evidence for supplemental research profiles."""

from __future__ import annotations

import datetime as dt
import json
import re
from dataclasses import dataclass
from html.parser import HTMLParser
from typing import Any
from xml.etree import ElementTree

_AUTHOR = "Daniel Ari Friedman"
_DBLP_PID = "346/2173"
_ORCID = "0000-0001-6232-9096"
_SEMANTIC_AUTHOR_PREFIX = "https://www.semanticscholar.org/author/"
_CHALLENGE_TITLE = re.compile(
    r"checking your browser|just a moment|access denied|security verification|"
    r"verify you are human|captcha|making sure you(?:'re| are) not a bot|"
    r"client challenge|sign in|log in",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class SupplementalRoute:
    label: str
    original_url: str
    url: str
    coverage: str
    mode: str
    capture_date: str | None = None


DBLP = SupplementalRoute(
    "DBLP author profile",
    f"https://dblp.org/pid/{_DBLP_PID}.html",
    f"https://api.dblp.org/v1/pid/{_DBLP_PID}.xml",
    "record",
    "live-api",
)
_RESEARCHGATE = "https://www.researchgate.net/profile/Daniel-Friedman-2"
RESEARCHGATE = SupplementalRoute(
    "ResearchGate profile",
    _RESEARCHGATE,
    f"https://web.archive.org/web/20260918021442/{_RESEARCHGATE}",
    "record",
    "dated-archive",
    "2026-09-18",
)
_PHILPEOPLE = "https://philpeople.org/profiles/daniel-ari-friedman"
PHILPEOPLE = SupplementalRoute(
    "PhilPeople profile",
    _PHILPEOPLE,
    f"https://web.archive.org/web/20250913014817/{_PHILPEOPLE}",
    "record",
    "dated-archive",
    "2025-09-13",
)
SEMANTIC_SCHOLAR = SupplementalRoute(
    "Semantic Scholar exact-name search",
    "https://www.semanticscholar.org/search?q=%22Daniel%20Ari%20Friedman%22&sort=relevance",
    "https://api.semanticscholar.org/graph/v1/author/search"
    "?query=Daniel%20Ari%20Friedman&limit=10&fields=name,externalIds,url",
    "context",
    "live-api",
)
_ROUTES = (DBLP, RESEARCHGATE, PHILPEOPLE, SEMANTIC_SCHOLAR)
_BY_ORIGINAL = {route.original_url: route for route in _ROUTES}
_BY_ALTERNATIVE = {route.url: route for route in _ROUTES}
SUPPLEMENTAL_PROFILE_URLS = frozenset(_BY_ORIGINAL)


def supplemental_route(original_url: str) -> SupplementalRoute | None:
    return _BY_ORIGINAL.get(original_url)


class _ProfileHead(HTMLParser):
    _INERT_TAGS = frozenset({"template", "svg", "math", "noscript"})

    def __init__(self, text: str, *, explicit_head: bool = False) -> None:
        super().__init__()
        self.in_head = not explicit_head
        self.head_finished = False
        self.inert_depth = 0
        self.in_title = False
        self.seen_title = False
        self.title_parts: list[str] = []
        self.canonicals: set[str] = set()
        self.meta: dict[str, str] = {}
        self.feed(text)

    @property
    def title(self) -> str:
        return " ".join("".join(self.title_parts).split())

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if self.head_finished:
            return
        if tag in self._INERT_TAGS:
            self.inert_depth += 1
        if self.inert_depth:
            return
        if tag == "head":
            self.in_head = True
        if tag == "body":
            self.head_finished = True
            return
        if not self.in_head:
            return
        self.in_title = tag == "title" and not self.seen_title
        self.seen_title |= tag == "title"
        attributes = dict(attrs)
        if tag == "link" and attributes.get("rel") == "canonical":
            self.canonicals.add(attributes.get("href") or "")
        if tag == "meta":
            key = attributes.get("name") or attributes.get("property")
            if key:
                self.meta[key] = attributes.get("content") or ""

    def handle_endtag(self, tag: str) -> None:
        if self.inert_depth:
            if tag in self._INERT_TAGS:
                self.inert_depth -= 1
            return
        if tag == "head":
            self.head_finished = True
        if tag == "title":
            self.in_title = False

    def handle_data(self, data: str) -> None:
        if self.in_title and not self.inert_depth and not self.head_finished:
            self.title_parts.append(data)


def _has_profile_title(head: _ProfileHead, route: SupplementalRoute) -> bool:
    title = head.title.casefold()
    if not title or _CHALLENGE_TITLE.search(title):
        return False
    if route == DBLP:
        return "dblp" in title and _AUTHOR.casefold() in title
    if route == RESEARCHGATE:
        return "daniel friedman" in title and head.meta.get("twitter:title") == _AUTHOR
    if route == PHILPEOPLE:
        return "daniel friedman" in title and "philpeople" in title
    return "semantic scholar" in title


def linkedin_profile_html_error(body: bytes) -> str:
    """Check the parsed title of the reviewed LinkedIn profile."""
    title = _ProfileHead(body.decode("utf-8", errors="replace"), explicit_head=True).title
    if re.fullmatch(r"Daniel(?:\s+Ari)?\s+Friedman\b.*\bLinkedIn", title, re.I):
        return ""
    return "Missing expected LinkedIn profile title"


def supplemental_profile_html_error(url: str, body: bytes) -> str:
    """Check known profile pages and distinguish incomplete browser responses."""
    route = _BY_ORIGINAL.get(url)
    if route is None:
        return ""
    text = body.decode("utf-8", errors="replace")
    head = _ProfileHead(text)
    if not _has_profile_title(head, route):
        return "Missing expected profile or search title"
    if route == SEMANTIC_SCHOLAR:
        author_link = re.search(
            r'<a\b[^>]*\bhref=["\'](?:https://www\.semanticscholar\.org)?/author/[^"\']+["\'][^>]*>\s*'
            + re.escape(_AUTHOR) + r"\s*</a>",
            text,
            re.IGNORECASE,
        )
        if not author_link:
            return "Missing populated Semantic Scholar results for the name"
    elif route.original_url not in head.canonicals:
        return "Missing exact profile canonical URL"
    return ""


def _dblp_evidence(body: bytes) -> dict[str, Any]:
    root = ElementTree.fromstring(body)
    author = root.find("./person/author")
    if (
        root.tag != "dblpperson"
        or root.get("pid") != _DBLP_PID
        or root.get("name") != _AUTHOR
        or author is None
        or author.get("pid") != _DBLP_PID
        or author.text != _AUTHOR
    ):
        raise ValueError(
            "DBLP XML profile owner does not match the requested PID and name"
        )
    return {"pid": _DBLP_PID, "name": _AUTHOR}


def _archive_evidence(body: bytes, route: SupplementalRoute) -> dict[str, Any]:
    text = body.decode("utf-8", errors="replace")
    head = _ProfileHead(text)
    if not _has_profile_title(head, route) or not head.canonicals.intersection(
        {route.original_url, route.url}
    ):
        raise ValueError("Archived profile identity or canonical URL does not match")
    if route == RESEARCHGATE and _ORCID not in text:
        raise ValueError("Archived ResearchGate profile lacks the expected ORCID")
    return {"title": head.title}


def _is_candidate(row: object) -> bool:
    if not isinstance(row, dict):
        return False
    author_id = row.get("authorId")
    names = row.get("externalIds")
    dblp = names.get("DBLP") if isinstance(names, dict) else None
    return (
        isinstance(author_id, str)
        and author_id.isascii()
        and author_id.isdecimal()
        and row.get("url") == f"{_SEMANTIC_AUTHOR_PREFIX}{author_id}"
        and isinstance(row.get("name"), str)
        and bool(row["name"].strip())
        and isinstance(dblp, list)
        and _AUTHOR in dblp
    )


def _semantic_evidence(body: bytes) -> dict[str, Any]:
    payload = json.loads(body)
    if not isinstance(payload, dict):
        raise ValueError("Semantic Scholar author search response is not an object")
    rows = payload.get("data")
    total = payload.get("total")
    if (
        type(total) is not int
        or total < 1
        or type(payload.get("offset")) is not int
        or payload.get("offset") != 0
        or not isinstance(rows, list)
        or len(rows) != min(10, total)
    ):
        raise ValueError("Missing first page of Semantic Scholar author candidates")
    candidates = [
        {
            "id": row["authorId"],
            "name": row["name"],
            "url": row["url"],
            "dblp_name": _AUTHOR,
        }
        for row in rows
        if _is_candidate(row)
    ]
    if not candidates or len({row["id"] for row in candidates}) != len(candidates):
        raise ValueError(
            "Missing distinct Semantic Scholar candidates for the exact DBLP name"
        )
    return {
        "query": _AUTHOR,
        "candidates": candidates,
    }


def supplemental_evidence(route: SupplementalRoute, body: bytes) -> dict[str, Any]:
    """Verify bounded content and retain only the observed identity markers."""
    if route == DBLP:
        return _dblp_evidence(body)
    if route == SEMANTIC_SCHOLAR:
        return _semantic_evidence(body)
    return _archive_evidence(body, route)


def supplemental_alternative_body_error(url: str, body: bytes) -> str:
    """Validate a known alternative when checking a reader's access route."""
    route = _BY_ALTERNATIVE.get(url)
    if route is not None:
        try:
            supplemental_evidence(route, body)
        except (ValueError, TypeError, ElementTree.ParseError, LookupError) as exc:
            return f"Invalid supplemental profile evidence: {exc}"
    return ""


def _valid_observation_time(
    value: object, limit: str, capture_date: str | None
) -> bool:
    if not isinstance(value, str):
        return False
    try:
        observed = dt.datetime.fromisoformat(value)
        reported = dt.datetime.fromisoformat(limit)
        return (
            observed.tzinfo is not None
            and reported.tzinfo is not None
            and observed <= reported
            and (capture_date is None or observed.date().isoformat() >= capture_date)
        )
    except TypeError, ValueError:
        return False


def _valid_evidence(route: SupplementalRoute, evidence: object) -> bool:
    if not isinstance(evidence, dict):
        return False
    if route == DBLP:
        return evidence == {"pid": _DBLP_PID, "name": _AUTHOR}
    if route == SEMANTIC_SCHOLAR:
        candidates = evidence.get("candidates")
        return (
            evidence.get("query") == _AUTHOR
            and isinstance(candidates, list)
            and 1 <= len(candidates) <= 10
            and all(
                isinstance(row, dict)
                and _is_candidate(
                    {
                        "authorId": row.get("id"),
                        "name": row.get("name"),
                        "url": row.get("url"),
                        "externalIds": {"DBLP": [row.get("dblp_name")]},
                    }
                )
                for row in candidates
            )
            and len({row["id"] for row in candidates}) == len(candidates)
        )
    title = evidence.get("title")
    if not isinstance(title, str) or _CHALLENGE_TITLE.search(title):
        return False
    return "daniel friedman" in title.casefold() and (
        route == RESEARCHGATE or "philpeople" in title.casefold()
    )


def supplemental_section_errors(
    sections: list[dict[str, Any]], generated_at: str
) -> list[str]:
    """Check typed supplemental observations without making network requests."""
    errors = []
    for section in sections:
        if "alternative" not in section:
            continue
        original = section.get("url")
        route = _BY_ORIGINAL.get(original) if isinstance(original, str) else None
        alternative = section["alternative"]
        status = alternative.get("status") if isinstance(alternative, dict) else None
        if (
            route is None
            or section.get("label") != route.label
            or section.get("ok") is not False
            or section.get("items") != []
            or not isinstance(section.get("error"), str)
            or not isinstance(alternative, dict)
            or alternative.get("coverage") != route.coverage
            or alternative.get("mode") != route.mode
            or alternative.get("url") != route.url
            or alternative.get("capture_date") != route.capture_date
            or not _valid_observation_time(
                alternative.get("checked_at"), generated_at, route.capture_date
            )
            or type(status) is not int
            or (status != 0 and not 100 <= status <= 599)
        ):
            errors.append(
                f"Invalid supplemental observation for {section.get('label')!r}"
            )
            continue
        if alternative.get("ok") is True:
            valid = (
                status == 200
                and alternative.get("final_url") == route.url
                and "error" not in alternative
                and _valid_evidence(route, alternative.get("evidence"))
            )
        else:
            valid = (
                alternative.get("ok") is False
                and isinstance(alternative.get("error"), str)
                and bool(alternative["error"])
                and "evidence" not in alternative
            )
        if not valid:
            errors.append(f"Invalid supplemental evidence for {route.label!r}")
    return errors
