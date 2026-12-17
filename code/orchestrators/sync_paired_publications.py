#!/usr/bin/env python3
"""Detect and optionally apply paired GitHub + Zenodo publications.

Default mode writes a dry-run report only. Pass ``--apply`` to update curated
source files (paper folders, bibliography rows, software links). Regeneration
of the generated surfaces is left to ``regenerate_all.py``, which re-runs every
step this tool's former inline chain covered.

``--cache-reports`` reuses the latest same-day report's GitHub releases and
Zenodo records instead of re-fetching them (``--force`` lifts the same-day
requirement). The already_reviewed classification is persisted in the report
and keyed by bibliography + decision-log content hashes; a hash mismatch falls
back to the full classification scan -- drift is surfaced, never absorbed.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import sys
import tempfile
import time
import urllib.parse
import urllib.request
from copy import deepcopy
from dataclasses import dataclass
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import docxology_tools  # noqa: E402,F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)

REPO_ROOT = Path(__file__).resolve().parents[2]

from docxology_tools.report_paths import source_commit, source_worktree_state  # noqa: E402
from docxology_tools.publication_pairing import (  # noqa: E402
    GitHubAsset,
    GitHubRelease,
    PairCandidateFingerprint,
    PublicationPair,
    SyncAction,
    ZenodoRecord,
    canonical_pair_candidate_fingerprint,
    decision_pair_candidate_fingerprint,
    reviewed_pair_decision_index,
    find_publication_pairs,
    generated_timestamp,
    infer_domain,
    infer_type,
    metadata_payload,
    creator_names,
    render_agents,
    render_citation,
    render_readme,
    render_skill,
    reviewed_pair_edition_index,
    publication_edition_matches,
    publication_edition_source_sha256,
    publication_edition_sha256,
    slug_topic,
)

from docxology_tools.publication_pairing import is_software_record  # noqa: E402
from docxology_tools.publication_pairing import current_pairing_report  # noqa: E402
from docxology_tools.software_table import software_catalog_dois  # noqa: E402
from docxology_tools.zenodo_pagination import fetch_zenodo_search  # noqa: E402
from docxology_tools.biblio_table import bibliography_rows_from_lines  # noqa: E402
from docxology_tools.generated_outputs import read_generated_output_text  # noqa: E402
from docxology_tools.public_integrity import contains_local_paths, redact_local_paths  # noqa: E402
from docxology_tools.public_repository_links import project_pairing_report, public_repositories  # noqa: E402
from docxology_tools.work_identifiers import (  # noqa: E402
    next_catalog_num,
    write_catalog_with_identifiers,
)

ORCID = "0000-0001-6232-9096"
DEFAULT_OWNERS = ("docxology",)
AII_OWNER = "ActiveInferenceInstitute"
USER_AGENT = "docxology-paired-publication-sync/1.0 (+https://danielarifriedman.com/)"
BIBLIOGRAPHY = "pages/BIBLIOGRAPHY.md"
SOFTWARE = "pages/SOFTWARE.md"
PAPER_METADATA = "papers/paper_metadata.json"
PAIRED_PUBLICATION_DECISIONS = "data/paired-publication-decisions.json"
TYPE_COUNTS_ORDER = ("Paper", "Presentation", "Book", "Course", "Playbook", "Series", "Report")
TYPE_LABELS = {
    "Paper": "Papers",
    "Presentation": "Presentations",
    "Book": "Books",
    "Course": "Courses",
    "Playbook": "Playbooks",
    "Series": "Series",
    "Report": "Reports",
}


@dataclass(frozen=True)
class AppliedPublication:
    doi: str
    folder: str
    created: bool
    updated_files: tuple[str, ...]
    action: dict[str, Any] | None = None
    metadata_path: str = ""
    metadata_sha256: str = ""


def report_path_for_today(repo_root: Path = REPO_ROOT) -> Path:
    today = dt.datetime.now(dt.timezone.utc).date().isoformat()
    return repo_root / "reports" / f"paired_publications_{today}.json"


def fetch_json(url: str, *, timeout: int = 30, github: bool = False) -> Any:
    headers = {
        "Accept": "application/vnd.github+json" if github else "application/json",
        "User-Agent": USER_AGENT,
    }
    if github and os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))


# A full last-budget page cannot prove completion; reject rather than truncate.
MAX_GITHUB_PAGES = 20


def _paged_github(url_template: str) -> list[Any]:
    rows: list[Any] = []
    seen: set[int] = set()
    for page in range(1, MAX_GITHUB_PAGES + 1):
        batch = fetch_json(url_template.format(page=page), github=True)
        if not isinstance(batch, list) or len(batch) > 100:
            raise RuntimeError("GitHub page must be a bounded records list")
        for item in batch:
            if (
                not isinstance(item, dict)
                or type(item.get("id")) is not int
                or item["id"] <= 0
            ):
                raise RuntimeError(
                    "GitHub page record needs an exact positive numeric identity"
                )
            if item["id"] in seen:
                raise RuntimeError("GitHub pagination repeated a record identity")
            seen.add(item["id"])
        rows.extend(batch)
        if len(batch) < 100:
            return rows
    raise RuntimeError(
        f"GitHub pagination reached its {MAX_GITHUB_PAGES}-page request bound incomplete"
    )


def fetch_github_repositories(owner: str) -> list[dict[str, Any]]:
    url = f"https://api.github.com/users/{owner}/repos?per_page=100&page={{page}}&sort=updated&direction=desc"
    repositories = _paged_github(url)
    if any(
        not isinstance(repo.get("name"), str) or not repo["name"].strip()
        for repo in repositories
    ):
        raise RuntimeError("GitHub repository record needs a nonempty name")
    return repositories


def public_github_releases(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Filter fresh API rows before normalization drops draft and uses created_at."""
    public = []
    for item in records:
        if item.get("draft") is True:
            continue
        if item.get("draft") is not False:
            raise RuntimeError("GitHub release record needs a boolean draft flag")
        published = item.get("published_at")
        if published is None or (isinstance(published, str) and not published.strip()):
            continue
        if not isinstance(published, str):
            raise RuntimeError("Invalid GitHub release publication timestamp")
        if any(
            not isinstance(item.get(key), str) or not item[key].strip()
            for key in ("tag_name", "html_url")
        ):
            raise RuntimeError("GitHub release record needs its tag and public URL")
        if item["tag_name"].startswith("untagged-") or "/releases/tag/untagged-" in item["html_url"]:
            continue
        public.append(item)
    return public


def fetch_github_releases_for_repo(owner: str, repo: str) -> list[GitHubRelease]:
    url = f"https://api.github.com/repos/{owner}/{repo}/releases?per_page=100&page={{page}}"
    records = public_github_releases(_paged_github(url))
    return [GitHubRelease.from_api(owner, repo, item) for item in records]


def _date_at_or_after(value: str, since: str | None) -> bool:
    if not since:
        return True
    return (value or "")[:10] >= since


def fetch_github_releases(
    owners: list[str], *, since: str | None = None
) -> tuple[list[GitHubRelease], list[str]]:
    releases: list[GitHubRelease] = []
    warnings: list[str] = []
    for owner in owners:
        try:
            repos = fetch_github_repositories(owner)
        except Exception as exc:  # pragma: no cover - network failures are report data
            warnings.append(
                f"github:{owner}: repositories: {type(exc).__name__}: {exc}"
            )
            continue
        for repo in repos:
            name = str(repo.get("name") or "")
            if not name:
                continue
            repo_freshness = str(repo.get("pushed_at") or repo.get("updated_at") or "")
            if since and not _date_at_or_after(repo_freshness, since):
                continue
            try:
                repo_releases = fetch_github_releases_for_repo(owner, name)
            except (
                Exception
            ) as exc:  # pragma: no cover - network failures are report data
                warnings.append(
                    f"github:{owner}/{name}: releases: {type(exc).__name__}: {exc}"
                )
                continue
            releases.extend(
                release
                for release in repo_releases
                if _date_at_or_after(release.published_at, since)
            )
    return releases, warnings


def fetch_zenodo_query(query: str, *, size: int = 25) -> list[ZenodoRecord]:
    result = fetch_zenodo_search(query, fetch_json, size=size)
    return [ZenodoRecord.from_api(item) for item in result.records]


def fetch_zenodo_records() -> tuple[list[ZenodoRecord], list[str]]:
    queries = [
        f"metadata.creators.person_or_org.identifiers.identifier:{ORCID}",
        'creators.name:"Friedman, Daniel Ari"',
    ]
    records: list[ZenodoRecord] = []
    warnings: list[str] = []
    seen: set[str] = set()
    for query in queries:
        try:
            batch = fetch_zenodo_query(query)
        except Exception as exc:  # pragma: no cover - network failures are report data
            warnings.append(f"zenodo:{query}: {type(exc).__name__}: {exc}")
            continue
        for record in batch:
            key = record.record_id or record.doi
            if key in seen:
                continue
            seen.add(key)
            records.append(record)
    return records, warnings


MAX_EXPLICIT_ZENODO_RECORDS = 20


def _positive_zenodo_record_id(value: str) -> int:
    if not re.fullmatch(r"[1-9][0-9]*", value):
        raise argparse.ArgumentTypeError(
            "Zenodo record ID must be positive ASCII digits"
        )
    try:
        return int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            "Zenodo record ID exceeds the integer bound"
        ) from exc


def _explicit_ids_for_records(value: object, records: list[ZenodoRecord]) -> list[int]:
    if (
        not isinstance(value, list)
        or len(value) > MAX_EXPLICIT_ZENODO_RECORDS
        or any(type(item) is not int or item <= 0 for item in value)
        or len(set(value)) != len(value)
    ):
        raise ValueError(
            "explicit Zenodo record IDs must be unique positive integers, at most 20"
        )
    for record_id in value:
        matches = [record for record in records if record.record_id == str(record_id)]
        if len(matches) != 1:
            raise ValueError(
                f"explicit Zenodo record {record_id} is missing or ambiguous in cached records"
            )
        record = matches[0].to_dict()
        try:
            _explicit_record_from_api(
                {
                    "id": record_id,
                    "conceptdoi": record["doi"],
                    "metadata": {
                        key: record[key]
                        for key in (
                            "title",
                            "publication_date",
                            "version",
                            "resource_type",
                            "creators",
                            "description",
                            "keywords",
                            "related_identifiers",
                        )
                    },
                    "files": record["files"],
                    "links": {"html": record["html_url"]},
                },
                record_id,
            )
        except ValueError as exc:
            raise ValueError(
                f"explicit Zenodo record {record_id} is incomplete: {exc}"
            ) from exc
    return list(value)


def _explicit_record_from_api(payload: object, record_id: int) -> ZenodoRecord:
    if (
        not isinstance(payload, dict)
        or type(payload.get("id")) is not int
        or payload["id"] != record_id
    ):
        raise ValueError("exact Zenodo response identity differs from requested record")
    meta = payload.get("metadata")
    if not isinstance(meta, dict) or not all(
        isinstance(meta.get(key), str)
        for key in ("title", "publication_date", "description")
    ):
        raise ValueError("exact Zenodo response lacks complete text metadata")
    if not meta["title"].strip() or not meta["publication_date"]:
        raise ValueError("exact Zenodo response lacks its title or publication date")
    # Zenodo permits year precision; validate it without inventing a month/day.
    publication_date = meta["publication_date"]
    if re.fullmatch(r"[0-9]{4}", publication_date):
        if int(publication_date) == 0:
            raise ValueError("exact Zenodo response has an invalid publication year")
    else:
        dt.date.fromisoformat(publication_date)
    if meta.get("version") is not None and not isinstance(meta["version"], str):
        raise ValueError("exact Zenodo response has malformed version")
    creators = meta.get("creators")
    if (
        not isinstance(creators, list)
        or not creators
        or any(
            not isinstance(c, dict)
            or not isinstance(c.get("name"), str)
            or not c["name"].strip()
            for c in creators
        )
    ):
        raise ValueError("exact Zenodo response has malformed creators")
    if not isinstance(meta.get("resource_type"), dict) or not meta["resource_type"]:
        raise ValueError("exact Zenodo response lacks its resource type")
    if not isinstance(meta.get("keywords", []), list) or any(
        not isinstance(k, str) for k in meta.get("keywords", [])
    ):
        raise ValueError("exact Zenodo response has malformed keywords")
    if not isinstance(meta.get("related_identifiers", []), list) or any(
        not isinstance(r, dict) for r in meta.get("related_identifiers", [])
    ):
        raise ValueError("exact Zenodo response has malformed related identifiers")
    files = payload.get("files")
    if not isinstance(files, list) or any(
        not isinstance(f, dict)
        or not isinstance(f.get("key"), str)
        or not f["key"]
        or type(f.get("size")) is not int
        or f["size"] < 0
        or not isinstance(f.get("checksum"), str)
        or not f["checksum"]
        or not isinstance(f.get("links"), dict)
        for f in files
    ):
        raise ValueError("exact Zenodo response has an incomplete file manifest")
    record = ZenodoRecord.from_api(payload)
    if (
        not re.fullmatch(r"10\.[0-9]{4,9}/[^\s]+", record.doi)
        or record.html_url != f"https://zenodo.org/records/{record_id}"
    ):
        raise ValueError("exact Zenodo response lacks its DOI or exact record URL")
    publication_edition_sha256(record)
    return record


def _include_explicit_zenodo_records(
    records: list[ZenodoRecord], record_ids: list[int]
) -> tuple[list[ZenodoRecord], list[str]]:
    merged = list(records)
    warnings: list[str] = []
    for record_id in record_ids:
        try:
            record = _explicit_record_from_api(
                fetch_json(f"https://zenodo.org/api/records/{record_id}"), record_id
            )
            existing = [row for row in merged if row.record_id == record.record_id]
            if existing:
                if any(
                    publication_edition_sha256(row)
                    != publication_edition_sha256(record)
                    for row in existing
                ):
                    raise ValueError(
                        "exact Zenodo response conflicts with the same-ID search record"
                    )
                first = next(
                    index
                    for index, row in enumerate(merged)
                    if row.record_id == record.record_id
                )
                merged = [
                    row
                    for index, row in enumerate(merged)
                    if row.record_id != record.record_id or index == first
                ]
            else:
                merged.append(record)
        except Exception as exc:
            warnings.append(f"zenodo:record:{record_id}: {type(exc).__name__}: {exc}")
    return merged, warnings


def _release_body_redaction(payload: dict[str, Any]) -> dict[str, str] | None:
    redaction = payload.get("body_redaction")
    if redaction is not None and (
        not isinstance(redaction, dict)
        or redaction.get("policy") != "local-filesystem-paths-v1"
        or not re.fullmatch(r"[0-9a-f]{64}", str(redaction.get("source_sha256", "")))
        or set(redaction) != {"policy", "source_sha256"}
    ):
        raise ValueError("Invalid cached release body redaction provenance")
    return redaction


def github_release_from_payload(payload: dict[str, Any]) -> GitHubRelease:
    """Rebuild a GitHubRelease from a report payload's serialized release."""
    redaction = _release_body_redaction(payload)
    try:
        return GitHubRelease(
            owner=str(payload["owner"]),
            repo=str(payload["repo"]),
            tag=str(payload["tag"]),
            name=str(payload["name"]),
            body=str(payload["body"]),
            html_url=str(payload["html_url"]),
            published_at=str(payload["published_at"]),
            body_redaction=deepcopy(redaction),
            assets=[
                GitHubAsset(
                    name=str(item.get("name") or ""),
                    download_url=str(
                        item.get("download_url")
                        or item.get("browser_download_url")
                        or ""
                    ),
                    size=item.get("size")
                    if isinstance(item.get("size"), int)
                    else None,
                )
                for item in payload.get("assets", [])
                if isinstance(item, dict)
            ],
        )
    except KeyError as exc:
        raise ValueError(f"cached GitHub release is missing field {exc}") from exc


def github_releases_from_payload(payload: dict[str, Any]) -> list[GitHubRelease]:
    raw = payload.get("github_releases")
    if not isinstance(raw, list):
        raise ValueError("report payload has no github_releases list")
    releases: list[GitHubRelease] = []
    for item in raw:
        if not isinstance(item, dict):
            raise ValueError("cached GitHub release entry is not an object")
        releases.append(github_release_from_payload(item))
    return releases


def zenodo_record_from_payload(payload: dict[str, Any]) -> ZenodoRecord:
    """Rebuild a ZenodoRecord from a report payload's to_dict() serialization."""
    version = payload.get("version")
    if version is not None and not isinstance(version, str):
        version = str(version)
    try:
        return ZenodoRecord(
            record_id=str(payload["record_id"]),
            doi=str(payload["doi"]),
            title=str(payload["title"]),
            publication_date=str(payload["publication_date"]),
            version=version,
            resource_type=(
                payload["resource_type"]
                if isinstance(payload.get("resource_type"), dict)
                else {}
            ),
            creators=payload["creators"]
            if isinstance(payload.get("creators"), list)
            else [],
            description=str(payload["description"]),
            keywords=[str(item) for item in (payload.get("keywords") or [])],
            related_identifiers=(
                payload["related_identifiers"]
                if isinstance(payload.get("related_identifiers"), list)
                else []
            ),
            files=payload["files"] if isinstance(payload.get("files"), list) else [],
            html_url=str(payload["html_url"]),
        )
    except KeyError as exc:
        raise ValueError(f"cached Zenodo record is missing field {exc}") from exc


def zenodo_records_from_payload(payload: dict[str, Any]) -> list[ZenodoRecord]:
    raw = payload.get("zenodo_records")
    if not isinstance(raw, list) or not raw:
        raise ValueError("report payload has no zenodo_records list")
    records: list[ZenodoRecord] = []
    for item in raw:
        if not isinstance(item, dict):
            raise ValueError("cached Zenodo record entry is not an object")
        records.append(zenodo_record_from_payload(item))
    return records


def clean_markdown(value: str) -> str:
    value = re.sub(r"<[^>]+>", "", value)
    value = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", value)
    return value.replace("*", "").strip()


def parse_bibliography_rows(repo_root: Path = REPO_ROOT) -> list[dict[str, str]]:
    path = repo_root / BIBLIOGRAPHY
    if not path.exists():
        return []
    rows: list[dict[str, str]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 8:
            continue
        if not cells[0].isdigit():
            continue
        doi_match = re.search(r"(10\.\d{4,}/[^\s\])]+)", cells[6])
        folder_match = re.search(r"\.\./papers/(\d{4}_[^)/]+)/?", cells[7])
        rows.append(
            {
                "num": cells[0],
                "year": cells[1],
                "domain": cells[2],
                "type": cells[3],
                "title": clean_markdown(cells[4]),
                "venue": clean_markdown(cells[5]),
                "link": cells[6],
                "docs": cells[7],
                "doi": doi_match.group(1).rstrip(".,)") if doi_match else "",
                "folder": folder_match.group(1) if folder_match else "",
            }
        )
    return rows


def existing_doi_map(repo_root: Path = REPO_ROOT) -> dict[str, str]:
    return {
        row["doi"]: row["folder"]
        for row in parse_bibliography_rows(repo_root)
        if row["doi"] and row["folder"]
    }


def _normalized_title(title: str) -> str:
    return re.sub(r"\s+", " ", title.strip().lower())


def _pair_key(title: str, github_release_url: str) -> tuple[str, str]:
    return _normalized_title(title), github_release_url.strip()


def _repo_title_key(title: str, github_repo: str) -> tuple[str, str]:
    return _normalized_title(title), github_repo.strip().lower()


def existing_release_title_map(
    repo_root: Path = REPO_ROOT,
) -> dict[tuple[str, str], str]:
    out: dict[tuple[str, str], str] = {}
    papers_dir = repo_root / "papers"
    if not papers_dir.exists():
        return out
    for folder_path in sorted(
        path
        for path in papers_dir.iterdir()
        if path.is_dir() and re.match(r"\d{4}_", path.name)
    ):
        metadata_path = folder_path / "metadata.json"
        if not metadata_path.exists():
            continue
        try:
            metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            continue
        title = str(metadata.get("title") or "")
        release_url = str(metadata.get("github_release_url") or "")
        if title and release_url:
            out.setdefault(_pair_key(title, release_url), folder_path.name)
    return out


def existing_repo_title_map(repo_root: Path = REPO_ROOT) -> dict[tuple[str, str], str]:
    out: dict[tuple[str, str], str] = {}
    papers_dir = repo_root / "papers"
    if not papers_dir.exists():
        return out
    for folder_path in sorted(
        path
        for path in papers_dir.iterdir()
        if path.is_dir() and re.match(r"\d{4}_", path.name)
    ):
        metadata_path = folder_path / "metadata.json"
        if not metadata_path.exists():
            continue
        try:
            metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            continue
        title = str(metadata.get("title") or "")
        github_repo = str(metadata.get("github_repo") or "")
        if title and github_repo:
            out.setdefault(_repo_title_key(title, github_repo), folder_path.name)
    return out


def reviewed_pair_decisions(
    repo_root: Path = REPO_ROOT,
) -> dict[tuple[str, str, str, str, str, str], dict[str, str]]:
    """Load durable decisions keyed by their full reviewed candidate identity.

    A DOI/release-only key lets a later Zenodo record, title, repository, or
    tag inherit a decision that reviewed different public evidence.  Legacy
    rows are retained only when their group context reconstructs every field
    of the current canonical fingerprint.
    """
    path = repo_root / PAIRED_PUBLICATION_DECISIONS
    if not path.exists():
        return {}
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}
    return reviewed_pair_edition_index(payload, repo_root=repo_root)


def folder_for_pair(pair: PublicationPair, repo_root: Path = REPO_ROOT) -> str:
    existing = existing_doi_map(repo_root).get(pair.doi)
    if existing:
        return existing
    existing_by_release = existing_release_title_map(repo_root).get(
        _pair_key(pair.record.title, pair.github_release_url)
    )
    if existing_by_release:
        return existing_by_release
    existing_by_repo = existing_repo_title_map(repo_root).get(
        _repo_title_key(pair.record.title, pair.github_repo)
    )
    if existing_by_repo:
        return existing_by_repo
    year_match = re.search(
        r"\d{4}", pair.record.publication_date or pair.release.published_at
    )
    year = year_match.group(0) if year_match else str(dt.datetime.now().year)
    base = f"{year}_{slug_topic(pair.record.title)}"
    candidate = base
    i = 2
    while (repo_root / "papers" / candidate).exists():
        if (repo_root / "papers" / candidate / "metadata.json").exists():
            try:
                meta = json.loads(
                    (repo_root / "papers" / candidate / "metadata.json").read_text(
                        encoding="utf-8"
                    )
                )
                if meta.get("doi") == pair.doi:
                    return candidate
            except json.JSONDecodeError:
                pass
        candidate = f"{base}{i}"
        i += 1
    return candidate


PairFingerprintEntry = tuple[PairCandidateFingerprint, dict[str, str]]


@dataclass(frozen=True)
class ClassificationCache:
    """Cached already_reviewed classification keyed by curated-input hashes."""

    inputs: dict[str, str]
    already_reviewed: dict[PairCandidateFingerprint, dict[str, str]]


def _file_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else ""


def classification_inputs(repo_root: Path = REPO_ROOT) -> dict[str, str]:
    """Hash the curated inputs the already_reviewed classification depends on.

    The ledger, bibliography and explicit local edition-source files join
    the key. Cached rows still require the durable ledger's edition binding;
    source drift invalidates the shortcut in the full-rescan direction.
    """
    inputs = {
        "bibliography_sha256": _file_sha256(repo_root / BIBLIOGRAPHY),
        "decisions_sha256": _file_sha256(repo_root / PAIRED_PUBLICATION_DECISIONS),
    }
    try:
        ledger = json.loads(
            (repo_root / PAIRED_PUBLICATION_DECISIONS).read_text(encoding="utf-8")
        )
        # A superseded decision can refer to the very same dated report
        # being rebuilt. Hash only sources still used by an active decision.
        # The complete ledger (including the supersession) stays in the key.
        active = reviewed_pair_decision_index(ledger)
        for group in ledger.get("groups", []):
            if not isinstance(group, dict):
                continue
            for raw in group.get("raw_candidates", []):
                fingerprint = decision_pair_candidate_fingerprint(raw, group)
                if fingerprint is None or active.get(fingerprint, {}).get(
                    "group_id"
                ) != group.get("id"):
                    continue
                source = (
                    raw.get("source_report")
                    if isinstance(raw, dict) and not raw.get("edition_evidence")
                    else None
                )
                if isinstance(source, str) and re.fullmatch(
                    r"reports/(?:publication_intake|paired_publications)_[A-Za-z0-9_.-]+\.json",
                    source,
                ):
                    try:
                        inputs["edition_source:" + source] = (
                            publication_edition_source_sha256(repo_root, source)
                        )
                    except OSError, ValueError, TypeError, UnicodeError:
                        inputs["edition_source:" + source] = ""
    except OSError, ValueError, TypeError:
        pass
    return inputs


def classification_cache_from_payload(payload: object) -> ClassificationCache | None:
    """Parse a report's classification_cache block; ``None`` when unusable.

    Any structural problem makes the cache inert: the caller falls back to the
    full classification rather than absorbing an unreadable fingerprint.
    """
    if not isinstance(payload, dict):
        return None
    block = payload.get("classification_cache")
    if not isinstance(block, dict):
        return None
    inputs = block.get("inputs")
    entries = block.get("already_reviewed")
    if not isinstance(inputs, dict) or not isinstance(entries, list):
        return None
    if not all(isinstance(value, str) for value in inputs.values()):
        return None
    already: dict[PairCandidateFingerprint, dict[str, str]] = {}
    for entry in entries:
        if (
            not isinstance(entry, list)
            or len(entry) != 2
            or not isinstance(entry[0], list)
            or len(entry[0]) != 6
            or not all(isinstance(value, str) for value in entry[0])
            or not isinstance(entry[1], dict)
            or not all(
                isinstance(entry[1].get(key), str)
                for key in (
                    "group_id",
                    "representation",
                    "folder",
                    "edition_record_id",
                    "edition_record_sha256",
                    "edition_binding_state",
                )
            )
        ):
            return None
        already[tuple(entry[0])] = dict(entry[1])
    return ClassificationCache(
        inputs={str(key): str(value) for key, value in inputs.items()},
        already_reviewed=already,
    )


def classification_cache_payload(
    entries: list[PairFingerprintEntry], *, repo_root: Path = REPO_ROOT
) -> dict[str, Any]:
    """Serialize this run's already_reviewed classification into the report."""
    return {
        "inputs": classification_inputs(repo_root),
        "already_reviewed": [
            [list(fingerprint), dict(info)] for fingerprint, info in entries
        ],
    }


def acknowledged_repository_exclusions(
    repo_root: Path = REPO_ROOT,
) -> dict[str, str]:
    """Map reviewed excluded full names to their recorded reasons.

    A profile, website, test, mirror, or fork exclusion is a catalog decision,
    not permission for a later strong auto-pairing to create a bibliography
    row. Missing registry is an empty policy for minimal test roots; malformed
    registry data fails closed.
    """
    path = repo_root / "data" / "repository-exclusions.json"
    if not path.is_file():
        return {}
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError, TypeError) as exc:
        raise ValueError(f"could not read repository exclusions: {exc}") from exc
    exclusions = payload.get("exclusions") if isinstance(payload, dict) else None
    if not isinstance(exclusions, list):
        raise ValueError("repository exclusions must contain an exclusions list")
    result: dict[str, str] = {}
    for entry in exclusions:
        if not isinstance(entry, dict):
            raise ValueError("repository exclusion entry must be an object")
        full_name = entry.get("full_name")
        reason = entry.get("reason")
        if (
            not isinstance(full_name, str)
            or "/" not in full_name
            or not isinstance(reason, str)
            or not reason
        ):
            raise ValueError("repository exclusion has invalid full_name or reason")
        result[full_name.casefold()] = reason
    return result


def build_sync_actions(
    pairs: list[PublicationPair],
    *,
    repo_root: Path = REPO_ROOT,
    cache: ClassificationCache | None = None,
    cached_observation: dict[str, Any] | None = None,
    already_reviewed_entries: list[PairFingerprintEntry] | None = None,
) -> list[SyncAction]:
    """Classify pairs into sync actions, optionally from a validated cache.

    ``cache`` may reuse resolved classification only when its input hashes
    and edition binding match the durable ledger. A saved report is never
    approval authority. Drift falls back to full classification.
    ``already_reviewed_entries``
    collects the (fingerprint, decision) pairs that back the report's
    persisted classification cache.
    """
    doi_to_folder = existing_doi_map(repo_root)
    software_dois = software_catalog_dois(repo_root)
    excluded_repositories = acknowledged_repository_exclusions(repo_root)
    release_title_to_folder: dict[tuple[str, str], str] = {}
    repo_title_to_folder: dict[tuple[str, str], str] = {}
    title_maps_loaded = False

    def title_maps() -> tuple[dict[tuple[str, str], str], dict[tuple[str, str], str]]:
        nonlocal title_maps_loaded, release_title_to_folder, repo_title_to_folder
        if not title_maps_loaded:
            release_title_to_folder = existing_release_title_map(repo_root)
            repo_title_to_folder = existing_repo_title_map(repo_root)
            title_maps_loaded = True
        return release_title_to_folder, repo_title_to_folder

    reviewed_decisions: dict[PairCandidateFingerprint, dict[str, str]] | None = None

    def decisions() -> dict[PairCandidateFingerprint, dict[str, str]]:
        nonlocal reviewed_decisions
        if reviewed_decisions is None:
            reviewed_decisions = reviewed_pair_decisions(repo_root)
        return reviewed_decisions

    def resolved_folder(
        pair: PublicationPair,
    ) -> tuple[str, str | None, str | None]:
        release_map, repo_map = title_maps()
        release_title_folder = release_map.get(
            _pair_key(pair.record.title, pair.github_release_url)
        )
        repo_title_folder = repo_map.get(
            _repo_title_key(pair.record.title, pair.github_repo)
        )
        folder = (
            doi_to_folder.get(pair.doi)
            or release_title_folder
            or repo_title_folder
            or folder_for_pair(pair, repo_root)
        )
        return folder, release_title_folder, repo_title_folder

    use_cache = cache is not None and cache.inputs == classification_inputs(repo_root)
    if not use_cache:
        decisions()
        title_maps()
    actions: list[SyncAction] = []
    for pair in pairs:
        candidate_fingerprint = canonical_pair_candidate_fingerprint(
            doi=pair.doi,
            github_release_url=pair.github_release_url,
            zenodo_record_url=pair.zenodo_record_url,
            github_repo=pair.github_repo,
            title=pair.record.title,
            release_tag=pair.release.tag,
        )
        reviewed: dict[str, str] | None = None
        release_title_folder: str | None = None
        repo_title_folder: str | None = None
        if use_cache and candidate_fingerprint is not None:
            cached = cache.already_reviewed.get(candidate_fingerprint)
            durable = decisions().get(candidate_fingerprint)
            keys = (
                "group_id",
                "representation",
                "folder",
                "edition_record_id",
                "edition_record_sha256",
                "edition_variant_sha256",
                "edition_binding_state",
            )
            reviewed = (
                cached
                if cached is not None
                and durable is not None
                and all(cached.get(key) == durable.get(key) for key in keys)
                else durable
            )
        if reviewed is not None:
            folder = reviewed.get("folder", "")
        else:
            folder, release_title_folder, repo_title_folder = resolved_folder(pair)
            reviewed = (
                decisions().get(candidate_fingerprint)
                if candidate_fingerprint is not None
                else None
            )
        edition_drift = reviewed is not None and not publication_edition_matches(
            pair.record, reviewed, observation=cached_observation
        )
        if edition_drift:
            reviewed = None
        if reviewed:
            action_type = "already_reviewed"
            representation = reviewed.get("representation") or "manual decision"
            group_id = reviewed.get("group_id") or "decision log"
            reason = f"{group_id} records this pair as {representation}; do not create a duplicate bibliography row"
            # A reviewed archive may have no paper. Never publish a proposed
            # intake name as an existing folder or cache it as a decision.
            folder = reviewed.get("folder", "")
            if (
                already_reviewed_entries is not None
                and candidate_fingerprint is not None
            ):
                already_reviewed_entries.append(
                    (
                        candidate_fingerprint,
                        {
                            "group_id": group_id,
                            "representation": representation,
                            "folder": folder,
                            "edition_record_id": reviewed["edition_record_id"],
                            "edition_record_sha256": reviewed["edition_record_sha256"],
                            "edition_binding_state": "bound",
                        },
                    )
                )
        elif edition_drift:
            action_type = "needs_review"
            reason = "historical pairing decision does not bind this exact observed edition; review immutable record/version/file evidence"
        elif pair.github_repo.casefold() in excluded_repositories:
            action_type = "needs_review"
            reason = (
                "repository exclusion policy marks "
                f"{pair.github_repo} as {excluded_repositories[pair.github_repo.casefold()]}; "
                "review any new publication evidence before cataloging"
            )
        elif pair.confidence != "strong":
            action_type = "needs_review"
            reason = "pair lacks DOI/release cross-link evidence required for automatic apply"
        elif pair.doi in doi_to_folder:
            action_type = "update_existing"
            reason = "DOI already exists in bibliography; update folder metadata and software links"
        elif release_title_folder:
            action_type = "update_existing"
            reason = "same title and GitHub release already exist; update Zenodo version metadata"
        elif repo_title_folder:
            action_type = "update_existing"
            reason = "same title and GitHub repository already exist; update Zenodo version metadata"
        elif is_software_record(pair.record) and pair.doi.casefold() in software_dois:
            action_type = "software_cataloged"
            catalog = software_dois[pair.doi.casefold()]
            folder = catalog["paper_folder"]
            reason = (
                f"Software archive is linked from the {catalog['software_row']} catalog row "
                f"as a supplement to {folder}; do not create a duplicate bibliography row"
            )
        elif not infer_type(pair.record) or not infer_domain(pair):
            action_type = "needs_review"
            reason = "new pair is strong, but type or domain cannot be inferred safely"
        else:
            action_type = "create_new"
            reason = "strong new DOI/release pair"
        actions.append(
            SyncAction(
                action_type=action_type,
                doi=pair.doi,
                title=pair.record.title,
                confidence=pair.confidence,
                reason=reason,
                github_repo=pair.github_repo,
                github_release_url=pair.github_release_url,
                zenodo_record_url=pair.zenodo_record_url,
                release_tag=pair.release.tag,
                folder=folder,
            )
        )
        if action_type == "update_existing":
            try:
                _paper_metadata_index_payload(pair, folder, repo_root)
            except (OSError, TypeError, ValueError) as exc:
                actions[-1] = SyncAction(
                    action_type="needs_review",
                    doi=pair.doi,
                    title=pair.record.title,
                    confidence=pair.confidence,
                    reason=f"pre-apply provenance validation requires review: {exc}",
                    github_repo=pair.github_repo,
                    github_release_url=pair.github_release_url,
                    zenodo_record_url=pair.zenodo_record_url,
                    release_tag=pair.release.tag,
                    folder=folder,
                )
    return actions


def ordered_apply_pairs(
    actions: list[SyncAction], pairs: list[PublicationPair]
) -> list[tuple[SyncAction, PublicationPair]]:
    """Return writable pairs in a deterministic, version-safe order.

    GitHub returns releases newest-first, while a single Zenodo concept DOI can
    be paired with several releases in one scan. Applying that API order could
    leave ``metadata.json`` pointing at an older release after a newer one had
    already been applied. Grouping by DOI and sorting by release timestamp/tag
    makes the newest observed release the final metadata writer while retaining
    all release links in the folder.
    """
    candidates = [
        (action, pair)
        for action, pair in zip(actions, pairs)
        if action.action_type in {"create_new", "update_existing"}
    ]
    return sorted(
        candidates,
        key=lambda item: (
            item[1].doi.lower(),
            item[1].release.published_at or "",
            item[1].release.tag or "",
            item[1].github_release_url,
        ),
    )


def _safe_read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def _write_if_changed(
    path: Path, content: str, updated: list[str], repo_root: Path
) -> None:
    if path.exists() and path.read_text(encoding="utf-8") == content:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    updated.append(str(path.relative_to(repo_root)))


def _canonical_json(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _action_sha256(action: dict[str, Any]) -> str:
    """Hash the complete action so a report cannot prove only a matching DOI."""
    return hashlib.sha256(_canonical_json(action).encode("utf-8")).hexdigest()


def attest_applied_publication(
    applied: AppliedPublication,
    action: SyncAction,
    *,
    repo_root: Path = REPO_ROOT,
) -> AppliedPublication:
    """Bind an applied publication result to its exact action and metadata target."""
    if Path(applied.folder).name != applied.folder:
        raise ValueError(f"unsafe applied publication folder: {applied.folder!r}")
    metadata_path = repo_root / "papers" / applied.folder / "metadata.json"
    try:
        resolved = metadata_path.resolve()
        resolved.relative_to(repo_root.resolve())
        metadata_bytes = metadata_path.read_bytes()
        metadata = json.loads(metadata_bytes)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        raise RuntimeError(
            f"cannot attest applied publication metadata for {applied.folder}: {exc}"
        ) from exc
    if (
        not isinstance(metadata, dict)
        or str(metadata.get("doi") or "").casefold() != applied.doi.casefold()
    ):
        raise RuntimeError(
            f"cannot attest applied publication metadata for {applied.folder}: DOI does not match applied action"
        )
    action_payload = action.to_dict()
    return AppliedPublication(
        doi=applied.doi,
        folder=applied.folder,
        created=applied.created,
        updated_files=applied.updated_files,
        action=action_payload,
        metadata_path=metadata_path.relative_to(repo_root).as_posix(),
        metadata_sha256=hashlib.sha256(metadata_bytes).hexdigest(),
    )


def _verified_applied_update_receipt(
    receipt: object,
    action: SyncAction,
    *,
    repo_root: Path,
    require_current_metadata: bool = True,
) -> bool:
    """Verify an applied-update receipt, optionally against current metadata.

    One scan can apply several observed release versions to the same folder.
    Earlier receipts remain structurally attestable, but their metadata hash is
    intentionally superseded by the final writer.  Cache validation checks the
    durable receipt shape while review rendering separately requires the exact
    action to still match the on-disk metadata before calling it applied.
    """
    if not isinstance(receipt, dict):
        return False
    action_payload = action.to_dict()
    if receipt.get("action") != action_payload:
        return False
    if receipt.get("doi") != action.doi or receipt.get("folder") != action.folder:
        return False
    if (
        not isinstance(receipt.get("created"), bool)
        or not isinstance(receipt.get("updated_files"), list)
        or not all(isinstance(path, str) and path for path in receipt["updated_files"])
    ):
        return False
    provenance = receipt.get("provenance")
    action_sha256 = _action_sha256(action_payload)
    if (
        not isinstance(provenance, dict)
        or provenance.get("action_sha256") != action_sha256
    ):
        return False
    expected_metadata_path = f"papers/{action.folder}/metadata.json"
    if provenance.get("metadata_path") != expected_metadata_path:
        return False
    metadata_sha256 = provenance.get("metadata_sha256")
    if not isinstance(metadata_sha256, str) or len(metadata_sha256) != 64:
        return False
    approval = provenance.get("approval")
    if (
        not isinstance(approval, dict)
        or approval.get("decision") != "approved"
        or approval.get("action_sha256") != action_sha256
        or not isinstance(approval.get("approved_by"), str)
        or not approval["approved_by"].strip()
        or not isinstance(approval.get("approved_at"), str)
        or not approval["approved_at"].endswith("Z")
    ):
        return False
    if not require_current_metadata:
        return True
    try:
        metadata_path = repo_root / expected_metadata_path
        metadata_bytes = metadata_path.read_bytes()
        metadata = json.loads(metadata_bytes)
    except OSError, json.JSONDecodeError:
        return False
    return (
        hashlib.sha256(metadata_bytes).hexdigest() == metadata_sha256
        and isinstance(metadata, dict)
        and str(metadata.get("doi") or "").casefold() == action.doi.casefold()
    )


def update_existing_readme(
    path: Path, pair: PublicationPair, updated: list[str], repo_root: Path
) -> None:
    text = _safe_read(path)
    if not text:
        return
    additions = []
    if pair.github_release_url not in text:
        additions.append(f"- GitHub release: {pair.github_release_url}")
    if pair.zenodo_record_url not in text:
        additions.append(f"- Zenodo record: {pair.zenodo_record_url}")
    if not additions:
        return
    if "## Related" in text:
        text = text.replace("## Related", "## Related\n\n" + "\n".join(additions), 1)
    else:
        text = text.rstrip() + "\n\n## Related\n\n" + "\n".join(additions) + "\n"
    _write_if_changed(path, text, updated, repo_root)


def update_existing_citation(
    path: Path, pair: PublicationPair, updated: list[str], repo_root: Path
) -> None:
    text = _safe_read(path)
    if not text:
        return
    if pair.github_release_url in text:
        return
    block = (
        f"  - type: url\n"
        f'    value: "{pair.github_release_url}"\n'
        f'    description: "GitHub release"\n'
    )
    if "identifiers:" in text:
        text = text.rstrip() + "\n" + block
    else:
        text = text.rstrip() + "\nidentifiers:\n" + block
    _write_if_changed(path, text, updated, repo_root)


def _read_metadata_object(path: Path) -> dict[str, Any]:
    try:
        raw = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return {}
    value = json.loads(raw)
    if not isinstance(value, dict):
        raise ValueError(f"metadata source must be a JSON object: {path.name}")
    return value


def update_metadata_json(
    path: Path, pair: PublicationPair, updated: list[str], repo_root: Path
) -> None:
    existing = _read_metadata_object(path)
    merged = {**existing, **metadata_payload(pair)}
    _write_if_changed(
        path,
        json.dumps(merged, indent=2, ensure_ascii=False) + "\n",
        updated,
        repo_root,
    )


def _pdf_target(folder: Path, key: str) -> Path | None:
    """Return the safe on-disk target for a Zenodo file key, or ``None``.

    Only the basename is used so a hostile/compromised record cannot escape the
    paper folder via ``../`` or absolute paths; only ``.pdf`` keys resolve.
    """
    name = Path(str(key or "")).name
    if not name.lower().endswith(".pdf"):
        return None
    base = folder.resolve()
    target = (base / name).resolve()
    return target if target.parent == base else None


MAX_ZENODO_PDF_BYTES = 128 * 1024 * 1024
ZENODO_PDF_SECONDS = 120


class _NoZenodoPDFRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _read_zenodo_pdf(record_id: str, name: str, item: dict[str, Any]) -> bytes:
    size, checksum = item.get("size"), item.get("checksum")
    if (
        not re.fullmatch(r"[0-9]+", record_id)
        or Path(name).name != name
        or "\\" in name
        or type(size) is not int
        or not 0 < size <= MAX_ZENODO_PDF_BYTES
        or not isinstance(checksum, str)
        or not re.fullmatch(r"md5:[0-9a-fA-F]{32}", checksum)
    ):
        raise ValueError("Zenodo PDF requires a record ID, basename, bounded size, and MD5")
    encoded_name = urllib.parse.quote(name, safe="")
    url = f"https://zenodo.org/api/records/{record_id}/files/{encoded_name}/content"
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    opener = urllib.request.build_opener(_NoZenodoPDFRedirect())
    deadline = time.monotonic() + ZENODO_PDF_SECONDS
    body = bytearray()
    with opener.open(request, timeout=15) as response:
        if response.status != 200:
            raise ValueError("Zenodo PDF response did not return HTTP 200")
        while len(body) <= size:
            if time.monotonic() >= deadline:
                raise TimeoutError("Zenodo PDF read exceeded its deadline")
            chunk = response.read1(min(1024 * 1024, size + 1 - len(body)))
            if not chunk:
                break
            body.extend(chunk)
    if (
        len(body) != size
        or not body.startswith(b"%PDF-")
        or hashlib.md5(body, usedforsecurity=False).hexdigest() != checksum[4:].lower()
    ):
        raise ValueError("Zenodo PDF bytes do not match the declared file")
    return bytes(body)


def _planned_zenodo_pdf(
    pair: PublicationPair, folder: Path
) -> tuple[Path, bytes] | None:
    for item in pair.record.files:
        name = str(item.get("key") or item.get("filename") or "")
        target = _pdf_target(folder, name)
        if target is None:
            continue
        links = item.get("links")
        if not isinstance(links, dict) or not (links.get("self") or links.get("download")):
            continue
        if target.exists():
            return None
        return target, _read_zenodo_pdf(pair.record.record_id, name, item)
    return None


def _publish_zenodo_pdf(target: Path, body: bytes) -> None:
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(
            dir=target.parent, prefix=".zenodo-pdf-", delete=False
        ) as stream:
            temporary = Path(stream.name)
            stream.write(body)
        os.link(temporary, target)
    finally:
        if temporary is not None:
            temporary.unlink()


def ensure_bibliography_row(
    pair: PublicationPair, folder: str, updated: list[str], repo_root: Path
) -> None:
    path = repo_root / BIBLIOGRAPHY
    text = read_generated_output_text(repo_root, path) or ""
    if pair.doi in text:
        return
    folder_link = f"../papers/{folder}/"
    out_lines: list[str] = []
    replaced = False
    for line in text.splitlines():
        if line.startswith("|") and folder_link in line:
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if len(cells) >= 8 and cells[0].isdigit():
                cells[4] = pair.record.title
                cells[5] = "*Zenodo*"
                cells[6] = f"[{pair.doi}](https://doi.org/{pair.doi})"
                cells[7] = f"[📁](../papers/{folder}/)"
                line = "| " + " | ".join(cells) + " |"
                replaced = True
        out_lines.append(line)
    if replaced:
        out = "\n".join(out_lines).rstrip() + "\n"
        out = refresh_bibliography_counts(out)
        write_catalog_with_identifiers(
            path, out, repo_root=repo_root, expected_previous=text
        )
        if out != text:
            updated.append(BIBLIOGRAPHY)
        return
    registry_path = repo_root / "data/work-identifiers.json"
    next_num = next_catalog_num(
        bibliography_rows_from_lines(text.splitlines()),
        registry_path,
        repo_root=repo_root,
    )
    year = (
        (pair.record.publication_date or "")[:4]
        or (pair.release.published_at or "")[:4]
        or "n.d."
    )
    typ = infer_type(pair.record) or "Paper"
    domain = infer_domain(pair) or "💻"
    row = (
        f"| {next_num} | {year} | {domain} | {typ} | {pair.record.title} | *Zenodo* | "
        f"[{pair.doi}](https://doi.org/{pair.doi}) | [📁](../papers/{folder}/) |"
    )
    if any(
        line.startswith("| # | Year |") and "| Authors |" in line
        for line in text.splitlines()
    ):
        authors = "; ".join(
            str(creator.get("name") or "").strip()
            for creator in pair.record.creators
            if creator.get("name")
        )
        row = row.rstrip() + f" {authors} |"
    lines = text.splitlines()
    insert_at = len(lines)
    in_table = False
    for idx, line in enumerate(lines):
        if line.startswith("| # | Year | Domain | Type |"):
            in_table = True
            continue
        if in_table and line.startswith("|"):
            continue
        if in_table:
            insert_at = idx
            break
    lines.insert(insert_at, row)
    out = "\n".join(lines).rstrip() + "\n"
    out = refresh_bibliography_counts(out)
    added = write_catalog_with_identifiers(
        path, out, repo_root=repo_root, expected_previous=text
    )
    updated.append(BIBLIOGRAPHY)
    if added:
        updated.append("data/work-identifiers.json")


def refresh_bibliography_counts(text: str) -> str:
    rows = []
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) >= 4 and cells[0].isdigit():
            rows.append(cells)
    if not rows:
        return text
    count = len(rows)
    text = re.sub(r"\*\*\d+\s+works\*\*", f"**{count} works**", text, count=1)
    text = re.sub(r">\s+\*\*\d+\*\*\s+works", f"> **{count}** works", text, count=1)
    type_counts = {typ: 0 for typ in TYPE_COUNTS_ORDER}
    for row in rows:
        type_counts[row[3]] = type_counts.get(row[3], 0) + 1
    summary = " · ".join(
        f"**{type_counts.get(typ, 0)}** "
        + ("Report" if typ == "Report" and type_counts.get(typ, 0) == 1 else TYPE_LABELS.get(typ, typ))
        for typ in TYPE_COUNTS_ORDER
        if type_counts.get(typ, 0)
    )
    text = re.sub(
        r"\*\*\d+\*\* Papers · \*\*\d+\*\* Presentations · \*\*\d+\*\* Books · \*\*\d+\*\* Courses · \*\*\d+\*\* Playbooks · \*\*\d+\*\* Series\w*(?: · \*\*\d+\*\* Reports?)?",
        summary,
        text,
        count=1,
    )
    # Separate bibliography entries can share one indexed paper folder.
    indexed_folders = {
        match.group(1)
        for row in rows
        if len(row) > 7
        for match in re.finditer(r"\.\./papers/(\d{4}_[^)/]+)/?", row[7])
    }
    text = re.sub(
        r"\*\*\d+\*\*\s+indexed paper folders",
        f"**{len(indexed_folders)}** indexed paper folders",
        text,
        count=1,
    )
    return text


def _paper_metadata_index_payload(
    pair: PublicationPair, folder: str, repo_root: Path
) -> dict[str, Any]:
    data = _read_metadata_object(repo_root / PAPER_METADATA)
    existing = data.get(folder, {})
    if not isinstance(existing, dict):
        raise ValueError(f"paper metadata entry must be an object: {folder}")
    year, topic = folder.split("_", 1)
    owned = {
        "year": year,
        "topic": topic,
        "name": pair.record.title,
        "description": pair.record.description,
        "authors": creator_names(pair.record),
        "abstract": pair.record.description,
        "keywords": pair.record.keywords,
        "doi": pair.doi,
        "github_release_url": pair.github_release_url,
    }
    for field, provenance in (
        ("abstract", "abstract_provenance"),
        ("keywords", "keywords_provenance"),
    ):
        if provenance in existing and existing.get(field) != owned[field]:
            raise ValueError(
                f"{folder}: changing {field} requires explicit provenance review"
            )
    data[folder] = {**existing, **owned}
    return data


def update_paper_metadata_index(
    pair: PublicationPair, folder: str, updated: list[str], repo_root: Path
) -> None:
    path = repo_root / PAPER_METADATA
    data = _paper_metadata_index_payload(pair, folder, repo_root)
    _write_if_changed(
        path, json.dumps(data, indent=2, ensure_ascii=False) + "\n", updated, repo_root
    )


def update_papers_readme(
    folder: str, pair: PublicationPair, updated: list[str], repo_root: Path
) -> None:
    path = repo_root / "papers" / "README.md"
    text = _safe_read(path)
    if not text:
        return
    if f"]({folder}/)" not in text:
        lines = text.splitlines()
        rows = [index for index, line in enumerate(lines) if re.match(r"\| \d+ \|", line)]
        next_num = len(rows) + 1
        year, topic = folder.split("_", 1)
        has_local_pdf = any(
            file.suffix.lower() == ".pdf" and file.is_file() and not file.is_symlink()
            for file in (path.parent / folder).iterdir()
        )
        pdf = "✅" if has_local_pdf else "—"
        row = f"| {next_num} | [{folder}]({folder}/) | {pdf} | {year} | {topic} |"
        insert_at = rows[-1] + 1 if rows else next(
            (index for index, line in enumerate(lines) if line.startswith("## Scripts")),
            len(lines),
        )
        if insert_at < len(lines) and lines[insert_at].strip():
            lines.insert(insert_at, "")
        lines.insert(insert_at, row)
        text = "\n".join(lines).rstrip() + "\n"
    count = len([line for line in text.splitlines() if re.match(r"\| \d+ \|", line)])
    text = re.sub(r"## Papers \(\d+\)", f"## Papers ({count})", text)
    _write_if_changed(path, text, updated, repo_root)


def update_papers_agents(updated: list[str], repo_root: Path) -> None:
    path = repo_root / "papers" / "AGENTS.md"
    text = _safe_read(path)
    if not text:
        return
    text = re.sub(
        r"for \d+ publications",
        "for bibliography entries with in-tree documentation",
        text,
    )
    text = re.sub(
        r"\(\d+ entries as of [^)]+\)",
        "; current folder/export counts live in [`../reports/current_counts.md`](../reports/current_counts.md)",
        text,
    )
    text = re.sub(
        r"README\.md present \| \d+/\d+ folders[^|]*",
        "README.md present | required per folder; current coverage is generated in [`../reports/current_counts.md`](../reports/current_counts.md) ",
        text,
    )
    text = re.sub(
        r"AGENTS\.md present \| \d+/\d+",
        "AGENTS.md present | required per folder",
        text,
    )
    text = re.sub(
        r"SKILL\.md present \| \d+/\d+", "SKILL.md present | required per folder", text
    )
    _write_if_changed(path, text, updated, repo_root)


def update_software_row(
    pair: PublicationPair, folder: str, updated: list[str], repo_root: Path
) -> None:
    path = repo_root / SOFTWARE
    text = _safe_read(path)
    if not text:
        return
    repo_url = f"https://github.com/{pair.github_repo}"
    out_lines = []
    changed = False
    for line in text.splitlines():
        if line.startswith("| [") and f"]({repo_url})" in line:
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if len(cells) == 5:
                desc = cells[1]
                additions = []
                if pair.record.doi_url not in desc:
                    additions.append(f"[Zenodo]({pair.record.doi_url})")
                paper_link = f"[📄](../papers/{folder}/)"
                if paper_link not in desc:
                    additions.append(paper_link)
                if additions:
                    desc = desc.rstrip()
                    desc += " · " + " · ".join(additions)
                    cells[1] = desc
                    line = "| " + " | ".join(cells) + " |"
                    changed = True
        out_lines.append(line)
    if changed:
        _write_if_changed(
            path, "\n".join(out_lines).rstrip() + "\n", updated, repo_root
        )


def apply_publication_pair(
    pair: PublicationPair,
    *,
    repo_root: Path = REPO_ROOT,
    download_files: bool = True,
    folder: str | None = None,
    refresh_docs: bool = False,
) -> AppliedPublication:
    folder = folder or folder_for_pair(pair, repo_root)
    papers = repo_root / "papers"
    folder_path = papers / folder
    if (
        Path(folder).name != folder
        or folder in {".", ".."}
        or folder_path.is_symlink()
        or papers.is_symlink()
    ):
        raise ValueError("Publication folder must be a real direct child of papers")
    created = not folder_path.exists()
    # Validate all existing JSON/provenance before touching README/CFF or metadata.
    _read_metadata_object(folder_path / "metadata.json")
    _paper_metadata_index_payload(pair, folder, repo_root)
    pdf = _planned_zenodo_pdf(pair, folder_path) if download_files else None
    updated: list[str] = []
    folder_path.mkdir(parents=True, exist_ok=True)
    if pdf is not None:
        target, body = pdf
        _publish_zenodo_pdf(target, body)
        updated.append(str(target.relative_to(repo_root.resolve())))

    if created:
        _write_if_changed(
            folder_path / "README.md", render_readme(pair, folder), updated, repo_root
        )
        _write_if_changed(
            folder_path / "AGENTS.md", render_agents(pair), updated, repo_root
        )
        _write_if_changed(
            folder_path / "SKILL.md", render_skill(pair, folder), updated, repo_root
        )
        _write_if_changed(
            folder_path / "CITATION.cff", render_citation(pair), updated, repo_root
        )
    elif refresh_docs:
        _write_if_changed(
            folder_path / "README.md", render_readme(pair, folder), updated, repo_root
        )
        _write_if_changed(
            folder_path / "AGENTS.md", render_agents(pair), updated, repo_root
        )
        _write_if_changed(
            folder_path / "SKILL.md", render_skill(pair, folder), updated, repo_root
        )
        _write_if_changed(
            folder_path / "CITATION.cff", render_citation(pair), updated, repo_root
        )
    else:
        update_existing_readme(folder_path / "README.md", pair, updated, repo_root)
        update_existing_citation(folder_path / "CITATION.cff", pair, updated, repo_root)

    update_metadata_json(folder_path / "metadata.json", pair, updated, repo_root)
    ensure_bibliography_row(pair, folder, updated, repo_root)
    update_paper_metadata_index(pair, folder, updated, repo_root)
    update_papers_readme(folder, pair, updated, repo_root)
    update_papers_agents(updated, repo_root)
    update_software_row(pair, folder, updated, repo_root)
    return AppliedPublication(
        doi=pair.doi, folder=folder, created=created, updated_files=tuple(updated)
    )


def _report_release_objects(
    payload: dict[str, Any],
) -> list[tuple[str, dict[str, Any]]]:
    releases = [
        (f"/github_releases/{i}/body", release)
        for i, release in enumerate(payload.get("github_releases", []))
    ]
    releases.extend(
        (f"/pairs/{i}/release/body", pair["release"])
        for i, pair in enumerate(payload.get("pairs", []))
        if isinstance(pair, dict) and isinstance(pair.get("release"), dict)
    )
    return releases


def redact_report_release_bodies(payload: dict[str, Any]) -> dict[str, Any]:
    """Project upstream prose safely without changing observation/apply receipts."""
    projected = deepcopy(payload)
    for _, release in _report_release_objects(projected):
        _release_body_redaction(release)
        body = release.get("body", "")
        redacted = redact_local_paths(body)
        if body != redacted:
            release["body"] = redacted
            # Cached prose can expose another path under a broader detector.
            # Its existing hash still binds the original upstream body.
            if release.get("body_redaction") is None:
                release["body_redaction"] = {
                    "policy": "local-filesystem-paths-v1",
                    "source_sha256": hashlib.sha256(body.encode("utf-8")).hexdigest(),
                }
    return projected


def redact_report_local_paths(path: Path) -> bool:
    """Redact an existing report without fetching, reclassifying, or re-attesting."""
    payload = json.loads(path.read_text(encoding="utf-8"))
    if (
        not isinstance(payload, dict)
        or payload.get("source") != "GitHub Releases API + Zenodo Records API"
    ):
        raise ValueError("Unexpected paired publication report source")
    projected = redact_report_release_bodies(payload)
    if projected == payload:
        return False
    path.write_text(
        json.dumps(projected, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return True


def write_report(
    path: Path,
    *,
    owners: list[str],
    releases: list[GitHubRelease],
    records: list[ZenodoRecord],
    pairs: list[PublicationPair],
    actions: list[SyncAction],
    warnings: list[str],
    applied: list[AppliedPublication] | None = None,
    classification_cache: dict[str, Any] | None = None,
    previous_report: dict[str, Any] | None = None,
    live_scan: dict[str, Any] | None = None,
    explicit_zenodo_record_ids: list[int] | None = None,
    repo_root: Path | None = None,
) -> None:
    if explicit_zenodo_record_ids is not None:
        _explicit_ids_for_records(explicit_zenodo_record_ids, records)
    explicit_previous = previous_report is not None
    generated_at = generated_timestamp()

    def applied_payload(item: AppliedPublication) -> dict[str, Any]:
        result: dict[str, Any] = {
            "doi": item.doi,
            "folder": item.folder,
            "created": item.created,
            "updated_files": list(item.updated_files),
        }
        if item.action is None:
            return result
        action_sha256 = _action_sha256(item.action)
        result["action"] = item.action
        result["provenance"] = {
            "action_sha256": action_sha256,
            "metadata_path": item.metadata_path,
            "metadata_sha256": item.metadata_sha256,
            "applied_at": generated_at,
            "approval": {
                "decision": "approved",
                "approved_by": "sync_paired_publications --apply",
                "approved_at": generated_at,
                "action_sha256": action_sha256,
            },
        }
        return result

    # A scan is an observation, not a new apply. Preserve existing exact
    # receipts byte-for-byte instead of erasing them or minting new approvals.
    # The report check still validates their provenance and current metadata.
    preserved: list[dict[str, Any]] = []
    if applied is None:
        if previous_report is None and path.is_file():
            previous_report = json.loads(path.read_text(encoding="utf-8"))
        if previous_report is not None:
            if not isinstance(previous_report, dict):
                raise ValueError("previous report must be an object")
            prior = previous_report.get("applied", [])
            if not isinstance(prior, list):
                raise ValueError("previous report applied receipts must be a list")
            current_actions = [action.to_dict() for action in actions]
            preserved = [
                item
                for item in prior
                if isinstance(item, dict) and item.get("action") in current_actions
            ]

    payload = {
        "generated_at": generated_at,
        "source": "GitHub Releases API + Zenodo Records API",
        "owners": owners,
        "counts": {
            "github_releases": len(releases),
            "zenodo_records": len(records),
            "pairs": len(pairs),
            "strong_pairs": sum(1 for pair in pairs if pair.confidence == "strong"),
            "software_cataloged": sum(
                1 for action in actions if action.action_type == "software_cataloged"
            ),
            "already_reviewed": sum(
                1 for action in actions if action.action_type == "already_reviewed"
            ),
            "needs_review": sum(
                1 for action in actions if action.action_type == "needs_review"
            ),
            "create_new": sum(
                1 for action in actions if action.action_type == "create_new"
            ),
            "update_existing": sum(
                1 for action in actions if action.action_type == "update_existing"
            ),
        },
        "warnings": warnings,
        "actions": [action.to_dict() for action in actions],
        "pairs": [pair.to_dict() for pair in pairs],
        "github_releases": [release.to_dict() for release in releases],
        "zenodo_records": [record.to_dict() for record in records],
        "applied": preserved
        if applied is None
        else [applied_payload(item) for item in applied],
    }
    if explicit_zenodo_record_ids is not None:
        payload["explicit_zenodo_record_ids"] = list(explicit_zenodo_record_ids)
    if live_scan is not None:
        payload["live_scan"] = live_scan
    if classification_cache is not None:
        payload["classification_cache"] = classification_cache
    payload = redact_report_release_bodies(payload)
    if (
        explicit_previous
        and isinstance(previous_report, dict)
        and isinstance(previous_report.get("source_observations"), dict)
        and previous_report.get("github_releases") == payload["github_releases"]
        and previous_report.get("zenodo_records") == payload["zenodo_records"]
    ):
        payload["source_observations"] = deepcopy(
            previous_report["source_observations"]
        )
    # Once a link is filtered, its public edition alone cannot distinguish a
    # change to the hidden identifier. Never replace a live digest on replay.
    if explicit_previous:
        if "observed_edition_sha256" in previous_report:
            payload["observed_edition_sha256"] = previous_report["observed_edition_sha256"]
    elif records:
        payload["observed_edition_sha256"] = {
            record.record_id: publication_edition_sha256(record) for record in records
        }
    payload = project_pairing_report(payload, public_repositories(repo_root or REPO_ROOT))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


def latest_report(repo_root: Path = REPO_ROOT) -> Path | None:
    reports = sorted((repo_root / "reports").glob("paired_publications_*.json"))
    return reports[-1] if reports else None


def display_report_path(path: Path, repo_root: Path = REPO_ROOT) -> str:
    """Return a compact report path without assuming it lives under the repo."""
    try:
        return str(path.relative_to(repo_root))
    except ValueError:
        return str(path)


def check_report(repo_root: Path = REPO_ROOT, *, path: Path | None = None) -> None:
    path = path if path is not None else latest_report(repo_root)
    if path is None:
        raise SystemExit("Missing paired publication report")
    payload = current_pairing_report(json.loads(path.read_text(encoding="utf-8")))
    if payload.get("source") != "GitHub Releases API + Zenodo Records API":
        raise SystemExit("Paired publication report has unexpected source")
    if "actions" not in payload or "pairs" not in payload or "counts" not in payload:
        raise SystemExit("Paired publication report missing required keys")
    for pointer, release in _report_release_objects(payload):
        if contains_local_paths(release.get("body", "")):
            raise SystemExit(
                f"Paired publication report local filesystem path at {pointer}"
            )
    if "explicit_zenodo_record_ids" in payload:
        try:
            _explicit_ids_for_records(
                payload["explicit_zenodo_record_ids"],
                zenodo_records_from_payload(payload),
            )
        except ValueError as exc:
            raise SystemExit(
                f"Paired publication report explicit record declaration: {exc}"
            ) from exc
    warnings = payload.get("warnings")
    if warnings:
        raise SystemExit(f"Paired publication report has API warnings: {len(warnings)}")
    actions = payload.get("actions")
    if not isinstance(actions, list):
        raise SystemExit("Paired publication report actions must be a list")
    counts = payload.get("counts")
    if not isinstance(counts, dict):
        raise SystemExit("Paired publication report counts must be an object")
    for action_type in (
        "create_new",
        "update_existing",
        "needs_review",
        "already_reviewed",
        "software_cataloged",
    ):
        actual = sum(
            1
            for action in actions
            if isinstance(action, dict) and action.get("action_type") == action_type
        )
        expected = counts.get(action_type, 0)
        if expected != actual:
            raise SystemExit(
                f"Paired publication report count mismatch for {action_type}: {expected} != {actual}"
            )
    cache_block = payload.get("classification_cache")
    if cache_block is not None:
        cache = classification_cache_from_payload(payload)
        if cache is None:
            raise SystemExit(
                "Paired publication report has a malformed classification_cache block"
            )
        if cache.inputs != classification_inputs(repo_root):
            print(
                "note: paired publication report classification_cache inputs have drifted from the "
                "current bibliography/decision-log hashes; the next scan re-derives already_reviewed "
                "from full state",
                file=sys.stderr,
            )
    existing_dois = {
        row["doi"] for row in parse_bibliography_rows(repo_root) if row.get("doi")
    }
    applied_created_dois = {
        str(item.get("doi") or "")
        for item in payload.get("applied", [])
        if isinstance(item, dict) and item.get("created") is True
    }
    stale_create = [
        str(action.get("doi"))
        for action in actions
        if isinstance(action, dict)
        and action.get("action_type") == "create_new"
        and str(action.get("doi") or "") in existing_dois
        and str(action.get("doi") or "") not in applied_created_dois
    ]
    if stale_create:
        joined = ", ".join(stale_create)
        raise SystemExit(
            f"Paired publication report has stale create_new actions for existing DOIs: {joined}"
        )
    applied = payload.get("applied", [])
    if not isinstance(applied, list):
        raise SystemExit("Paired publication report applied receipts must be a list")
    for action in actions:
        if (
            not isinstance(action, dict)
            or action.get("action_type") != "update_existing"
            or str(action.get("confidence") or "").casefold() != "strong"
        ):
            continue
        matching = [
            receipt
            for receipt in applied
            if isinstance(receipt, dict) and receipt.get("action") == action
        ]
        if matching and (
            len(matching) != 1
            or not _verified_applied_update_receipt(
                matching[0],
                SyncAction(
                    action_type=str(action.get("action_type") or ""),
                    doi=str(action.get("doi") or ""),
                    title=str(action.get("title") or ""),
                    confidence=str(action.get("confidence") or ""),
                    reason=str(action.get("reason") or ""),
                    github_repo=str(action.get("github_repo") or ""),
                    github_release_url=str(action.get("github_release_url") or ""),
                    zenodo_record_url=str(action.get("zenodo_record_url") or ""),
                    release_tag=str(action.get("release_tag") or ""),
                    folder=str(action.get("folder") or ""),
                ),
                repo_root=repo_root,
                require_current_metadata=False,
            )
        ):
            raise SystemExit(
                "Paired publication report has an unverifiable applied strong update receipt"
            )
    print(f"checked paired publication report ({path.relative_to(repo_root)})")


def parse_owners(raw: str, include_aii: bool) -> list[str]:
    owners = [item.strip() for item in raw.split(",") if item.strip()]
    if include_aii and AII_OWNER not in owners:
        owners.append(AII_OWNER)
    return owners or list(DEFAULT_OWNERS)


def load_cached_scan_payload(
    path: Path, *, force: bool = False
) -> tuple[list[GitHubRelease], list[ZenodoRecord]]:
    releases, records, _explicit_ids, _payload = _load_cached_scan_with_explicit_ids(
        path, force=force
    )
    return releases, records


def _load_cached_scan_with_explicit_ids(
    path: Path, *, force: bool = False
) -> tuple[list[GitHubRelease], list[ZenodoRecord], list[int] | None, dict[str, Any]]:
    """Reuse a prior pairing scan's fetched releases and records.

    Freshness keys on the source report's ``generated_at`` date, not file
    presence: an older report is refused unless ``force``. A warned scan is
    always refused -- cache validation must not bless a scan that saw API
    errors.
    """
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise SystemExit(
            f"Cannot reuse cached scan payload from {path}: {exc}"
        ) from exc
    if payload.get("source") != "GitHub Releases API + Zenodo Records API":
        raise SystemExit(
            f"Cannot reuse cached scan payload from {path}: unexpected report source"
        )
    warnings = payload.get("warnings")
    if warnings:
        raise SystemExit(
            f"Refusing cached scan payload from {path}: {len(warnings)} API warning(s); rerun the live scan"
        )
    generated_at = str(payload.get("generated_at") or "")
    today = dt.datetime.now(dt.timezone.utc).date().isoformat()
    if generated_at[:10] != today and not force:
        raise SystemExit(
            f"Cached scan payload {path} is not same-day (generated_at {generated_at}); "
            "pass --force to reuse it anyway"
        )
    try:
        releases = github_releases_from_payload(payload)
        records = zenodo_records_from_payload(payload)
        explicit_ids = (
            _explicit_ids_for_records(payload["explicit_zenodo_record_ids"], records)
            if "explicit_zenodo_record_ids" in payload
            else None
        )
        return releases, records, explicit_ids, payload
    except ValueError as exc:
        raise SystemExit(
            f"Cannot reuse cached scan payload from {path}: {exc}"
        ) from exc


def classification_cache_from_report(
    repo_root: Path = REPO_ROOT,
) -> ClassificationCache | None:
    """Load the latest report's classification cache when its inputs still match disk.

    A missing, unreadable, or hash-drifted cache returns ``None`` so the caller
    runs the full classification -- drift is surfaced by the fallback, never
    absorbed.
    """
    path = latest_report(repo_root)
    if path is None:
        return None
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except OSError, ValueError:
        return None
    cache = classification_cache_from_payload(payload)
    if cache is None or cache.inputs != classification_inputs(repo_root):
        return None
    return cache


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Runbook: docs/operations/publication-sync.md",
    )
    parser.add_argument(
        "--post-deploy", action="store_true",
        help="Bind a full live dry run to a clean deployed revision for exact release review",
    )
    parser.add_argument(
        "--apply", action="store_true", help="Apply strong create/update actions"
    )
    parser.add_argument(
        "--zenodo-record",
        action="append",
        type=_positive_zenodo_record_id,
        default=[],
        help="Include an exact Zenodo record ID (repeatable, at most 20 unique IDs; no crawl)",
    )
    parser.add_argument(
        "--owners", default="docxology", help="Comma-separated GitHub owners to scan"
    )
    parser.add_argument(
        "--include-aii", action="store_true", help="Also scan ActiveInferenceInstitute"
    )
    parser.add_argument(
        "--since", help="Only consider GitHub releases published on/after YYYY-MM-DD"
    )
    parser.add_argument(
        "--report", help="Report path (default: reports/paired_publications_DATE.json)"
    )
    parser.add_argument(
        "--no-download-files",
        action="store_true",
        help="Do not download Zenodo PDFs during apply",
    )
    parser.add_argument(
        "--check", action="store_true", help="Validate the latest cached report"
    )
    parser.add_argument(
        "--redact-local-paths",
        action="store_true",
        help="Redact captured release-body paths in --report without fetching or changing observation/apply receipts",
    )
    parser.add_argument(
        "--cache-reports",
        action="store_true",
        help="Reuse the latest same-day report's GitHub releases and Zenodo records instead of re-fetching",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="With --cache-reports: accept a source report that is not same-day",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    live_scan = None
    if args.post_deploy:
        if (
            not args.report or args.apply or args.cache_reports or args.since
            or args.zenodo_record or args.check or args.redact_local_paths
            or parse_owners(args.owners, args.include_aii) != [*DEFAULT_OWNERS, AII_OWNER]
        ):
            parser.error("--post-deploy requires a full live dry run with --include-aii and --report")
        source = {"source_commit": source_commit(REPO_ROOT), **source_worktree_state(REPO_ROOT)}
        if not source["source_worktree_clean"] or any(
            not re.fullmatch("[0-9a-f]{40}", source[key]) for key in ("source_commit", "source_tree_sha")
        ):
            parser.error("--post-deploy requires a clean Git revision")
        live_scan = {**source, "started_at": dt.datetime.now(dt.timezone.utc).isoformat()}
    requested_ids = sorted(set(args.zenodo_record))
    if len(requested_ids) > MAX_EXPLICIT_ZENODO_RECORDS:
        parser.error("--zenodo-record accepts at most 20 unique IDs")
    if requested_ids and (args.check or args.redact_local_paths):
        parser.error("--zenodo-record is only valid for live intake or cached replay")
    explicit_ids = requested_ids or None
    if args.redact_local_paths:
        if not args.report or args.apply or args.check or args.cache_reports:
            parser.error(
                "--redact-local-paths requires --report and cannot combine with --apply, --check, or --cache-reports"
            )
        path = Path(args.report)
        if not path.is_absolute():
            path = REPO_ROOT / path
        changed = redact_report_local_paths(path)
        print(
            f"{'redacted' if changed else 'already safe'} {display_report_path(path)}"
        )
        return 0
    if args.check:
        check_report()
        return 0
    owners = parse_owners(args.owners, args.include_aii)
    report = Path(args.report) if args.report else report_path_for_today()
    if not report.is_absolute():
        report = REPO_ROOT / report

    cached_observation = None
    if args.cache_reports:
        source = Path(args.report) if args.report else latest_report(REPO_ROOT)
        if source is None or not Path(source).exists():
            raise SystemExit(
                "--cache-reports found no paired publication report to reuse"
            )
        releases, records, inherited_ids, cached_observation = (
            _load_cached_scan_with_explicit_ids(Path(source), force=args.force)
        )
        if requested_ids or inherited_ids is not None:
            explicit_ids = sorted(set(requested_ids + (inherited_ids or [])))
            try:
                _explicit_ids_for_records(explicit_ids, records)
            except ValueError as exc:
                raise SystemExit(
                    f"Cannot reuse explicit cached Zenodo record: {exc}"
                ) from exc
        github_warnings: list[str] = []
        zenodo_warnings: list[str] = []
        print(f"reusing cached scan payload from {display_report_path(Path(source))}")
    else:
        releases, github_warnings = fetch_github_releases(owners, since=args.since)
        records, zenodo_warnings = fetch_zenodo_records()
        if requested_ids:
            records, explicit_warnings = _include_explicit_zenodo_records(
                records, requested_ids
            )
            zenodo_warnings.extend(explicit_warnings)
    if args.cache_reports and args.since:
        releases = [
            release
            for release in releases
            if _date_at_or_after(release.published_at, args.since)
        ]
    pairs = find_publication_pairs(releases, records)
    already_reviewed_entries: list[PairFingerprintEntry] = []
    actions = build_sync_actions(
        pairs,
        cache=classification_cache_from_report(REPO_ROOT),
        cached_observation=cached_observation,
        already_reviewed_entries=already_reviewed_entries,
    )
    warnings = [*github_warnings, *zenodo_warnings]
    applied: list[AppliedPublication] = []
    changed = False

    if warnings:
        for warning in warnings:
            print(f"warning: {warning}", file=sys.stderr)
        raise SystemExit(
            f"Refusing to write paired publication report with API warnings: {len(warnings)}"
        )

    if args.apply:
        for action, pair in ordered_apply_pairs(actions, pairs):
            item = apply_publication_pair(
                pair,
                download_files=not args.no_download_files,
                folder=action.folder,
                refresh_docs=action.reason.startswith("same title and GitHub"),
            )
            item = attest_applied_publication(item, action)
            applied.append(item)
            changed = changed or bool(item.updated_files)
        if changed:
            write_report(
                report,
                owners=owners,
                releases=releases,
                records=records,
                pairs=pairs,
                actions=actions,
                warnings=warnings,
                applied=applied,
                classification_cache=classification_cache_payload(
                    already_reviewed_entries
                ),
                explicit_zenodo_record_ids=explicit_ids,
                previous_report=cached_observation,
            )

    if live_scan is not None and source != {
        "source_commit": source_commit(REPO_ROOT), **source_worktree_state(REPO_ROOT)
    }:
        raise SystemExit("The deployed source changed during the live scan")
    write_report(
        report,
        live_scan=live_scan,
        owners=owners,
        releases=releases,
        records=records,
        pairs=pairs,
        actions=actions,
        warnings=warnings,
        applied=applied if args.apply else None,
        classification_cache=classification_cache_payload(already_reviewed_entries),
        explicit_zenodo_record_ids=explicit_ids,
        previous_report=cached_observation,
    )
    print(
        f"wrote {display_report_path(report)}: "
        f"{len(pairs)} pairs, "
        f"{sum(1 for action in actions if action.action_type == 'create_new')} new, "
        f"{sum(1 for action in actions if action.action_type == 'update_existing')} updates, "
        f"{sum(1 for action in actions if action.action_type == 'needs_review')} needs review, "
        f"{sum(1 for action in actions if action.action_type == 'already_reviewed')} already reviewed, "
        f"{sum(1 for action in actions if action.action_type == 'software_cataloged')} software cataloged"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
