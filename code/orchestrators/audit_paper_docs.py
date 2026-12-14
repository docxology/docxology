#!/usr/bin/env python3
"""Validate paper folder README.md/AGENTS.md documentation (read-only).

Every directory under ``papers/`` must carry a complete, manifest-owned,
evergreen README.md and AGENTS.md. The audit never writes: it reports issue
codes/messages on stdout and exits non-zero when any problem is found.
``--json`` emits a stable ``PaperDocsAudit.v1`` report instead of the text
summary.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import docxology_tools  # noqa: E402,F401  (canonical bootstrap: code/src + code/orchestrators onto sys.path)

from docxology_tools.biblio_table import iter_bibliography_rows  # noqa: E402

SCHEMA_VERSION = "PaperDocsAudit.v1"

REPO_ROOT = Path(__file__).resolve().parents[2]
PAPERS_DIR = "papers"
MANIFEST_REL = "papers/generated-documents.json"
CATALOG_REL = "papers/paper_metadata.json"
BIBLIOGRAPHY_REL = "pages/BIBLIOGRAPHY.md"

COUNT_SIGNPOSTS = (
    "../../reports/current_counts.md",
    "../../data/current-counts.json",
)

README_HEADINGS = (
    "## Abstract",
    "## Keywords",
    "## Methods",
    "## Key Findings",
    "## Artifacts",
    "## Citation",
    "## Related",
)
AGENTS_HEADINGS = (
    "## Agent Roles",
    "## Extraction Log",
    "## Cross-References",
    "## Repository Context",
)

README_LINE_LIMIT = 160
AGENTS_LINE_LIMIT = 140

# Repository-global totals only. Paper-specific counts (e.g. "819 papers" or
# "943 artworks") are legitimate findings and must not match these patterns.
VOLATILE_TOTAL_PATTERNS = (
    re.compile(
        r"\b(?:253|252|250|235|232|156|9,030|9030|1,250|1250)\b\s+"
        r"(?:works?|paper folders?|papers?|images?|publications?|extractions?|"
        r"image galleries?|URLs?)",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:full-text|image gallery|extracted image|publication skill)s?\s*"
        r"[:=]?\s*(?:253|252|250|235|232|156|9,030|9030|1,250|1250)\b",
        re.IGNORECASE,
    ),
)

NUMERIC_YEAR = re.compile(r"^\d{4}$")
DOI_PATTERN = re.compile(r"10\.\d{4,9}/[-._;()/:A-Z0-9]+", re.IGNORECASE)
DOI_TRAILING = ".,;:)]}`'\""


def _issue(code: str, message: str) -> dict[str, str]:
    return {"code": code, "message": message}


def _load_json_object(
    path: Path, display: str
) -> tuple[dict[str, Any] | None, list[dict[str, str]]]:
    """Load a JSON object, converting every expected failure into issues."""
    if not path.is_file():
        return None, [_issue("missing_input", f"{display} is missing")]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        detail = getattr(exc, "msg", str(exc))
        return None, [_issue("invalid_input", f"{display} is not valid JSON: {detail}")]
    if not isinstance(data, dict):
        return None, [_issue("invalid_input", f"{display} must contain a JSON object")]
    return data, []


def _normalize_doc_path(raw: str) -> str:
    value = raw.strip().replace("\\", "/")
    while value.startswith("./"):
        value = value[2:]
    if value.startswith(PAPERS_DIR + "/"):
        value = value[len(PAPERS_DIR) + 1 :]
    return value


def _manifest_paths(manifest: dict[str, Any]) -> tuple[set[str], list[dict[str, str]]]:
    """Accept both bare string entries and {path: ...} manifest entries."""
    documents = manifest.get("documents")
    if not isinstance(documents, list):
        return set(), [
            _issue(
                "invalid_input",
                f"{MANIFEST_REL} must contain a documents list",
            )
        ]
    paths: set[str] = set()
    for entry in documents:
        if isinstance(entry, str):
            paths.add(_normalize_doc_path(entry))
        elif isinstance(entry, dict) and isinstance(entry.get("path"), str):
            paths.add(_normalize_doc_path(entry["path"]))
    return paths, []


def _read_text(path: Path, display: str) -> tuple[str | None, list[dict[str, str]]]:
    try:
        return path.read_text(encoding="utf-8"), []
    except (OSError, UnicodeDecodeError) as exc:
        return None, [
            _issue("unreadable_document", f"{display} could not be read: {exc}")
        ]


def _non_empty_lines(text: str) -> int:
    return sum(1 for line in text.splitlines() if line.strip())


def _section(text: str, heading: str) -> str | None:
    """Return the body of a level-two section, or None when it is absent."""
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if line.rstrip() == heading:
            body: list[str] = []
            for following in lines[index + 1 :]:
                if following.startswith("## ") or following.startswith("# "):
                    break
                body.append(following)
            return "\n".join(body)
    return None


def _normalized(text: str) -> str:
    return " ".join(text.split()).casefold()


def _mentions(text: str, needle: str) -> bool:
    return bool(needle) and _normalized(needle) in _normalized(text)


def _mentions_title(text: str, identity: dict[str, Any]) -> bool:
    candidates = [identity["title"], *identity["alternative_titles"]]
    return any(_mentions(text, candidate) for candidate in candidates if candidate)


def _mentions_doi_value(text: str, doi: str) -> bool:
    haystack = text.casefold()
    return doi.casefold() in haystack or doi.replace("/", "%2F").casefold() in haystack


def _mentions_doi(text: str, identity: dict[str, Any]) -> bool:
    candidates = [identity["doi"], *identity["alternative_dois"]]
    return any(_mentions_doi_value(text, doi) for doi in candidates if doi)


def _expected_title(identity: dict[str, Any]) -> str:
    if identity["title"]:
        return identity["title"]
    return identity["alternative_titles"][0] if identity["alternative_titles"] else ""


def _expected_doi(identity: dict[str, Any]) -> str:
    if identity["doi"]:
        return identity["doi"]
    return identity["alternative_dois"][0] if identity["alternative_dois"] else ""


def _identity_issues(
    text: str, identity: dict[str, Any], label: str, *, include_doi: bool = True
) -> list[dict[str, str]]:
    issues: list[dict[str, str]] = []
    title = _expected_title(identity)
    if title and not _mentions_title(text, identity):
        issues.append(
            _issue(
                "missing_title",
                f"{label} does not mention expected title '{title}'",
            )
        )
    doi = _expected_doi(identity)
    if include_doi and doi and not _mentions_doi(text, identity):
        issues.append(
            _issue("missing_doi", f"{label} does not mention expected DOI '{doi}'")
        )
    return issues


def _heading_issues(
    text: str, headings: tuple[str, ...], label: str
) -> list[dict[str, str]]:
    lines = {line.rstrip() for line in text.splitlines()}
    return [
        _issue(
            "missing_heading",
            f"{label} is missing required heading '{heading}'",
        )
        for heading in headings
        if heading not in lines
    ]


def _signpost_issues(
    text: str, label: str, section_heading: str
) -> list[dict[str, str]]:
    issues: list[dict[str, str]] = []
    body = _section(text, section_heading)
    for signpost in COUNT_SIGNPOSTS:
        if signpost not in text:
            issues.append(
                _issue(
                    "missing_signpost",
                    f"{label} is missing required signpost '{signpost}'",
                )
            )
        elif body is not None and signpost not in body:
            issues.append(
                _issue(
                    "signpost_misplaced",
                    f"{label} must repeat '{signpost}' in '{section_heading}'",
                )
            )
    return issues


def _hardcoded_total_issues(text: str, label: str) -> list[dict[str, str]]:
    seen: list[str] = []
    for pattern in VOLATILE_TOTAL_PATTERNS:
        for match in pattern.finditer(text):
            snippet = " ".join(match.group(0).split())
            if snippet not in seen:
                seen.append(snippet)
    return [
        _issue(
            "hardcoded_total",
            f"{label} hardcodes a volatile repository total: '{snippet}'",
        )
        for snippet in seen
    ]


def _metadata(
    folder_dir: Path, display: str
) -> tuple[dict[str, Any], list[dict[str, str]]]:
    path = folder_dir / "metadata.json"
    if not path.is_file():
        return {}, [_issue("missing_metadata", f"{display} is missing")]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        detail = getattr(exc, "msg", str(exc))
        return {}, [
            _issue("invalid_metadata", f"{display} is not valid JSON: {detail}")
        ]
    if not isinstance(data, dict):
        return {}, [_issue("invalid_metadata", f"{display} must contain a JSON object")]
    return data, []


def _extract_doi(value: str) -> str:
    match = DOI_PATTERN.search(value or "")
    return match.group(0).rstrip(DOI_TRAILING) if match else ""


def _bibliography_index(
    path: Path,
) -> tuple[dict[str, dict[str, str]], list[dict[str, str]]]:
    """Index folder-linked bibliography rows; the first row is the authority."""
    if not path.is_file():
        return {}, []
    index: dict[str, dict[str, str]] = {}
    try:
        for row in iter_bibliography_rows(path):
            folder = row.folder
            if not folder or folder in index:
                continue
            index[folder] = {
                "title": row.title.strip(),
                "doi": _extract_doi(row.link_cell),
                "year": row.year.strip(),
            }
    except (OSError, UnicodeDecodeError) as exc:
        return {}, [
            _issue(
                "invalid_input",
                f"{BIBLIOGRAPHY_REL} could not be read: {exc}",
            )
        ]
    return index, []


def _identity(
    metadata: dict[str, Any],
    folder_catalog: dict[str, Any],
    bibliography_entry: dict[str, str] | None,
) -> dict[str, Any]:
    """Resolve title/DOI/year; pages/BIBLIOGRAPHY.md is the citation authority."""
    metadata_title = str(metadata.get("title") or "").strip()
    catalog_title = str(
        folder_catalog.get("name") or folder_catalog.get("topic") or ""
    ).strip()
    metadata_doi = str(metadata.get("doi") or "").strip()
    catalog_doi = str(folder_catalog.get("doi") or "").strip()
    if bibliography_entry:
        title = bibliography_entry["title"].strip()
        doi = bibliography_entry["doi"].strip()
        year = bibliography_entry["year"].strip()
        alternative_titles = [
            value
            for value in (metadata_title, catalog_title)
            if value and _normalized(value) != _normalized(title)
        ]
        alternative_dois = [
            value
            for value in (metadata_doi, catalog_doi)
            if value and value.casefold() != doi.casefold()
        ]
    else:
        title = metadata_title or catalog_title
        doi = metadata_doi or catalog_doi
        year = ""
        alternative_titles = []
        alternative_dois = []
    return {
        "title": title,
        "doi": doi,
        "year": year,
        "alternative_titles": alternative_titles,
        "alternative_dois": alternative_dois,
    }


def _folder_year(
    folder: str, metadata: dict[str, Any], bibliography_year: str = ""
) -> str:
    for recorded in (bibliography_year, str(metadata.get("year") or "").strip()):
        if NUMERIC_YEAR.match(recorded):
            return recorded
    prefix = folder.split("_", 1)[0]
    return prefix if NUMERIC_YEAR.match(prefix) else ""


def audit_repository(repo_root: Path | str = REPO_ROOT) -> dict[str, Any]:
    """Audit every paper folder; return the stable report structure."""
    root = Path(repo_root)
    papers_dir = root / PAPERS_DIR
    counts = {"folders": 0, "readmes": 0, "agents": 0, "problems": 0}
    problems: list[dict[str, Any]] = []

    manifest, manifest_issues = _load_json_object(root / MANIFEST_REL, MANIFEST_REL)
    if manifest is None:
        owned: set[str] | None = None
    else:
        owned, ownership_issues = _manifest_paths(manifest)
        manifest_issues.extend(ownership_issues)
    if manifest_issues:
        problems.append(
            {
                "folder": "",
                "path": MANIFEST_REL,
                "issues": manifest_issues,
            }
        )

    catalog, catalog_issues = _load_json_object(root / CATALOG_REL, CATALOG_REL)
    if catalog_issues:
        problems.append({"folder": "", "path": CATALOG_REL, "issues": catalog_issues})

    bibliography, bibliography_issues = _bibliography_index(root / BIBLIOGRAPHY_REL)
    if bibliography_issues:
        problems.append(
            {
                "folder": "",
                "path": BIBLIOGRAPHY_REL,
                "issues": bibliography_issues,
            }
        )

    if not papers_dir.is_dir():
        problems.append(
            {
                "folder": "",
                "path": PAPERS_DIR,
                "issues": [_issue("missing_input", f"{PAPERS_DIR}/ is missing")],
            }
        )
        counts["problems"] = sum(len(item["issues"]) for item in problems)
        return {
            "schema_version": SCHEMA_VERSION,
            "counts": counts,
            "problems": problems,
        }

    folders = sorted(
        path
        for path in papers_dir.iterdir()
        if path.is_dir() and not path.name.startswith((".", "__"))
    )
    counts["folders"] = len(folders)

    for folder_dir in folders:
        folder = folder_dir.name
        prefix = f"{PAPERS_DIR}/{folder}"
        folder_catalog = catalog.get(folder) if catalog else None
        if not isinstance(folder_catalog, dict):
            folder_catalog = {}
        metadata, metadata_issues = _metadata(folder_dir, f"{prefix}/metadata.json")
        identity = _identity(metadata, folder_catalog, bibliography.get(folder))

        readme_path = folder_dir / "README.md"
        readme: str | None = None
        readme_issues: list[dict[str, str]] = []
        if not readme_path.is_file():
            readme_issues.append(_issue("missing_readme", "README.md is missing"))
        else:
            counts["readmes"] += 1
            readme, read_issues = _read_text(readme_path, f"{prefix}/README.md")
            readme_issues.extend(read_issues)
            if readme is not None and not readme.strip():
                readme = None
                readme_issues.append(_issue("empty_readme", "README.md is empty"))
        if owned is not None and f"{folder}/README.md" not in owned:
            readme_issues.append(
                _issue(
                    "unowned_readme",
                    f"README.md is not listed in {MANIFEST_REL}",
                )
            )
        if readme is not None:
            readme_issues.extend(_heading_issues(readme, README_HEADINGS, "README.md"))
            readme_issues.extend(_signpost_issues(readme, "README.md", "## Related"))
            readme_issues.extend(_hardcoded_total_issues(readme, "README.md"))
            line_count = _non_empty_lines(readme)
            if line_count > README_LINE_LIMIT:
                readme_issues.append(
                    _issue(
                        "readme_too_long",
                        f"README.md has {line_count} non-empty lines "
                        f"(limit {README_LINE_LIMIT})",
                    )
                )
            readme_issues.extend(_identity_issues(readme, identity, "README.md"))
        if readme_issues:
            problems.append(
                {
                    "folder": folder,
                    "path": f"{prefix}/README.md",
                    "issues": readme_issues,
                }
            )

        agents_path = folder_dir / "AGENTS.md"
        agents: str | None = None
        agents_issues: list[dict[str, str]] = []
        if not agents_path.is_file():
            agents_issues.append(_issue("missing_agents", "AGENTS.md is missing"))
        else:
            counts["agents"] += 1
            agents, read_issues = _read_text(agents_path, f"{prefix}/AGENTS.md")
            agents_issues.extend(read_issues)
            if agents is not None and not agents.strip():
                agents = None
                agents_issues.append(_issue("empty_agents", "AGENTS.md is empty"))
        if owned is not None and f"{folder}/AGENTS.md" not in owned:
            agents_issues.append(
                _issue(
                    "unowned_agents",
                    f"AGENTS.md is not listed in {MANIFEST_REL}",
                )
            )
        if agents is not None:
            agents_issues.extend(_heading_issues(agents, AGENTS_HEADINGS, "AGENTS.md"))
            agents_issues.extend(
                _signpost_issues(agents, "AGENTS.md", "## Repository Context")
            )
            agents_issues.extend(_hardcoded_total_issues(agents, "AGENTS.md"))
            line_count = _non_empty_lines(agents)
            if line_count > AGENTS_LINE_LIMIT:
                agents_issues.append(
                    _issue(
                        "agents_too_long",
                        f"AGENTS.md has {line_count} non-empty lines "
                        f"(limit {AGENTS_LINE_LIMIT})",
                    )
                )
            agents_issues.extend(
                _identity_issues(agents, identity, "AGENTS.md", include_doi=False)
            )
            year = _folder_year(folder, metadata, identity["year"])
            if year and year not in agents:
                agents_issues.append(
                    _issue(
                        "missing_year",
                        f"AGENTS.md does not mention folder year '{year}'",
                    )
                )
        if agents_issues:
            problems.append(
                {
                    "folder": folder,
                    "path": f"{prefix}/AGENTS.md",
                    "issues": agents_issues,
                }
            )

        if not _expected_title(identity):
            metadata_issues.append(
                _issue("missing_metadata_title", "metadata.json has no title")
            )
        if not _folder_year(folder, metadata, identity["year"]):
            metadata_issues.append(
                _issue("missing_metadata_year", "metadata.json has no usable year")
            )
        if metadata_issues:
            problems.append(
                {
                    "folder": folder,
                    "path": f"{prefix}/metadata.json",
                    "issues": metadata_issues,
                }
            )

    counts["problems"] = sum(len(item["issues"]) for item in problems)
    return {
        "schema_version": SCHEMA_VERSION,
        "counts": counts,
        "problems": problems,
    }


def format_text(report: dict[str, Any]) -> str:
    counts = report["counts"]
    lines = [
        f"Paper docs audit: {counts['folders']} folders, "
        f"{counts['readmes']} README.md, {counts['agents']} AGENTS.md, "
        f"{counts['problems']} problems"
    ]
    for problem in report["problems"]:
        for issue in problem["issues"]:
            lines.append(f"{problem['path']}: [{issue['code']}] {issue['message']}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate paper folder README.md/AGENTS.md documentation."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Scan every paper folder (the default behavior)",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help=f"Emit the stable {SCHEMA_VERSION} JSON report",
    )
    args = parser.parse_args(argv)
    report = audit_repository(REPO_ROOT)
    if args.json:
        sys.stdout.write(json.dumps(report, indent=2, sort_keys=True) + "\n")
    else:
        print(format_text(report))
    return 1 if report["counts"]["problems"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
