"""Regression tests for the public agent route manifest."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]


def test_agent_index_is_current_and_has_stable_routes():
    path = REPO_ROOT / "data" / "agent-index.json"
    payload = json.loads(path.read_text(encoding="utf-8"))
    assert payload["schema_version"] == "1.6"
    # Every datasets entry must reference a schema that exists in the registry
    # (guards the VisualArtwork/VideoObject dangling-reference regression).
    schema_names = set(payload["schemas"])
    for name, entry in payload["datasets"].items():
        schema = entry.get("schema")
        assert schema in schema_names, (
            f"dataset {name} references undefined schema {schema}"
        )
    routes = {route["id"]: route for route in payload["routes"]}
    assert routes["publications"]["path"] == "/publications.html"
    assert routes["repositories"]["path"] == "/repositories.html"
    assert routes["agent-index"]["format"] == "application/json"
    assert (
        payload["datasets"]["works"]["count"]
        == json.loads((REPO_ROOT / "data/works.json").read_text())["count"]
    )
    assert (
        payload["datasets"]["repositories"]["count"]
        == json.loads((REPO_ROOT / "data/github-repositories.json").read_text())[
            "counts"
        ]["total"]
    )
    assert payload["datasets"]["videos_index"]["schema"] == "VideoIndex"
    assert (
        payload["datasets"]["videos_index"]["count"]
        == json.loads((REPO_ROOT / "data/videos-index.json").read_text())["count"]
    )
    assert set(
        (
            "Work",
            "SoftwareRepository",
            "Repository",
            "ClaimWithEvidence",
            "SearchResult",
            "GeneratedReport",
        )
    ) <= set(payload["schemas"])
    assert payload["datasets"]["artworks_index"]["schema"] == "ArtworkIndex"
    assert payload["datasets"]["scholar_readiness"]["schema"] == "ScholarReadiness"
    assert payload["dataset_hashes"]["scholar_readiness"]
    assert (
        payload["schemas"]["ScholarReadiness"]["fields"]["indexing_verified"] == "false"
    )
    assert (
        payload["datasets"]["scholar_verification_receipt"]["schema"]
        == "ScholarVerificationReceipt"
    )
    assert payload["schema_examples"]["ScholarVerificationReceipt"]["direct"] is True
    assert payload["schema_examples"]["ArtworkIndex"]
    assert payload["schema_examples"]["VideoIndex"]["schema_version"] == "VideoIndex.v1"
    assert payload["schema_examples"]["VideoIndex"]["videos"]
    assert payload["schemas"]["Work"]["fields"]["citation_key"]
    assert payload["schema_examples"]["Work"]
    assert payload["dataset_hashes"]["works"]
    assert (
        payload["hosted_availability"]["artifact_manifest"]
        == "/data/pages-artifact-manifest.json"
    )
    assert payload["source_provenance"]["generated_by"].endswith("build_agent_index.py")
    assert payload["reports"]
    assert payload["freshness"]["verification"] == "/cite-verify.html"


def test_agent_index_check_command_passes():
    result = subprocess.run(
        [sys.executable, "code/orchestrators/build_agent_index.py", "--check"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_agent_index_does_not_claim_historical_verification_for_candidate():
    payload = json.loads((REPO_ROOT / "data/agent-index.json").read_text())
    status = payload["verification_status"]
    assert status["status"] == "pending_post_deploy_attestation"
    assert status["live_report"] is None and status["overall_ok"] is None


def test_agent_index_schema_examples_are_bounded():
    payload = json.loads((REPO_ROOT / "data/agent-index.json").read_text())
    ledger_example = payload["schema_examples"]["ReproducibilityLedger"]
    assert len(ledger_example["works"]) <= 1
    assert (REPO_ROOT / "data/agent-index.json").stat().st_size < 200_000


def test_public_exports_cover_key_agent_datasets():
    _src = REPO_ROOT / "code" / "src"
    if str(_src) not in sys.path:
        sys.path.append(str(_src))
    import docxology_tools  # noqa: F401

    import build_catalog
    import build_exports_page

    catalog_urls = {entry[2] for entry in build_catalog.datasets()}
    export_paths = {item[0] for item in build_exports_page.EXPORT_ROW_SPECS}
    expected = {
        "data/agent-index.json",
        "data/work-identifiers.json",
        "data/reproducibility.json",
        "data/blake-index.json",
        "data/coverage-exceptions.json",
        "data/repository-classification.json",
        "data/pages-artifact-manifest.json",
        "data/release-integrity.json",
    }
    assert expected <= catalog_urls
    assert expected <= export_paths


_STAMP = "2026-01-01T00:00:00Z"


def _single_render_modules():
    _src = REPO_ROOT / "code" / "src"
    if str(_src) not in sys.path:
        sys.path.append(str(_src))
    import docxology_tools  # noqa: F401
    import build_work_pages as bwp
    import export_agent_data as ead
    import export_bibliography as eb

    return bwp, eb, ead


def _assert_renders_once(monkeypatch, module, renderer_name: str, argv: str) -> None:
    calls: list[int] = []

    def renderer(*args, **kwargs):
        calls.append(1)
        return {}

    monkeypatch.setattr(module, renderer_name, renderer)
    for extra in ((), ("--check",)):
        calls.clear()
        monkeypatch.setattr(sys, "argv", [argv, *extra])
        module.main()
        assert calls == [1], f"{argv} {extra} rendered {len(calls)} times"


def test_build_work_pages_main_renders_once(monkeypatch):
    bwp, _, _ = _single_render_modules()
    monkeypatch.setattr(bwp, "_prepare_work_context", lambda: ([], {}))
    monkeypatch.setattr(bwp, "existing_generated_at", lambda *args, **kwargs: _STAMP)
    monkeypatch.setattr(
        bwp, "stable_generated_output_timestamp", lambda *args, **kwargs: _STAMP
    )
    monkeypatch.setattr(bwp, "stale_output_paths", lambda *args, **kwargs: ())
    monkeypatch.setattr(bwp, "generated_output_files", lambda *args, **kwargs: [])
    monkeypatch.setattr(bwp, "write_output_texts", lambda *args, **kwargs: None)
    _assert_renders_once(
        monkeypatch, bwp, "_render_from_context", "build_work_pages.py"
    )


def test_export_bibliography_main_renders_once(monkeypatch):
    _, eb, _ = _single_render_modules()
    monkeypatch.setattr(eb, "iter_bibliography_rows", lambda: [])
    monkeypatch.setattr(eb, "load_registry", lambda: None)
    monkeypatch.setattr(eb, "validate_catalog", lambda *args, **kwargs: None)
    monkeypatch.setattr(eb, "project_works", lambda *args, **kwargs: [])
    monkeypatch.setattr(eb, "_bibliography_roles", lambda works: ({}, {}))
    monkeypatch.setattr(eb, "existing_generated_at", lambda *args, **kwargs: _STAMP)
    monkeypatch.setattr(eb, "stable_generated_at", lambda *args, **kwargs: _STAMP)
    _assert_renders_once(
        monkeypatch, eb, "_render_from_roles", "export_bibliography.py"
    )


def test_export_agent_data_main_renders_once(monkeypatch):
    _, _, ead = _single_render_modules()
    monkeypatch.setattr(ead, "_existing_generated_at", lambda *args, **kwargs: _STAMP)
    _assert_renders_once(monkeypatch, ead, "_render_payloads", "export_agent_data.py")
