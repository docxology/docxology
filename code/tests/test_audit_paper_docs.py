"""Paper docs audit: ownership, evergreen signposts, and volatile totals."""

from __future__ import annotations

import json
import sys
from pathlib import Path

_CODE = Path(__file__).resolve().parents[1]
_ORCHESTRATORS = _CODE / "orchestrators"
if str(_ORCHESTRATORS) not in sys.path:
    sys.path.insert(0, str(_ORCHESTRATORS))

import audit_paper_docs  # noqa: E402

FOLDER = "2019_ExamplePaper"
TITLE = "The Example Paper Title"
DOI = "10.1000/example.paper"

COUNT_LINK = "- [Current counts](../../reports/current_counts.md)"
JSON_LINK = "- [Counts JSON](../../data/current-counts.json)"


def _valid_readme() -> str:
    return f"""# {TITLE}

[DOI](https://doi.org/{DOI})

## Abstract

Abstract text.

## Keywords

`one` · `two`

## Methods

- Method.

## Key Findings

- Finding.

## Artifacts

- DOI: {DOI}

## Citation

> Citation.

## Related

{COUNT_LINK}
{JSON_LINK}
"""


def _valid_agents() -> str:
    return f"""# AGENTS.md — {TITLE}

**Paper**: {TITLE} (2019)

## Agent Roles

- ARCHIVIST

## Extraction Log

| Source | Action |
| --- | --- |
| Metadata | Cataloged |

## Cross-References

- [Example](../2018_Example/)

## Repository Context

{COUNT_LINK}
{JSON_LINK}
"""


def _bibliography_row(
    title: str, *, doi: str = DOI, folder: str = FOLDER, year: str = "2019"
) -> str:
    return (
        f"| 1 | {year} | 🧠 | Paper | {title} | *Venue* | "
        f"[{doi}](https://doi.org/{doi}) | [📁](../papers/{folder}/) | Family, Given |\n"
    )


def _build_repo(
    tmp_path: Path,
    *,
    readme: str | None = None,
    agents: str | None = None,
    documents: list[object] | None = None,
    metadata: dict[str, object] | None = None,
    bibliography: str | None = None,
) -> Path:
    papers = tmp_path / "papers"
    folder = papers / FOLDER
    folder.mkdir(parents=True)
    folder.joinpath("README.md").write_text(
        readme if readme is not None else _valid_readme(), encoding="utf-8"
    )
    folder.joinpath("AGENTS.md").write_text(
        agents if agents is not None else _valid_agents(), encoding="utf-8"
    )
    folder.joinpath("metadata.json").write_text(
        json.dumps(
            metadata
            if metadata is not None
            else {"title": TITLE, "doi": DOI, "year": "2019"}
        ),
        encoding="utf-8",
    )
    manifest_docs = (
        documents
        if documents is not None
        else [{"path": f"{FOLDER}/README.md"}, {"path": f"{FOLDER}/AGENTS.md"}]
    )
    (papers / "generated-documents.json").write_text(
        json.dumps({"version": 1, "documents": manifest_docs}), encoding="utf-8"
    )
    (papers / "paper_metadata.json").write_text("{}", encoding="utf-8")
    if bibliography is not None:
        pages = tmp_path / "pages"
        pages.mkdir()
        (pages / "BIBLIOGRAPHY.md").write_text(bibliography, encoding="utf-8")
    return tmp_path


def _issues(report: dict[str, object]) -> list[dict[str, str]]:
    return [
        issue
        for problem in report["problems"]  # type: ignore[index]
        for issue in problem["issues"]
    ]


def _codes(report: dict[str, object]) -> set[str]:
    return {issue["code"] for issue in _issues(report)}


def test_valid_folder_passes(tmp_path: Path) -> None:
    report = audit_paper_docs.audit_repository(_build_repo(tmp_path))

    assert report["schema_version"] == "PaperDocsAudit.v1"
    assert report["counts"] == {"folders": 1, "readmes": 1, "agents": 1, "problems": 0}
    assert report["problems"] == []
    assert "0 problems" in audit_paper_docs.format_text(report)


def test_missing_heading_is_reported(tmp_path: Path) -> None:
    readme = _valid_readme().replace("## Methods\n", "Methods\n")
    report = audit_paper_docs.audit_repository(_build_repo(tmp_path, readme=readme))

    issues = _issues(report)
    assert any(
        issue["code"] == "missing_heading" and "'## Methods'" in issue["message"]
        for issue in issues
    )


def test_unowned_document_is_reported(tmp_path: Path) -> None:
    report = audit_paper_docs.audit_repository(
        _build_repo(tmp_path, documents=[f"{FOLDER}/README.md"])
    )

    issues = _issues(report)
    assert any(
        issue["code"] == "unowned_agents"
        and "papers/generated-documents.json" in issue["message"]
        for issue in issues
    )


def test_missing_counts_link_is_reported(tmp_path: Path) -> None:
    readme = _valid_readme().replace(
        COUNT_LINK, "- [Other report](../../reports/other_report.md)"
    )
    report = audit_paper_docs.audit_repository(_build_repo(tmp_path, readme=readme))

    issues = _issues(report)
    assert any(
        issue["code"] == "missing_signpost"
        and "../../reports/current_counts.md" in issue["message"]
        for issue in issues
    )


def test_hardcoded_repository_total_is_reported(tmp_path: Path) -> None:
    readme = _valid_readme() + "\nThe catalog now covers 253 works.\n"
    report = audit_paper_docs.audit_repository(_build_repo(tmp_path, readme=readme))

    issues = _issues(report)
    assert any(
        issue["code"] == "hardcoded_total" and "'253 works'" in issue["message"]
        for issue in issues
    )


def test_paper_specific_count_is_not_a_hardcoded_total(tmp_path: Path) -> None:
    readme = _valid_readme() + "\nThe review analyzed 819 papers.\n"
    report = audit_paper_docs.audit_repository(_build_repo(tmp_path, readme=readme))

    assert "hardcoded_total" not in _codes(report)


def test_over_length_readme_is_reported(tmp_path: Path) -> None:
    filler = "\n".join(f"Filler line {index}" for index in range(200))
    readme = _valid_readme() + "\n" + filler + "\n"
    report = audit_paper_docs.audit_repository(_build_repo(tmp_path, readme=readme))

    issues = _issues(report)
    assert any(
        issue["code"] == "readme_too_long"
        and "non-empty lines (limit 160)" in issue["message"]
        for issue in issues
    )


def test_bibliography_title_is_the_authority(tmp_path: Path) -> None:
    bibliography_title = "Bibliography Authority Title"
    report = audit_paper_docs.audit_repository(
        _build_repo(
            tmp_path,
            bibliography=_bibliography_row(bibliography_title),
            readme=_valid_readme().replace(TITLE, bibliography_title),
            agents=_valid_agents().replace(TITLE, bibliography_title),
            metadata={
                "title": "Metadata Seed Title",
                "doi": DOI,
                "year": "2019",
            },
        )
    )

    assert report["problems"] == []


def test_metadata_title_is_accepted_as_alternate(tmp_path: Path) -> None:
    report = audit_paper_docs.audit_repository(
        _build_repo(
            tmp_path,
            bibliography=_bibliography_row("Bibliography Authority Title"),
        )
    )

    assert report["problems"] == []


def test_wrong_title_is_reported(tmp_path: Path) -> None:
    report = audit_paper_docs.audit_repository(
        _build_repo(
            tmp_path,
            metadata={"title": "A Different Paper Title", "doi": DOI, "year": "2019"},
        )
    )

    issues = _issues(report)
    assert any(
        issue["code"] == "missing_title"
        and "A Different Paper Title" in issue["message"]
        for issue in issues
    )
    assert any(
        problem["path"].endswith("README.md")
        for problem in report["problems"]  # type: ignore[index]
        if any(issue["code"] == "missing_title" for issue in problem["issues"])
    )


def test_manifest_string_entries_are_accepted(tmp_path: Path) -> None:
    report = audit_paper_docs.audit_repository(
        _build_repo(
            tmp_path,
            documents=[f"{FOLDER}/README.md", f"{FOLDER}/AGENTS.md"],
        )
    )

    assert report["problems"] == []
