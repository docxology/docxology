"""Live Europe PMC author search and the separate historical reader link."""

from __future__ import annotations

import json
import urllib.parse
import urllib.request
from collections.abc import Callable, Iterable
from datetime import datetime
from pathlib import Path
from typing import Any

LABEL = "Europe PMC exact author records"
QUERY = 'AUTH:"Daniel Ari Friedman"'
SEARCH = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
BROWSER_SEARCH = "https://europepmc.org/search?query=AUTH:%22Daniel%20Ari%20Friedman%22"
READER_PAGE_SIZE = 10
READER_SEARCH = SEARCH + "?" + urllib.parse.urlencode(
    {'query': QUERY, 'format': 'json', 'pageSize': READER_PAGE_SIZE},
    quote_via=urllib.parse.quote,
)
# Public reader fallback only. Never feed this inventory into a freshness check.
ARCHIVE = (
    "https://raw.githubusercontent.com/docxology/docxology/"
    "fded1dd445e8ea6541719276506d5f4f3f319084/reports/public_source_inventory_2026-12-16.json"
)
ARCHIVE_SHA256 = "ee50abf0d934f3b0246b068eee0f274a66b545c7bdd41d8d9764932cce2a4166"


def _params(page_size: int) -> str:
    return urllib.parse.urlencode(
        {"query": QUERY, "format": "json", "pageSize": page_size}
    )


def last_inventory(paths: Iterable[Path], checked: str) -> tuple[int, str]:
    """Use a verified, newest-first source inventory for display only.

    A failed refresh can overwrite the successful report from the same day.
    The immutable report above preserves the 10 results observed at 19:29 UTC.
    Do not redate forced or same-day cache reuse as a new observation.
    """
    archived = (10, "2026-12-16")
    for path in paths:
        payload = json.loads(path.read_text(encoding="utf-8"))
        if payload.get("anchors"):
            continue
        observed = datetime.fromisoformat(payload["generated_at"]).date().isoformat()
        if observed < archived[1]:
            break
        if observed > checked:
            continue
        sections = [s for s in payload["sections"] if s["label"] == LABEL]
        if len(sections) != 1 or sections[0].get("ok") is not True:
            continue
        section = sections[0]
        items = section.get("items")
        count = payload.get("counts", {}).get(LABEL)
        if (
            section.get("url") != f"{SEARCH}?{_params(100)}"
            or not isinstance(items, list)
            or type(count) is not int
            or len(items) != count
            or any(
                not isinstance(row, dict) or not row.get("title") or not row.get("source")
                for row in items
            )
        ):
            raise ValueError("Invalid Europe PMC inventory")
        return len(items), observed
    if archived[1] > checked:
        raise ValueError("Europe PMC inventory postdates the failed refresh")
    return archived


def _results(data: dict, page_size: int) -> tuple[int, list[dict]]:
    """Validate the echoed query and reject both soft errors and partial pages."""
    if not isinstance(data, dict) or "errCode" in data:
        raise ValueError("Europe PMC returned an error response")
    request = data.get("request")
    if not isinstance(request, dict) or request.get("queryString") != QUERY:
        raise ValueError("Europe PMC author query mismatch")
    total = data.get("hitCount")
    if type(total) is not int or total < 0:
        raise ValueError("Invalid Europe PMC hit count")
    results = data.get("resultList")
    rows = results.get("result") if isinstance(results, dict) else None
    if not isinstance(rows, list) or len(rows) != min(total, page_size):
        raise ValueError("Incomplete Europe PMC result page")
    seen = set()
    for row in rows:
        if not isinstance(row, dict) or not all(
            isinstance(row.get(key), str) and row[key].strip()
            for key in ("id", "source", "title")
        ):
            raise ValueError("Incomplete Europe PMC record")
        identity = (row["source"], row["id"])
        if identity in seen:
            raise ValueError("Duplicate Europe PMC record")
        seen.add(identity)
    return total, rows


def validate_reader_response(body: bytes) -> None:
    """Require the live reader URL's author query and a complete result page."""
    _results(json.loads(body), READER_PAGE_SIZE)


def author_search(fetch_json: Callable, *, inventory: bool = False) -> dict[str, Any]:
    """Both reports use the same bounded live requests, query and validation."""
    page_size = 100 if inventory else 1
    params = _params(page_size)
    url = f"{SEARCH}?{params}"
    check: dict[str, Any] = {"label": LABEL, "url": url, "ok": False}

    def post(
        request: urllib.request.Request, error: Exception
    ) -> urllib.request.Request:
        # Same author, provider and response format on EBI's form endpoint.
        check["fallback"] = {
            "method": "POST",
            "url": SEARCH + "POST",
            "form": params,
            "get_error": f"{type(error).__name__}: {error}",
        }
        return urllib.request.Request(
            SEARCH + "POST", data=params.encode("ascii"), headers=request.headers
        )

    try:
        total, rows = _results(fetch_json(url, final_retry=post), page_size)
        if inventory:
            if total != len(rows):
                raise ValueError("Europe PMC inventory exceeds the requested page")
            check["items"] = [
                {
                    "title": item["title"],
                    "journal": item.get("journalTitle", ""),
                    "year": item.get("pubYear", ""),
                    "doi": item.get("doi", ""),
                    "pmid": item.get("pmid", ""),
                    "source": item["source"],
                }
                for item in rows
            ]
        else:
            check["result"] = {"hit_count": total}
        check["ok"] = True
    except Exception as exc:  # The report retains failed live observations.
        check["error"] = f"{type(exc).__name__}: {exc}"
        if inventory:
            check["items"] = []
    return check
