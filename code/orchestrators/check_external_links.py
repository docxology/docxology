#!/usr/bin/env python3
"""Check a scoped set of external links and write a cached report.

The default scope is every root-level public HTML page plus site-critical hubs,
not every paper folder or art metadata file. That keeps the report useful
without hammering external services with thousands of archive links.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import time
import tempfile
import sys
import urllib.error
import urllib.request
from xml.etree import ElementTree
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import unquote, urlparse

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import docxology_tools  # noqa: E402,F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)

REPO_ROOT = Path(__file__).resolve().parents[2]

from docxology_tools import europe_pmc  # noqa: E402
from docxology_tools.generated_outputs import (  # noqa: E402
    read_generated_output_text,
)
from docxology_tools.supplemental_profiles import (  # noqa: E402
    SUPPLEMENTAL_PROFILE_URLS,
    linkedin_profile_html_error,
    supplemental_alternative_body_error,
    supplemental_profile_html_error,
    supplemental_route,
)
from docxology_tools.report_paths import (  # noqa: E402
    dated_report_path,
    generated_timestamp,
    latest_report,
    source_commit,
    source_worktree_state,
)

LINKEDIN_PROFILE = "https://www.linkedin.com/in/danielarifriedman"
_LINKEDIN_PROFILE_URLS = frozenset({
    LINKEDIN_PROFILE, "https://linkedin.com/in/danielarifriedman",
})
PHILPEOPLE_PUBLICATIONS = "https://philpeople.org/profiles/daniel-ari-friedman/publications"
PHILPEOPLE_SNAPSHOT_PATH = "pages/philpeople-publications-2026-12-20.html"
PHILPEOPLE_SNAPSHOT_URL = "https://danielarifriedman.com/" + PHILPEOPLE_SNAPSHOT_PATH
PHILPEOPLE_SNAPSHOT_SHA256 = "8ce1c04349db0897d7b19c78d4d3a49f7812901c56ab29d0c549c1af4942f4f7"

_REVIEWED_EXTERNAL_RECORDS = {
    "https://medium.com/@curiocards/daniel-friedman-decentralized-beauty-nft-art-and-ants-7dc664b72534": "https://paragraph.com/@curio-dao/jfCSK9ivdbXSw3jqaQqW",
    "https://troncale.sched.com/": "https://web.archive.org/web/20251007094325/https://troncale.sched.com/print",
}
_REVIEWED_ACCESS_MARKERS = {
    "https://paragraph.com/@curio-dao/jfCSK9ivdbXSw3jqaQqW": (
        b'id="post-title"',
        b"Daniel Friedman: Drawing Decentralized Beauty From Biology",
        b"2022-08-21",
        b"A form for success",
        b"Decentralized Science",
    ),
    "https://web.archive.org/web/20251007094325/https://troncale.sched.com/print": (
        b"Celebrating Dr. Len Troncale: Print Schedule",
        b"2025-09-17",
        b"Active Inference and Systems Process",
        b"Daniel Ari Friedman",
        b'id="c091ab33fb97fc9fd0419b1fa329c7b7"',
    ),
}

OUT = dated_report_path("external_links", "json")

EXTRA_SCAN_FILES = [
    "index.html",
    "publications.html",
    "questions.html",
    "software.html",
    "domains.html",
    "discovery.html",
    "cite-verify.html",
    "evidence.html",
    "search.html",
    "catalog.html",
    "updates.html",
    "README.md",
    "AGENT_START.md",
    "llms.txt",
    "humans.txt",
    "CITATION.cff",
    "codemeta.json",
    "pages/README.md",
    "pages/LINKS.md",
    "pages/DISCOVERY.md",
    "pages/CITE_VERIFY.md",
    "pages/EVIDENCE.md",
    "pages/DOMAINS.md",
    "pages/PROFILE.md",
    "pages/SOFTWARE.md",
    "pages/BIBLIOGRAPHY.md",
]

URL_RE = re.compile(r"https?://[^\s\]\"'<>)]+")
IGNORE_HOSTS = {
    "danielarifriedman.com",
    "fonts.googleapis.com",
    "fonts.gstatic.com",
    "github-contributor-stats.vercel.app",
    "github-readme-stats.vercel.app",
    "img.shields.io",
    "localhost",
    "nirzak-streak-stats.vercel.app",
    "127.0.0.1",
    "visitcount.itsvg.in",
}
IGNORE_PREFIXES = (
    "https://github.com/docxology/docxology/blob/main/",
    # Footer build-stamp permalinks. Every regeneration rewrites the stamp,
    # so keeping these in the cached coverage contract made the gate fail on
    # the commit after each refresh — the report was always "missing" the
    # new SHA and carrying three "unexpected" old ones. They are also
    # unverifiable before the commit is pushed. Same forgiveness the page
    # generators already apply to the stamp itself
    # (build_stamp.reuse_on_disk_stamp) and build_sitemap applies to lastmod.
    "https://github.com/docxology/docxology/commit/",
)


DOI_HOSTS = frozenset({"doi.org", "dx.doi.org", "www.doi.org"})
HANDLE_API = "https://doi.org/api/handles/"
HANDLE_RETRIES = 2
RETRY_AFTER_CAP_SECONDS = 30.0
REGISTRY_CHECKED_STATUSES = frozenset({403, 429})

# transport(url, timeout) -> (http_status, headers, body_text); status 0 means
# the transport could not reach the registry.
HandleTransport = Callable[[str, int], "tuple[int, dict[str, str], str]"]


def doi_from_url(url: str) -> str | None:
    """Return the DOI named by a doi.org URL, or None for any other URL."""
    parsed = urlparse(url)
    if parsed.netloc.lower() not in DOI_HOSTS:
        return None
    doi = unquote(parsed.path.lstrip("/"))
    return doi if doi.startswith("10.") and "/" in doi else None


def handle_transport(url: str, timeout: int) -> tuple[int, dict[str, str], str]:
    """Fetch one handle-API URL with urllib; never raises."""
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "docxology-link-check/1.0 (+https://danielarifriedman.com/)",
            "Accept": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = response.read(1_000_000).decode("utf-8", errors="replace")
            return response.status, dict(response.headers.items()), body
    except urllib.error.HTTPError as exc:
        body = exc.read(1_000_000).decode("utf-8", errors="replace")
        return exc.code, dict(exc.headers.items()), body
    except Exception:
        return 0, {}, ""


def retry_after_seconds(headers: dict[str, str]) -> float:
    """Parse a numeric Retry-After header, bounded; 0 when absent or invalid."""
    for key, value in headers.items():
        if key.lower() == "retry-after":
            try:
                return max(0.0, min(float(value), RETRY_AFTER_CAP_SECONDS))
            except ValueError:
                return 0.0
    return 0.0


def lookup_doi_handle(
    doi: str,
    timeout: int,
    *,
    transport: HandleTransport = handle_transport,
    sleep: Callable[[float], None] = time.sleep,
) -> str:
    """Resolve a DOI through the doi.org handle API.

    Returns ``"registered"`` only for HTTP 200 with handle ``responseCode`` 1,
    ``"not-found"`` for an authoritative miss (HTTP 404, or responseCode 100),
    and ``"unavailable"`` for anything else. A 429 or 5xx is retried a bounded
    number of times, honoring Retry-After.
    """
    for attempt in range(HANDLE_RETRIES + 1):
        status, headers, body = transport(HANDLE_API + doi, timeout)
        if status == 404:
            return "not-found"
        if status == 200:
            try:
                code = json.loads(body).get("responseCode")
            except (ValueError, AttributeError):
                return "unavailable"
            if code == 1:
                return "registered"
            return "not-found" if code == 100 else "unavailable"
        if (status == 429 or status >= 500) and attempt < HANDLE_RETRIES:
            sleep(retry_after_seconds(headers) or float(2**attempt))
            continue
        return "unavailable"
    return "unavailable"


def apply_registry_check(
    result: dict,
    timeout: int,
    *,
    transport: HandleTransport = handle_transport,
    sleep: Callable[[float], None] = time.sleep,
) -> dict:
    """Annotate a 403/429 doi.org row with the registry lookup outcome.

    The row's ``ok`` and ``status`` are never changed: a registry lookup shows
    that a DOI exists, not that the landing page answered.
    """
    if result.get("ok") or int(result.get("status") or 0) not in REGISTRY_CHECKED_STATUSES:
        return result
    doi = doi_from_url(result["url"])
    if doi is None:
        return result
    result["registry_status"] = lookup_doi_handle(
        doi, timeout, transport=transport, sleep=sleep
    )
    return result


def clean_url(url: str) -> str:
    return url.rstrip(".,;`\\\t\n\r")


def scan_files(repo_root: Path = REPO_ROOT) -> list[str]:
    """Return the bounded scan contract, including every root HTML route."""
    root_html = [path.name for path in repo_root.glob("*.html") if path.is_file()]
    return sorted(set(EXTRA_SCAN_FILES) | set(root_html))


def is_csp_source_expression(text: str, position: int) -> bool:
    """Return whether a URL token belongs to a CSP meta-policy expression.

    CSP source expressions are not navigable links. In particular,
    ``https://www.youtube-nocookie.com`` is a valid ``frame-src`` origin while
    the host root intentionally returns 404; actual video embeds retain their
    explicit ``/embed/<id>`` paths and are covered by browser QA.
    """
    tag_start = text.rfind("<meta", 0, position)
    if tag_start < 0:
        return False
    tag_end = text.find(">", tag_start)
    if tag_end < position:
        return False
    return "content-security-policy" in text[tag_start : tag_end + 1].lower()


# Only decode the HTML spelling of an ampersand. A general entity decoder
# can change valid query parameter names such as "&notin=...".
_HTML_AMPERSAND = re.compile(r"&(?:amp|AMP|#0*38|#[xX]0*26);")


def _in_raw_text(text: str, position: int) -> bool:
    """Script and style bodies retain literal ampersands. Their attributes do not."""
    prefix = text[:position].lower()
    for tag in ("script", "style"):
        start = prefix.rfind(f"<{tag}")
        if start > prefix.rfind(f"</{tag}") and prefix.find(">", start) != -1:
            return True
    return False


def collect_urls_from_text(text: str, *, html_source: bool = False) -> list[str]:
    """Collect scoped, navigable external URLs from one source document."""
    urls: list[str] = []
    for match in URL_RE.finditer(text):
        if is_csp_source_expression(text, match.start()):
            continue
        token = match.group(0)
        if html_source and _HTML_AMPERSAND.search(token) and not _in_raw_text(text, match.start()):
            token = _HTML_AMPERSAND.sub("&", token)
        url = clean_url(token)
        if any(url.startswith(prefix) for prefix in IGNORE_PREFIXES):
            continue
        host = urlparse(url).netloc.lower()
        if host in IGNORE_HOSTS:
            continue
        urls.append(url)
    return urls


def collect_urls(repo_root: Path | None = None) -> dict[str, list[str]]:
    repo_root = REPO_ROOT if repo_root is None else repo_root
    found: dict[str, list[str]] = {}
    for rel in scan_files(repo_root):
        path = repo_root / rel
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for url in collect_urls_from_text(text, html_source=path.suffix == ".html"):
            found.setdefault(url, []).append(rel)
    return found


def access_source(url: str) -> str:
    """Map the two spellings of the known LinkedIn profile to one directory row."""
    return LINKEDIN_PROFILE if url.rstrip("/") in _LINKEDIN_PROFILE_URLS else url


def access_anchor(original_url: str) -> str:
    """Stable fragment for the access row belonging to an original URL."""
    return "access-" + hashlib.sha256(access_source(original_url).encode("utf-8")).hexdigest()[:12]


def access_rows(repo_root: Path) -> dict[str, dict[str, str]]:
    """Read the reader-facing table. Keep the URLs in the ordinary scan scope."""
    path = repo_root / "pages/LINKS.md"
    if not path.exists():
        return {}
    _, _, section = path.read_text(encoding="utf-8").partition("\n## Access alternatives\n")
    options = {}
    for line in section.split("\n## ", 1)[0].splitlines():
        if not line.startswith("|") or line.startswith(("| Original source ", "| --- ")):
            continue
        match = re.fullmatch(
            r"\| \[([^]]+)\]\((https://[^\s)]+)\) \| \[([^]]+)\]\((https://[^\s)]+)\)"
            r" \| (Record|Context) \| ([^|]+) \|", line
        )
        if not match:
            raise ValueError(f"Invalid access alternative: {line}")
        title, original, label, url, kind, note = match.groups()
        if original != access_source(original):
            raise ValueError(f"Use the canonical LinkedIn profile in the access directory: {original}")
        if original in options or original == access_source(url):
            raise ValueError(f"Duplicate or circular access alternative: {original}")
        doi = doi_from_url(original)
        if doi and (kind != "Record" or url != f"https://api.crossref.org/works/{doi}"):
            raise ValueError(f"Mismatched DOI metadata link: {original}")
        orcid = re.fullmatch(r"https://orcid.org/([\dX-]{19})", original)
        if orcid and (kind != "Record" or url != f"https://pub.orcid.org/v3.0/{orcid[1]}"):
            raise ValueError(f"Mismatched ORCID public record: {original}")
        europe_route = {
            europe_pmc.BROWSER_SEARCH: europe_pmc.READER_SEARCH,
            europe_pmc.READER_SEARCH: europe_pmc.ARCHIVE,
        }.get(original)
        if europe_route and (url != europe_route or kind != "Record"):
            raise ValueError(f"Mismatched Europe PMC alternative: {original}")
        reviewed = (
            PHILPEOPLE_SNAPSHOT_URL
            if original == PHILPEOPLE_PUBLICATIONS
            else _REVIEWED_EXTERNAL_RECORDS.get(original)
        )
        if reviewed and (url != reviewed or kind != "Record"):
            raise ValueError(f"Mismatched reviewed access record: {original}")
        supplemental = supplemental_route(original)
        if supplemental and (url, kind.lower()) != (supplemental.url, supplemental.coverage):
            raise ValueError(f"Mismatched supplemental profile alternative: {original}")
        options[original] = {
            "url": url, "label": label, "coverage": kind.lower(),
            "title": title, "note": note,
        }
    return options


def access_options(repo_root: Path) -> dict[str, dict[str, str]]:
    """Only the routing fields belong in the machine-readable triage."""
    return {
        url: {key: row[key] for key in ("url", "label", "coverage")}
        for url, row in access_rows(repo_root).items()
    }


def philpeople_snapshot_digest(repo_root: Path) -> str | None:
    """Check the bytes of the site-owned, dated PhilPeople publication list."""
    try:
        content = read_generated_output_text(
            repo_root, repo_root / PHILPEOPLE_SNAPSHOT_PATH, newline="", max_bytes=32_768
        )
    except (OSError, ValueError):
        return None
    if content is not None and hashlib.sha256(content.encode("utf-8")).hexdigest() == PHILPEOPLE_SNAPSHOT_SHA256:
        return PHILPEOPLE_SNAPSHOT_SHA256
    return None


def access_body_error(url: str, body: bytes) -> str:
    """Reject soft blocks, wrong Crossref records and altered archived results."""
    if not body.strip():
        return "Empty access alternative"
    if re.search(
        rb"<title[^>]*>\s*(checking your browser|just a moment|access denied|"
        rb"sign in|log in|client challenge|attention required!|[^<]*security verification|"
        rb"verify you are human|captcha|recaptcha)",
        body[:131072], re.I,
    ):
        return "Access alternative returned a challenge or login page"
    if access_source(url) == LINKEDIN_PROFILE:
        return linkedin_profile_html_error(body)
    if url == europe_pmc.READER_SEARCH:
        try:
            europe_pmc.validate_reader_response(body)
        except ValueError as exc:
            return f"Invalid Europe PMC reader results: {exc}"
    if url == europe_pmc.ARCHIVE and hashlib.sha256(body).hexdigest() != europe_pmc.ARCHIVE_SHA256:
        return "Europe PMC dated inventory checksum mismatch"
    orcid = re.fullmatch(r"https://pub.orcid.org/v3.0/([\dX-]{19})", url)
    if orcid:
        # Match the record owner's identifier, never an identifier in a cited work.
        try:
            record = ElementTree.fromstring(body)
        except (ElementTree.ParseError, LookupError, ValueError):
            return "Invalid ORCID XML"
        ns = "{http://www.orcid.org/ns/common}"
        if (
            record.tag != "{http://www.orcid.org/ns/record}record"
            or record.get("path") != "/" + orcid[1]
            or record.findtext(f"{ns}orcid-identifier/{ns}path") != orcid[1]
        ):
            return "ORCID identifier mismatch"
    prefix = "https://api.crossref.org/works/"
    if url.startswith(prefix):
        try:
            doi = json.loads(body)["message"]["DOI"]
        except (KeyError, TypeError, ValueError):
            return "Missing Crossref record"
        if not isinstance(doi, str) or doi.lower() != url[len(prefix):].lower():
            return "Crossref DOI mismatch"
    if any(marker not in body for marker in _REVIEWED_ACCESS_MARKERS.get(url, ())):
        return "Reviewed access record content could not be confirmed"
    return supplemental_alternative_body_error(url, body)


def curl_probe(url: str, method: str, timeout: int, *, body_path: str = "/dev/null") -> dict:
    args = [
        "curl",
        "--location",
        "--max-redirs",
        "12",
        # Some digital editions redirect indefinitely without content negotiation.
        "--compressed",
        "--silent",
        "--show-error",
        "--output",
        body_path,
        "--max-time",
        str(timeout),
        "--user-agent",
        "docxology-link-check/1.0 (+https://danielarifriedman.com/)",
        "--write-out",
        "%{http_code}\t%{url_effective}",
    ]
    if method == "HEAD":
        args.append("--head")
    args.append(url)
    proc = subprocess.run(
        args, capture_output=True, text=True, timeout=timeout + 3, check=False
    )
    status_text, _, final_url = proc.stdout.partition("\t")
    status = int(status_text) if status_text.isdigit() else 0
    return {
        "url": url,
        # curl can return an intermediate 3xx on a redirect loop or a 200
        # after failing to transfer the response body.
        "ok": proc.returncode == 0 and 200 <= status < 400,
        "status": status,
        "method": method,
        "final_url": final_url.strip() or url,
        "error": proc.stderr.strip() if proc.returncode else "",
    }


def request_url(url: str, timeout: int, *, alternative: bool = False) -> dict:
    started = time.time()
    profile = url in SUPPLEMENTAL_PROFILE_URLS
    linkedin_profile = access_source(url) == LINKEDIN_PROFILE
    check_body = alternative or profile or linkedin_profile
    for method in (("GET",) if check_body else ("HEAD", "GET")):
        try:
            if check_body:
                with tempfile.NamedTemporaryFile() as body:
                    result = curl_probe(url, method, timeout, body_path=body.name)
                    if result["ok"]:
                        content = body.read(4_000_000)
                        result["access_error"] = (
                            supplemental_profile_html_error(url, content)
                            if profile else access_body_error(url, content)
                        )
                        if linkedin_profile and access_source(result["final_url"]) != LINKEDIN_PROFILE:
                            result["access_error"] = "LinkedIn profile redirected away from the reviewed URL"
                        if result["status"] != 200 or result["access_error"]:
                            result["ok"] = False
                            result["error"] = result["access_error"] or (
                                "Access route did not return a complete HTTP 200 response"
                            )
            else:
                result = curl_probe(url, method, timeout)
        except Exception as exc:
            result = {
                "url": url,
                "ok": False,
                "status": 0,
                "method": method,
                "final_url": url,
                "error": f"{type(exc).__name__}: {exc}",
            }
        result["elapsed_ms"] = int((time.time() - started) * 1000)
        if result["ok"] or method == "GET":
            return result
    raise AssertionError("unreachable")


def category(row: dict) -> str:
    host = urlparse(row["url"]).netloc.lower()
    status = int(row.get("status") or 0)
    if row.get("ok"):
        return "ok"
    registry = row.get("registry_status")
    if registry == "registered" and status in REGISTRY_CHECKED_STATUSES:
        return "verified-via-doi-registry"
    if registry == "not-found":
        return "needs-replacement"
    if status == 404:
        return "needs-replacement"
    if (
        status in {401, 402, 403, 429, 999}
        or (row["url"] in SUPPLEMENTAL_PROFILE_URLS and status == 202)
        or host in {
            "linkedin.com",
            "www.linkedin.com",
            "www.researchgate.net",
        }
    ):
        return "bot-protected-or-rate-limited"
    if status in {500, 502, 503, 504}:
        return "upstream-transient"
    if status == 0 and "timed out" in row.get("error", "").lower():
        return "timeout"
    if status == 0:
        return "connection-failure"
    return "review"


def build_report(
    timeout: int,
    workers: int,
    limit: int | None,
    *,
    url_sources: dict[str, list[str]] | None = None,
    request: Callable[[str, int], dict] | None = None,
    registry_transport: HandleTransport = handle_transport,
    registry_sleep: Callable[[float], None] = time.sleep,
) -> dict:
    """Build a link report from the normal scan or explicit dependencies.

    ``url_sources`` and ``request`` preserve the CLI defaults while allowing
    isolated callers to use local fixture inputs without replacing globals.
    ``registry_transport`` and ``registry_sleep`` do the same for the doi.org
    handle lookup applied to 403/429 DOI rows. Lookups run inside the same
    bounded worker pool as the link probes.
    """
    sources = collect_urls() if url_sources is None else url_sources
    alternatives = {v["url"] for v in access_options(REPO_ROOT).values()} if request is None else set()

    def probe(url: str, timeout_s: int) -> dict:
        return apply_registry_check(
            request(url, timeout_s) if request is not None else request_url(
                url, timeout_s, alternative=url in alternatives
            ),
            timeout_s,
            transport=registry_transport,
            sleep=registry_sleep,
        )

    urls = sorted(sources)
    if limit:
        urls = urls[:limit]
    results = []
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(probe, url, timeout): url for url in urls}
        for future in as_completed(futures):
            result = future.result()
            result["sources"] = sources[result["url"]]
            result["category"] = category(result)
            results.append(result)
    results.sort(key=lambda row: row["url"])
    return {
        "generated_at": generated_timestamp(),
        "source_commit": source_commit(),
        **source_worktree_state(),
        "scope": scan_files(),
        "note": "Network freshness report. HTTP 403/429 may indicate bot protection or rate limiting, not necessarily broken content. DOI rows with 403/429 carry a doi.org handle-registry lookup in registry_status.",
        "total_unique_urls": len(sources),
        "checked_urls": len(results),
        "unchecked_urls": len(sources) - len(results),
        "ok": sum(1 for row in results if row["ok"]),
        "warnings": sum(1 for row in results if not row["ok"]),
        "results": results,
    }


def cached_report_errors(
    payload: dict,
    *,
    url_sources: dict[str, list[str]] | None = None,
    scope: list[str] | None = None,
) -> list[str]:
    """Return deterministic drift errors for an existing full link report.

    A cached report is useful only when it covers the current bounded source
    contract. Checking merely for a nonempty result set can leave a newly added
    redirect, root page, or changed source link outside the release gate.
    """
    expected_sources = collect_urls() if url_sources is None else url_sources
    expected_scope = scan_files() if scope is None else scope
    errors: list[str] = []
    if payload.get("scope") != expected_scope:
        errors.append("scope does not match the current external-link contract")

    results = payload.get("results")
    if not isinstance(results, list) or not results:
        return errors + ["has no results"]
    by_url: dict[str, dict] = {}
    duplicate_urls: list[str] = []
    malformed_rows = 0
    for row in results:
        if not isinstance(row, dict) or not isinstance(row.get("url"), str):
            malformed_rows += 1
            continue
        url = row["url"]
        if url in by_url:
            duplicate_urls.append(url)
            continue
        by_url[url] = row
    if malformed_rows:
        errors.append("has malformed result rows")
    if duplicate_urls:
        errors.append(
            "has duplicate URL results: " + ", ".join(sorted(duplicate_urls)[:5])
        )

    expected_urls = set(expected_sources)
    observed_urls = set(by_url)
    missing = sorted(expected_urls - observed_urls)
    unexpected = sorted(observed_urls - expected_urls)
    if missing or unexpected:
        details: list[str] = []
        if missing:
            details.append("missing " + ", ".join(missing[:3]))
        if unexpected:
            details.append("unexpected " + ", ".join(unexpected[:3]))
        errors.append(
            "URL coverage does not match the current contract ("
            + "; ".join(details)
            + ")"
        )

    for url in sorted(expected_urls & observed_urls):
        row = by_url[url]
        if row.get("sources") != expected_sources[url]:
            errors.append(
                f"source mapping does not match the current contract for {url}"
            )
            break
        if access_source(url) == LINKEDIN_PROFILE:
            effective = row.get("final_url")
            if row.get("method") != "GET" or (
                row.get("ok") is True and (
                    row.get("status") != 200
                    or row.get("access_error") != ""
                    or not isinstance(effective, str)
                    or access_source(effective) != LINKEDIN_PROFILE
                )
            ):
                errors.append(f"LinkedIn profile lacks body-checked GET evidence for {url}")

    expected_count = len(expected_sources)
    if payload.get("total_unique_urls") != expected_count:
        errors.append("total_unique_urls does not match current URL coverage")
    if payload.get("checked_urls") != len(results):
        errors.append("checked_urls does not match result rows")
    if payload.get("unchecked_urls") != 0:
        errors.append("report has unchecked URLs")
    if len(results) != expected_count:
        errors.append("result row count does not match current URL coverage")
    return errors


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Validate the cached report exists and is parseable",
    )
    parser.add_argument("--timeout", type=int, default=10)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument(
        "--limit", type=int, default=0, help="Optional maximum URLs to check"
    )
    args = parser.parse_args()
    if args.check:
        out = latest_report("external_links_[0-9]*.json")
        if not out.exists():
            raise SystemExit("Missing external link report")
        payload = json.loads(out.read_text(encoding="utf-8"))
        errors = cached_report_errors(payload)
        if errors:
            raise SystemExit(
                "External link report drift:\n"
                + "\n".join(f"  - {error}" for error in errors)
            )
        print(f"checked external link report ({payload['checked_urls']} URLs)")
        return
    payload = build_report(args.timeout, args.workers, args.limit or None)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(
        json.dumps(payload, separators=(",", ":"), ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(f"wrote external link report: {payload['ok']}/{payload['checked_urls']} ok")


if __name__ == "__main__":
    main()
