"""Focused tests for private/public reconciliation classification and rendering."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

# docxology_tools owns the canonical bootstrap; this locate makes the package importable.
_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))


from docxology_tools.private_reconciliation import (  # noqa: E402
    bibliography_rows,
    classify_path,
    default_decision,
    parse_name_status_z,
    render_markdown,
    source_backed_metadata_fields,
)
import audit_private_reconciliation as audit  # noqa: E402


def test_classifier_keeps_paper_metadata_distinct_from_generated_and_binary_content():
    patterns = ("works/*.html", "og-*.jpg")

    assert (
        classify_path("papers/2025_OnTime/metadata.json", patterns) == "source_metadata"
    )
    assert (
        classify_path("papers/2025_OnTime/full_text.md", patterns) == "derived_output"
    )
    assert (
        classify_path("papers/2025_OnTime/images/page1.png", patterns)
        == "binary_intake"
    )
    assert classify_path("works/Friedman2025Time017.html", patterns) == "derived_output"
    assert classify_path("og-active-inference.jpg", patterns) == "derived_output"
    assert classify_path("README.md", patterns) == "other_source"


def test_classifier_decisions_are_conservative():
    assert default_decision("derived_output")[0] == "regenerate"
    assert default_decision("binary_intake")[0] == "defer"
    assert default_decision("source_metadata")[0] == "defer"


def test_name_status_parser_preserves_rename_source_and_destination():
    changes = parse_name_status_z(b"M\0pages/BIBLIOGRAPHY.md\0R095\0old.png\0new.png\0")

    assert changes[0].status == "M"
    assert changes[0].path == "pages/BIBLIOGRAPHY.md"
    assert changes[1].status == "R095"
    assert changes[1].previous_path == "old.png"
    assert changes[1].path == "new.png"


def test_private_bibliography_agreement_is_a_deferred_doi_candidate():
    bibliography = bibliography_rows(
        "| 17 | 2025 | Art | Paper | On Time | Zenodo | [10.5281/zenodo.15168382](https://doi.org/10.5281/zenodo.15168382) | [folder](../papers/2025_OnTime/) | Friedman |\n"
    )
    public = {
        "doi": "10.5281/zenodo.15168381",
        "zenodo_record": "https://zenodo.org/records/15168381",
    }
    private = {
        "doi": "10.5281/zenodo.15168382",
        "zenodo_record": "https://zenodo.org/records/15168382",
    }

    findings = source_backed_metadata_fields(
        "2025_OnTime", public, private, bibliography
    )

    assert [item["field"] for item in findings] == ["doi"]
    assert findings[0]["decision"] == "defer"
    assert "candidate-only" in findings[0]["implementation"]


def test_markdown_report_clearly_marks_deferred_and_ported_items():
    payload = {
        "report_date": "2026-08-25",
        "baseline": {"requested": "public", "resolved": "abc"},
        "private_ref": {"requested": "private", "resolved": "def"},
        "summary": {
            "classifications": {
                "source_metadata": {"count": 2, "decision": "defer"},
                "derived_output": {"count": 3, "decision": "regenerate"},
                "binary_intake": {"count": 1, "decision": "defer"},
                "other_source": {"count": 4, "decision": "defer"},
            },
            "deferred_metadata_fields": 5,
            "metadata_files_reviewed": 2,
        },
        "private_identity_candidates": [
            {
                "folder": "2025_OnTime",
                "field": "doi",
                "baseline_value": "old",
                "private_value": "new",
                "decision": "defer",
                "release_status": "deferred pending independent public authority",
            }
        ],
    }

    report = render_markdown(payload)

    assert "read-only comparison" in report
    assert "2025_OnTime" in report
    assert "Treat private metadata/bibliography agreement" in report
    assert "Defer all PDFs" in report


def test_private_reports_default_to_owner_only_temporary_storage(tmp_path, monkeypatch):
    repo = tmp_path / "checkout"
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    monkeypatch.setattr(audit, "REPO_ROOT", repo)
    monkeypatch.setattr(audit.tempfile, "tempdir", str(tmp_path))

    json_path, markdown_path = audit.output_paths("2026-01-02", None, None, check=False)
    assert json_path.parent == markdown_path.parent
    assert json_path.parent.parent == tmp_path
    assert json_path.parent.stat().st_mode & 0o777 == 0o700
    assert json_path.suffix == ".json"
    assert markdown_path.suffix == ".md"

    json_path.write_text("previous report", encoding="utf-8")
    json_path.chmod(0o644)
    assert audit.write_or_check(json_path, "synthetic report", check=False)
    assert json_path.stat().st_mode & 0o777 == 0o600
    assert audit.write_or_check(json_path, "synthetic report", check=True)
    assert not audit.write_or_check(json_path, "different report", check=True)
    assert list(repo.iterdir()) == [repo / ".git"]


def test_private_reports_refuse_checkout_and_symlink_destinations(tmp_path, monkeypatch):
    repo = tmp_path / "checkout"
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    public_report = repo / "report.json"
    public_report.write_text("public sentinel", encoding="utf-8")
    monkeypatch.setattr(audit, "REPO_ROOT", repo)
    checkout_alias = tmp_path / "checkout-alias"
    checkout_alias.symlink_to(repo, target_is_directory=True)
    report_alias = tmp_path / "report-alias.json"
    report_alias.symlink_to(public_report)
    markdown_path = tmp_path / "review.md"

    for path in (Path("report.json"), checkout_alias / "report.json", report_alias):
        with pytest.raises(ValueError, match="outside the public checkout"):
            audit.output_paths("2026-01-02", path, markdown_path, check=False)

    assert public_report.read_text(encoding="utf-8") == "public sentinel"
    assert not markdown_path.exists()
    with pytest.raises(ValueError, match="requires both"):
        audit.output_paths("2026-01-02", None, markdown_path, check=True)

def test_reports_protect_all_worktrees_and_shared_git_metadata(tmp_path, monkeypatch):
    primary = tmp_path / "primary"
    linked = tmp_path / "linked"
    subprocess.run(["git", "init", "-q", str(primary)], check=True)
    subprocess.run(
        ["git", "-C", str(primary), "-c", "user.name=Fixture", "-c",
         "user.email=fixture@example.org", "commit", "-q", "--allow-empty", "-m", "fixture"],
        check=True,
    )
    subprocess.run(["git", "-C", str(primary), "worktree", "add", "-q", "--detach", str(linked)], check=True)
    monkeypatch.setattr(audit, "REPO_ROOT", linked)
    monkeypatch.setenv("GIT_DIR", str(tmp_path / "ignored-ambient-directory"))
    outside = tmp_path / "output.md"
    aliased = tmp_path / "outside-alias"
    aliased.symlink_to(outside)
    for target in [primary / "report", primary / ".git" / "report", linked / "report", aliased]:
        with pytest.raises(ValueError, match="outside the public checkout"):
            audit.output_paths("2026-01-02", target, outside, check=False)
    assert not outside.exists()
