"""Regression checks for workflow cost controls (issue #257)."""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
WORKFLOWS = ROOT / ".github" / "workflows"


def load(name: str) -> dict:
    return yaml.safe_load((WORKFLOWS / name).read_text(encoding="utf-8"))


def triggers(workflow: dict) -> dict:
    value = workflow.get("on", workflow.get(True))
    return value if isinstance(value, dict) else {"__value__": value}


def test_every_non_reusable_job_sets_a_timeout():
    missing = []
    for path in sorted(WORKFLOWS.glob("*.yml")):
        workflow = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        for name, job in (workflow.get("jobs") or {}).items():
            if "uses" in job:
                continue
            timeout = job.get("timeout-minutes")
            if not isinstance(timeout, int) or not 1 <= timeout <= 180:
                missing.append(f"{path.name}:{name}:{timeout!r}")
    assert not missing, missing


def test_push_runs_validation_once_on_main():
    validate = load("validate.yml")
    validate_triggers = triggers(validate)
    assert "pull_request" in validate_triggers
    assert "workflow_dispatch" in validate_triggers
    assert "push" not in validate_triggers
    pages_triggers = triggers(load("pages.yml"))
    assert pages_triggers["push"] == {"branches": ["main"]}
    pages = (WORKFLOWS / "pages.yml").read_text(encoding="utf-8")
    assert pages.count("uv run python3 code/orchestrators/validate_repo.py") == 1


def test_browser_failure_artifacts_are_bounded():
    workflow = load("browser-qa.yml")
    uploads = [step for step in workflow["jobs"]["browser-tests"]["steps"] if "upload-artifact" in str(step.get("uses", ""))]
    assert len(uploads) == 1
    upload = uploads[0]
    assert upload["if"] == "failure()"
    assert upload["with"]["retention-days"] == 7
    assert "lighthouse@13.4.1" in (WORKFLOWS / "browser-qa.yml").read_text(encoding="utf-8")
    assert "~/.cache/ms-playwright" in (WORKFLOWS / "browser-qa.yml").read_text(encoding="utf-8")
