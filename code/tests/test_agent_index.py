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


def test_orchestrator_main_renders_once(monkeypatch):
    _src = REPO_ROOT / "code" / "src"
    if str(_src) not in sys.path:
        sys.path.append(str(_src))
    import docxology_tools  # noqa: F401
    import build_work_pages as bwp
    import export_agent_data as ead
    import export_bibliography as eb

    bwp_seen: list[int] = []
    eb_seen: list[int] = []
    ead_seen: list[int] = []
    orig_bwp = bwp._render_from_context
    orig_eb = eb._render_from_roles
    orig_ead = ead._render_payloads
    monkeypatch.setattr(bwp, "_render_from_context", lambda *a, **k: (bwp_seen.append(1), orig_bwp(*a, **k))[1])
    monkeypatch.setattr(eb, "_render_from_roles", lambda *a, **k: (eb_seen.append(1), orig_eb(*a, **k))[1])
    monkeypatch.setattr(ead, "_render_payloads", lambda *a, **k: (ead_seen.append(1), orig_ead(*a, **k))[1])
    monkeypatch.setattr(bwp, "write_output_texts", lambda outputs, **kw: None)
    monkeypatch.setattr(Path, "write_text", lambda self, *a, **k: 0)
    monkeypatch.setattr(sys, "argv", ["build_work_pages.py"])
    bwp.main()
    assert len(bwp_seen) == 1
    monkeypatch.setattr(sys, "argv", ["export_bibliography.py"])
    eb.main()
    assert len(eb_seen) == 1
    monkeypatch.setattr(sys, "argv", ["export_agent_data.py"])
    ead.main()
    assert len(ead_seen) == 1
