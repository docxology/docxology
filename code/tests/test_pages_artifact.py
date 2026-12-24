"""Tests for the bounded GitHub Pages publication projection."""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from datetime import date
from pathlib import Path

import pytest

# docxology_tools owns the canonical bootstrap; this locate makes the package importable.
_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))

import docxology_tools  # noqa: E402,F401

REPO_ROOT = Path(__file__).resolve().parents[2]

import build_pages_artifact as bpa  # noqa: E402


from docxology_tools import artifact_budget, report_references  # noqa: E402
from docxology_tools.paper_artifacts import paper_media_url  # noqa: E402


def _git(repo: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True, text=True)


def test_paper_extracted_binary_images_are_omitted_from_pages():
    assert not bpa.is_published_path(Path("papers/2026_Example/images/page1_img1.png"))
    assert not bpa.is_published_path(Path("papers/2026_Example/images/page1_img1.jpeg"))


def test_dated_visual_qa_screenshot_binaries_are_omitted_but_manifests_remain_public():
    assert bpa.is_published_path(Path("reports/browser-smoke/2026-08-25/home.png"))
    assert not bpa.is_published_path(
        Path("reports/visual-qa/2026-08-25/home-desktop.webp")
    )
    assert bpa.is_published_path(Path("reports/browser-smoke/2026-08-25/manifest.json"))
    assert bpa.is_published_path(Path("reports/visual-qa/2026-08-25/manifest.json"))


def test_visual_qa_screenshot_exclusion_cannot_match_a_nested_untrusted_path():
    nested = Path("untrusted/reports/visual-qa/2026-08-25/home-desktop.png")
    assert not bpa.is_visual_qa_screenshot(nested)
    assert bpa.is_published_path(nested)


def test_legacy_dated_visual_captures_share_archival_projection_policy():
    assert not bpa.is_published_path(Path("reports/2026-09-16/updates-mobile.png"))
    assert bpa.is_published_path(Path("reports/2026-09-16/manifest.json"))
    assert bpa.is_published_path(Path("reports/2026-09-16/notes.md"))
    assert bpa.is_published_path(Path("reports/2026-02-30/figure.png"))
    assert bpa.is_published_path(Path("reports/topic/figure.png"))
    assert bpa.is_published_path(Path("reports/2026-09-16/nested/figure.png"))
    assert bpa.is_published_path(Path("untrusted/reports/2026-09-16/figure.png"))


def test_artwork_and_public_site_images_are_retained():
    assert bpa.is_published_path(Path("art/42_drawing.jpg"))
    assert bpa.is_published_path(Path("og-image.jpg"))
    assert bpa.is_published_path(Path("papers/2026_Example/figure.jpg"))


def test_source_and_local_only_tooling_are_separated():
    assert bpa.is_published_path(Path("code/orchestrators/build_pages_artifact.py"))
    assert not bpa.is_published_path(Path(".github/workflows/pages.yml"))
    assert bpa.is_published_path(Path("data/agent-index.json"))
    assert bpa.is_published_path(Path("resume/resume.pdf"))


def test_control_manifests_have_public_fallback_policy():
    assert Path("GENERATED.md") in bpa.CONTROL_FILES
    assert Path("data/pages-artifact-manifest.json") in bpa.CONTROL_FILES
    assert Path("data/release-integrity.json") in bpa.CONTROL_FILES


def test_artifact_budget_tiers_are_930_and_890_mib():
    assert artifact_budget.BUDGET_MIB == 930.0
    assert bpa.MAX_ARTIFACT_BYTES == 930 * 1024 * 1024
    assert bpa.WARNING_ARTIFACT_BYTES == 890 * 1024 * 1024


def test_artifact_budget_gate_fails_only_above_930_mib(tmp_path: Path):
    report = tmp_path / "reports" / "pages_artifact_growth_2026-12-11.json"
    report.parent.mkdir()
    report.write_text(json.dumps({"artifact_mib": 930.0}), encoding="utf-8")
    assert artifact_budget.enforce_budget(tmp_path) == pytest.approx(930.0)
    report.write_text(json.dumps({"artifact_mib": 930.01}), encoding="utf-8")
    with pytest.raises(artifact_budget.ArtifactBudgetError, match="BUDGET EXCEEDED"):
        artifact_budget.enforce_budget(tmp_path)


def test_all_dated_artifact_control_reports_are_control_metadata():
    assert bpa.is_control_path(Path("reports/asset_size_2026-07-22.json"))
    assert bpa.is_control_path(Path("reports/pages_artifact_growth_2026-07-22.json"))
    assert bpa.is_control_path(Path("reports/pages_artifact_growth_2026-07-24.json"))
    assert bpa.is_control_path(Path("reports/public_source_review_2026-08-25.json"))
    assert bpa.is_control_path(Path("reports/public_source_review_2026-08-25.md"))


def test_only_top_level_growth_reports_are_control_metadata():
    """A payload cannot hide behind Path.match's suffix matching behavior."""
    assert not bpa.is_control_path(Path("untrusted/reports/asset_size_2026-08-25.json"))
    assert not bpa.is_control_path(
        Path("untrusted/reports/pages_artifact_growth_2026-08-25.json")
    )
    assert not bpa.is_control_path(
        Path("untrusted/reports/public_source_review_2026-08-25.json")
    )
    assert not bpa.is_control_path(Path("reports/public_source_review_evil.json"))
    assert not bpa.is_control_path(Path("reports/public_source_review_2026-99-99.json"))
    assert not bpa.is_control_path(
        Path("reports/public_source_review_2026-08-25.proposed.json")
    )
    assert not bpa.is_control_path(
        Path(r"reports\\public_source_review_2026-08-25.json")
    )


def test_pages_input_symlinks_fail_closed(tmp_path):
    outside = tmp_path.parent / "outside-pages-input.txt"
    outside.write_text("private", encoding="utf-8")
    link = tmp_path / "published.txt"
    link.symlink_to(outside)

    with pytest.raises(SystemExit, match="symlinked Pages input"):
        bpa.source_path(Path("published.txt"), repo_root=tmp_path)


def test_pages_input_hard_links_fail_closed(tmp_path):
    source = tmp_path / "source.txt"
    source.write_text("shared", encoding="utf-8")
    linked = tmp_path / "published.txt"
    linked.hardlink_to(source)

    with pytest.raises(SystemExit, match="hard-linked Pages input"):
        bpa.source_path(Path("published.txt"), repo_root=tmp_path)


def test_pages_manifest_rejects_dirty_postdeploy_receipts(tmp_path):
    _git(tmp_path, "init", "-q")
    _git(tmp_path, "config", "user.email", "test@example.invalid")
    _git(tmp_path, "config", "user.name", "Pages fixture")
    report = tmp_path / "reports" / "external_links_2026-08-25.json"
    control = tmp_path / "reports" / "public_source_review_2026-08-25.json"
    report.parent.mkdir()
    report.write_text("committed\n", encoding="utf-8")
    control.write_text("committed\n", encoding="utf-8")
    _git(tmp_path, "add", "reports")
    _git(tmp_path, "commit", "-qm", "receipt baseline")
    report.write_text("fresh evidence\n", encoding="utf-8")
    control.write_text("control tail\n", encoding="utf-8")

    assert bpa.dirty_postdeploy_payload_paths(tmp_path) == [
        Path("reports/external_links_2026-08-25.json")
    ]
    with pytest.raises(
        SystemExit, match="regenerate the Pages control tail in a clean worktree"
    ):
        bpa.require_clean_postdeploy_payload_inputs(tmp_path)


def test_pages_manifest_allows_only_the_current_dirty_prepayload_source_snapshot(
    tmp_path,
):
    _git(tmp_path, "init", "-q")
    _git(tmp_path, "config", "user.email", "test@example.invalid")
    _git(tmp_path, "config", "user.name", "Pages fixture")
    report = tmp_path / "reports" / "public_source_snapshot_2026-08-25.json"
    report.parent.mkdir()
    report.write_text("{}\n", encoding="utf-8")
    _git(tmp_path, "add", "reports")
    _git(tmp_path, "commit", "-qm", "receipt baseline")
    head = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=tmp_path,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    report.write_text(
        json.dumps({"source_commit": head, "source_worktree_clean": False}) + "\n",
        encoding="utf-8",
    )

    assert bpa.dirty_postdeploy_payload_paths(tmp_path) == [
        report.relative_to(tmp_path)
    ]
    assert (
        bpa.dirty_postdeploy_payload_paths(
            tmp_path, allow_dirty_prepayload_source_snapshot=True
        )
        == []
    )
    bpa.require_clean_postdeploy_payload_inputs(
        tmp_path, allow_dirty_prepayload_source_snapshot=True
    )

    report.write_text(
        json.dumps({"source_commit": head, "source_worktree_clean": True}) + "\n",
        encoding="utf-8",
    )
    assert bpa.dirty_postdeploy_payload_paths(
        tmp_path, allow_dirty_prepayload_source_snapshot=True
    ) == [report.relative_to(tmp_path)]


def test_growth_report_contract_is_compared_by_manifest_validation():
    expected = {field: {} for field in bpa.MANIFEST_COMPARISON_FIELDS}
    expected["growth_report"] = "reports/pages_artifact_growth_2026-08-25.json"
    stale = {
        **expected,
        "growth_report": "reports/pages_artifact_growth_2026-08-24.json",
    }

    assert bpa.manifest_drift_fields(stale, expected) == ["growth_report"]


def test_manifest_check_preserves_recorded_growth_receipt_after_utc_rollover():
    """A day change alone must not make unchanged Pages source look stale."""
    current_growth_report = (
        bpa.REPO_ROOT / "reports" / "pages_artifact_growth_2026-08-26.json"
    )
    existing = {"growth_report": "reports/pages_artifact_growth_2026-08-25.json"}

    assert bpa._growth_report_for_manifest(
        existing,
        include_pending_growth=False,
        current_growth_report=current_growth_report,
    ) == Path("reports/pages_artifact_growth_2026-08-25.json")


def test_manifest_check_requires_current_receipt_when_one_exists():
    """A same-day write remains detectable instead of being silently ignored."""
    current_growth_report = (
        bpa.REPO_ROOT / "reports" / "pages_artifact_growth_2026-08-26.json"
    )
    existing = {"growth_report": "reports/pages_artifact_growth_2026-08-25.json"}

    assert bpa._growth_report_for_manifest(
        existing,
        include_pending_growth=True,
        current_growth_report=current_growth_report,
    ) == Path("reports/pages_artifact_growth_2026-08-26.json")


def test_manifest_check_rejects_malformed_recorded_growth_receipt():
    current_growth_report = (
        bpa.REPO_ROOT / "reports" / "pages_artifact_growth_2026-08-26.json"
    )

    assert bpa._growth_report_for_manifest(
        {"growth_report": "reports/../../outside.json"},
        include_pending_growth=False,
        current_growth_report=current_growth_report,
    ) == Path("reports/pages_artifact_growth_2026-08-26.json")


def test_source_revision_allows_a_trailing_control_only_commit() -> None:
    """The final manifest commit is intentionally not a self-referential source SHA."""
    parents = {"controls": "payload", "payload": "base"}
    changes = {
        "controls": [
            Path("data/pages-artifact-manifest.json"),
            Path("data/release-integrity.json"),
            Path("reports/asset_size_2026-08-25.json"),
            Path("reports/pages_artifact_growth_2026-08-25.json"),
            Path("reports/public_source_review_2026-08-25.json"),
            Path("reports/public_source_review_2026-08-25.md"),
        ],
        "payload": [Path("pages/BIBLIOGRAPHY.md")],
    }

    assert (
        bpa._latest_payload_commit("controls", parents.get, changes.__getitem__)
        == "payload"
    )


def test_manifest_drift_includes_stale_source_commit() -> None:
    """A hand-edited/old source SHA must no longer produce a false-green check."""
    expected = {
        "schema_version": "1.0",
        "source_commit_at_generation": "current-source-commit",
        "canonical_origin": "https://danielarifriedman.com/",
        "github_fallback": {},
        "policy": {},
        "budget": {},
        "included_files": [],
        "control_files": [],
        "omitted_paper_images": {},
        "omitted_visual_qa_screenshots": {},
    }
    stale = {**expected, "source_commit_at_generation": "stale-source-commit"}
    assert bpa.manifest_drift_fields(stale, expected) == ["source_commit_at_generation"]


def _init_pages_fixture(repo: Path) -> None:
    _git(repo, "init", "-q")
    _git(repo, "config", "user.email", "test@example.invalid")
    _git(repo, "config", "user.name", "Pages fixture")


def _git_stdout(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=repo, check=True, capture_output=True, text=True
    ).stdout.strip()


def _commit_squash_merge_of_a_control_tail(repo: Path) -> tuple[str, str]:
    """Build base -> feature payload -> control tail, then squash both onto base.

    Returns the branch's payload revision and the single squash commit whose
    tree is the control tail.
    """
    base_branch = _git_stdout(repo, "rev-parse", "--abbrev-ref", "HEAD")
    _git(repo, "checkout", "-qb", "feature")
    payload = repo / "pages" / "SOFTWARE.md"
    payload.write_text("branch payload\n", encoding="utf-8")
    _git(repo, "add", ".")
    _git(repo, "commit", "-qm", "branch payload")
    branch_payload = _git_stdout(repo, "rev-parse", "HEAD")
    manifest = repo / "data" / "pages-artifact-manifest.json"
    manifest.parent.mkdir()
    manifest.write_text(
        json.dumps({"source_commit_at_generation": branch_payload}) + "\n",
        encoding="utf-8",
    )
    _git(repo, "add", ".")
    _git(repo, "commit", "-qm", "control tail")
    _git(repo, "checkout", "-q", base_branch)
    _git(repo, "merge", "--squash", "feature")
    _git(repo, "commit", "-qm", "squash merge")
    return branch_payload, _git_stdout(repo, "rev-parse", "HEAD")


def test_payload_tree_equivalence_accepts_a_squash_merged_control_tail(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The squash tree is the PR control tail; only control metadata differs."""
    _init_pages_fixture(tmp_path)
    payload = tmp_path / "pages" / "BIBLIOGRAPHY.md"
    payload.parent.mkdir()
    payload.write_text("main payload\n", encoding="utf-8")
    _git(tmp_path, "add", ".")
    _git(tmp_path, "commit", "-qm", "main payload")
    monkeypatch.setattr(bpa, "REPO_ROOT", tmp_path)

    branch_payload, squash = _commit_squash_merge_of_a_control_tail(tmp_path)

    assert squash != branch_payload
    assert bpa.release_controls.payload_trees_match(
        tmp_path, branch_payload, squash
    )
    assert (
        bpa.validate_source_commit_at_generation(
            branch_payload, expected_source_commit=squash
        )
        == branch_payload
    )


def test_payload_tree_equivalence_rejects_a_real_payload_difference(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Only control metadata may differ; a published byte still forces rebinding."""
    _init_pages_fixture(tmp_path)
    payload = tmp_path / "pages" / "BIBLIOGRAPHY.md"
    payload.parent.mkdir()
    payload.write_text("main payload\n", encoding="utf-8")
    _git(tmp_path, "add", ".")
    _git(tmp_path, "commit", "-qm", "main payload")
    monkeypatch.setattr(bpa, "REPO_ROOT", tmp_path)

    branch_payload, squash = _commit_squash_merge_of_a_control_tail(tmp_path)
    assert bpa.release_controls.payload_trees_match(
        tmp_path, branch_payload, squash
    )
    payload.write_text("drifted payload\n", encoding="utf-8")
    _git(tmp_path, "add", ".")
    _git(tmp_path, "commit", "-qm", "payload drift")
    drifted = _git_stdout(tmp_path, "rev-parse", "HEAD")

    assert not bpa.release_controls.payload_trees_match(
        tmp_path, branch_payload, drifted
    )
    with pytest.raises(SystemExit, match="source_commit_at_generation"):
        bpa.validate_source_commit_at_generation(
            branch_payload, expected_source_commit=drifted
        )


def test_source_binding_uses_the_manifest_payload_when_the_commit_is_gone(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A deleted PR branch leaves the recorded payload snapshot as the proof."""
    expected = {field: {} for field in bpa.MANIFEST_COMPARISON_FIELDS}
    recorded = "a" * 40
    manifest = {**expected, "source_commit_at_generation": recorded}
    monkeypatch.setattr(
        bpa.release_controls, "payload_trees_match", lambda *args: False
    )
    monkeypatch.setattr(bpa, "_source_commit", lambda: "b" * 40)
    monkeypatch.setattr(
        bpa, "_manifest_payload", lambda existing=None, **kwargs: dict(expected)
    )
    assert (
        bpa.validate_source_commit_at_generation(recorded, manifest=manifest)
        == recorded
    )

    drifted = {**expected, "included_files": [{"path": "index.html"}]}
    with pytest.raises(SystemExit, match="source_commit_at_generation"):
        bpa.validate_source_commit_at_generation(recorded, manifest=drifted)


def test_equivalent_source_label_is_preserved_until_the_payload_moves() -> None:
    current = {field: {} for field in bpa.MANIFEST_COMPARISON_FIELDS}
    current["source_commit_at_generation"] = "b" * 40
    existing = {**current, "source_commit_at_generation": "a" * 40}

    bpa._preserve_equivalent_source_commit(current, existing)
    assert current["source_commit_at_generation"] == "a" * 40

    drifted = {**current, "included_files": [{"path": "index.html"}]}
    drifted["source_commit_at_generation"] = "b" * 40
    bpa._preserve_equivalent_source_commit(drifted, existing)
    assert drifted["source_commit_at_generation"] == "b" * 40


def test_dated_report_family_extraction_takes_the_first_date():
    """The FIRST _YYYY-MM-DD occurrence delimits the family and its date."""
    assert bpa._dated_report_family_date(
        "paired_publications_2026-06-09-itrace.json"
    ) == (
        "paired_publications",
        date(2026, 6, 9),
    )
    assert bpa._dated_report_family_date(
        "public_source_review_2026-08-25.proposed.json"
    ) == (
        "public_source_review",
        date(2026, 8, 25),
    )
    assert bpa._dated_report_family_date("asset_size_2026-07-22.json") == (
        "asset_size",
        date(2026, 7, 22),
    )


def test_dated_report_family_extraction_rejects_non_family_shapes():
    assert bpa._dated_report_family_date("current_counts.md") is None
    assert bpa._dated_report_family_date("_2026-08-25.json") is None
    assert bpa._dated_report_family_date("asset_size_2026-99-99.json") is None
    assert (
        bpa._dated_report_family_date("seo-discoverability-audit-2026-06-10.md") is None
    )
    assert bpa._dated_report_family_date("paired_publications_review_queue") is None


def test_superseded_rule_keeps_only_strictly_older_family_dates():
    paths = [
        Path("reports/asset_size_2026-09-10.json"),
        Path("reports/asset_size_2026-09-11.json"),
        Path("reports/private_public_reconciliation_2026-08-25.md"),
        Path("reports/doi_role_reconciliation_2026-08-25.json"),
        Path("reports/doi_role_reconciliation_2026-08-25.proposed.json"),
        Path("reports/paired_publications_2026-06-09-itrace.json"),
        Path("reports/paired_publications_2026-06-09.json"),
        Path("reports/paired_publications_2026-09-10.json"),
        Path("reports/README.md"),
        Path("pages/index.html"),
    ]
    superseded = bpa.superseded_dated_report_paths(paths)
    assert Path("reports/asset_size_2026-09-10.json") in superseded
    assert Path("reports/asset_size_2026-09-11.json") not in superseded
    # Same-date multi-file sets stay together.
    assert (
        Path("reports/doi_role_reconciliation_2026-08-25.proposed.json")
        not in superseded
    )
    assert Path("reports/doi_role_reconciliation_2026-08-25.json") not in superseded
    assert Path("reports/private_public_reconciliation_2026-08-25.md") not in superseded
    # The itrace qualifier shares the plain file's family date; both drop together.
    assert Path("reports/paired_publications_2026-06-09.json") in superseded
    assert Path("reports/paired_publications_2026-06-09-itrace.json") in superseded
    # Undated reports and non-reports paths are never members of a family.
    assert Path("reports/README.md") not in superseded
    assert Path("pages/index.html") not in superseded


def test_superseded_rule_omits_whole_older_dated_screenshot_dirs():
    paths = [
        Path("reports/browser-qa/2026-09-07/manifest.json"),
        Path("reports/browser-qa/2026-09-11/manifest.json"),
        Path("reports/browser-qa/2026-09-07/AGENTS.md"),
        Path("reports/visual-qa/2026-08-26/home.png"),
        Path("reports/visual-qa/2026-09-11/home.png"),
        Path("reports/other/2026-09-07/manifest.json"),
        Path("untrusted/reports/browser-qa/2026-09-07/manifest.json"),
    ]
    superseded = bpa.superseded_dated_report_paths(paths)
    assert Path("reports/browser-qa/2026-09-07/manifest.json") in superseded
    assert Path("reports/browser-qa/2026-09-07/AGENTS.md") in superseded
    assert Path("reports/visual-qa/2026-08-26/home.png") in superseded
    assert Path("reports/browser-qa/2026-09-11/manifest.json") not in superseded
    assert Path("reports/visual-qa/2026-09-11/home.png") not in superseded
    # Non-SCREENSHOT_PARENTS dated dirs and nested untrusted paths are untouched.
    assert Path("reports/other/2026-09-07/manifest.json") not in superseded
    assert (
        Path("untrusted/reports/browser-qa/2026-09-07/manifest.json") not in superseded
    )


def test_cited_by_protection_uses_dated_set_granularity():
    paths = [
        Path("reports/asset_size_2026-09-10.json"),
        Path("reports/asset_size_2026-09-11.json"),
        Path("reports/browser-qa/2026-09-07/manifest.json"),
        Path("reports/browser-qa/2026-09-07/AGENTS.md"),
        Path("reports/browser-qa/2026-09-11/manifest.json"),
    ]
    assert bpa.superseded_dated_report_paths(paths) == {
        Path("reports/asset_size_2026-09-10.json"),
        Path("reports/browser-qa/2026-09-07/manifest.json"),
        Path("reports/browser-qa/2026-09-07/AGENTS.md"),
    }
    # A citation naming the older receipt itself protects exactly that file.
    cited = bpa.superseded_dated_report_paths(
        paths, referenced_paths={"reports/asset_size_2026-09-10.json"}
    )
    assert Path("reports/asset_size_2026-09-10.json") not in cited
    # Citing any member file or the bare dated dir protects the whole set.
    cited_set = bpa.superseded_dated_report_paths(
        paths, referenced_paths={"reports/browser-qa/2026-09-07/manifest.json"}
    )
    assert Path("reports/browser-qa/2026-09-07/AGENTS.md") not in cited_set
    cited_bare_dir = bpa.superseded_dated_report_paths(
        paths, referenced_paths={"reports/browser-qa/2026-09-07"}
    )
    assert Path("reports/browser-qa/2026-09-07/AGENTS.md") not in cited_bare_dir
    # A family-level token names no dated set and protects nothing.
    family_token = bpa.superseded_dated_report_paths(
        paths, referenced_paths={"reports/browser-qa", "reports/asset_size"}
    )
    assert family_token == {
        Path("reports/asset_size_2026-09-10.json"),
        Path("reports/browser-qa/2026-09-07/manifest.json"),
        Path("reports/browser-qa/2026-09-07/AGENTS.md"),
    }


def test_control_receipts_follow_the_same_superseded_rule():
    paths = [
        Path("reports/asset_size_2026-09-10.json"),
        Path("reports/asset_size_2026-09-11.json"),
        Path("reports/pages_artifact_growth_2026-09-10.json"),
        Path("reports/pages_artifact_growth_2026-09-11.json"),
        Path("reports/public_source_review_2026-09-10.json"),
        Path("reports/public_source_review_2026-09-11.md"),
    ]
    superseded = bpa.superseded_dated_report_paths(paths)
    assert Path("reports/asset_size_2026-09-10.json") in superseded
    assert Path("reports/pages_artifact_growth_2026-09-10.json") in superseded
    assert Path("reports/public_source_review_2026-09-10.json") in superseded
    assert Path("reports/public_source_review_2026-09-11.md") not in superseded


def test_referenced_report_scan_covers_projected_surfaces_only(tmp_path: Path):
    _init_pages_fixture(tmp_path)
    (tmp_path / "reports").mkdir()
    (tmp_path / "code").mkdir()
    (tmp_path / "data").mkdir()
    (tmp_path / "pages").mkdir()
    (tmp_path / "papers" / "2026_Example").mkdir(parents=True)
    (tmp_path / "_site").mkdir()
    target = "reports/asset_size_2026-09-10.json"
    citing_reports = tmp_path / "reports" / "self.json"
    citing_inventory = tmp_path / "data" / "pages-artifact-manifest.json"
    citing_retention = tmp_path / "data" / "report-retention.json"
    for source in (citing_reports, citing_inventory, citing_retention):
        source.write_text(json.dumps({"cites": target}), encoding="utf-8")
    (tmp_path / "_site" / "echo.html").write_text(f"<a>{target}</a>", encoding="utf-8")
    _git(tmp_path, "add", "-A")
    _git(tmp_path, "commit", "-qm", "fixture")

    assert target not in report_references.referenced_report_paths(tmp_path)

    (tmp_path / "pages" / "index.md").write_text(f"[a]({target})", encoding="utf-8")
    assert target in report_references.referenced_report_paths(tmp_path)

    (tmp_path / "pages" / "index.md").unlink()
    (tmp_path / "data" / "agent-index.json").write_text(
        json.dumps({"cites": target}), encoding="utf-8"
    )
    assert target in report_references.referenced_report_paths(tmp_path)

    (tmp_path / "data" / "agent-index.json").unlink()
    (tmp_path / "papers" / "2026_Example" / "metadata.json").write_text(
        json.dumps({"evidence": target}), encoding="utf-8"
    )
    assert target in report_references.referenced_report_paths(tmp_path)

    (tmp_path / "papers" / "2026_Example" / "metadata.json").unlink()
    (tmp_path / "notes.md").write_text(f"see {target} for provenance", encoding="utf-8")
    # Untracked working-tree files are caught by the fallback scan.
    assert target in report_references.referenced_report_paths(tmp_path)

    # Code fallback literals never protect (untracked on purpose here).
    (tmp_path / "code" / "fallback.py").write_text(f'"{target}"', encoding="utf-8")
    (tmp_path / "notes.md").unlink()
    assert target not in report_references.referenced_report_paths(tmp_path)


def test_git_ignored_files_never_protect_a_report(tmp_path: Path):
    # A local tool cache that git ignores (here via .git/info/exclude) must not
    # change which reports are published: a clean checkout never has it.
    _git(tmp_path, "init", "-q")
    (tmp_path / "pages").mkdir()
    (tmp_path / "pages" / "index.md").write_text("home", encoding="utf-8")
    _git(tmp_path, "add", "-A")
    _git(
        tmp_path,
        "-c",
        "user.email=t@example.com",
        "-c",
        "user.name=t",
        "commit",
        "-qm",
        "fixture",
    )
    target = "reports/asset_size_2026-05-13.json"
    cache = tmp_path / "localcache"
    cache.mkdir()
    (cache / "card.md").write_text(f"indexes {target}", encoding="utf-8")
    assert target in report_references.referenced_report_paths(tmp_path)

    (tmp_path / ".git" / "info").mkdir(parents=True, exist_ok=True)
    (tmp_path / ".git" / "info" / "exclude").write_text(
        "/localcache/\n", encoding="utf-8"
    )
    assert target not in report_references.referenced_report_paths(tmp_path)

    (tmp_path / "notes.md").write_text(f"see {target}", encoding="utf-8")
    # Untracked but not ignored still counts.
    assert target in report_references.referenced_report_paths(tmp_path)


def test_superseded_rule_with_the_shared_citation_scan(tmp_path: Path):
    _init_pages_fixture(tmp_path)
    (tmp_path / "reports").mkdir()
    (tmp_path / "pages").mkdir()
    (tmp_path / "reports" / "asset_size_2026-09-10.json").write_text(
        "{}", encoding="utf-8"
    )
    (tmp_path / "reports" / "asset_size_2026-09-11.json").write_text(
        "{}", encoding="utf-8"
    )
    (tmp_path / "pages" / "index.md").write_text(
        "[evidence](reports/asset_size_2026-09-10.json)", encoding="utf-8"
    )
    _git(tmp_path, "add", "-A")
    _git(tmp_path, "commit", "-qm", "fixture")
    tracked = [
        Path(raw)
        for raw in subprocess.run(
            ["git", "ls-files", "-z"],
            cwd=tmp_path,
            check=True,
            capture_output=True,
        )
        .stdout.decode()
        .split("\0")
        if raw
    ]
    assert bpa.superseded_dated_report_paths(tracked) == {
        Path("reports/asset_size_2026-09-10.json")
    }
    protected = bpa.superseded_dated_report_paths(
        tracked, referenced_paths=report_references.referenced_report_paths(tmp_path)
    )
    assert protected == set()


def test_manifest_comparison_fields_cover_the_superseded_class():
    assert "omitted_superseded_reports" in bpa.MANIFEST_COMPARISON_FIELDS
    expected = {field: {} for field in bpa.MANIFEST_COMPARISON_FIELDS}
    stale = {**expected, "omitted_superseded_reports": {"count": 0}}
    assert bpa.manifest_drift_fields(stale, expected) == ["omitted_superseded_reports"]


def test_paper_pdfs_are_media_plane_only():
    assert not bpa.is_published_path(Path("papers/2026_Example/paper.pdf"))
    assert bpa.is_paper_pdf(Path("papers/2026_Example/paper.pdf"))
    assert bpa.is_published_path(Path("works/hash.pdf"))
    assert not bpa.is_paper_pdf(Path("works/hash.pdf"))
    assert bpa.is_published_path(Path("resume/resume.pdf"))


def _media_plane_root(tmp_path: Path, config: dict) -> Path:
    data = tmp_path / "data"
    data.mkdir()
    (data / "media-plane.json").write_text(json.dumps(config), encoding="utf-8")
    return tmp_path


def test_reserved_and_new_pdf_routes(tmp_path, monkeypatch):
    from docxology_tools.paper_artifacts import paper_media_url

    base = "https://media.example.test"
    old, new, archived = [Path(f"papers/Example/{s}.pdf") for s in ("old", "new", "archive")]
    root = _media_plane_root(tmp_path, {"base_url": base, "pdf_paths": [str(old)]})
    monkeypatch.setattr(bpa, "REPO_ROOT", root)
    (root / old.parent).mkdir(parents=True)
    for path in (old, new, archived):
        (root / path).write_bytes(b"%PDF")
    registry = root / "data/paper-editions.json"
    registry.write_text(json.dumps({"entries": {
        p.stem: {"status": "current", "local_pdf": str(p)} for p in (old, new)
    }}))
    assert not bpa.is_published_path(old)
    assert bpa.is_published_path(new)
    assert not bpa.is_published_path(archived)
    assert paper_media_url(root, root / old) == f"{base}/{old}"
    assert paper_media_url(root, root / new) == ""
    assert "raw.githubusercontent.com" in paper_media_url(root, root / archived)
    registry.write_text(json.dumps({"entries": {
        "new": {"status": "current", "local_pdf": str(new)}
    }}))
    assert bpa.media_pdf_selection([old, archived]) == [old]
    assert paper_media_url(root, root / old) == f"{base}/{old}"
    assert "raw.githubusercontent.com" in paper_media_url(root, root / archived)
    assert bpa.is_published_path(new)
    with pytest.raises(ValueError, match="Missing reserved"):
        bpa.media_pdf_selection([archived])


@pytest.mark.parametrize("paths", [[], ["papers/../unsafe.pdf"], ["papers/a/x.pdf"] * 2])
def test_invalid_reservations_fail_closed(tmp_path, monkeypatch, paths):
    root = _media_plane_root(tmp_path, {"base_url": "https://media.test", "pdf_paths": paths})
    monkeypatch.setattr(bpa, "REPO_ROOT", root)
    with pytest.raises(ValueError, match="media PDF"):
        bpa.is_published_path(Path("papers/a/x.pdf"))


def test_media_budget_includes_text_and_reserves_compatibility_space():
    plane = {"files": [{"bytes": bpa.MEDIA_PAYLOAD_LIMIT}], "text_files": []}
    bpa.check_media_budget(plane)
    plane["text_files"].append({"bytes": 1})
    with pytest.raises(ValueError, match="Media payload"):
        bpa.check_media_budget(plane)


def test_current_full_text_is_media_plane_only_when_enabled(tmp_path, monkeypatch):
    root = _media_plane_root(
        tmp_path,
        {"base_url": "https://media.example.test", "full_text": True},
    )
    monkeypatch.setattr(bpa, "REPO_ROOT", root)
    current = Path("papers/2026_Example/full_text.md")
    historical = Path("papers/2026_Example/full_text_r2052.md")
    assert bpa.is_current_paper_full_text(current)
    assert not bpa.is_published_path(current)
    assert bpa.paper_full_text_media_plane_enabled()
    assert bpa.superseded_full_text_paths([current, historical]) == {historical}


def test_current_full_text_stays_published_when_the_flag_is_disabled(
    tmp_path, monkeypatch
):
    root = _media_plane_root(
        tmp_path,
        {"base_url": "https://media.example.test", "full_text": False},
    )
    monkeypatch.setattr(bpa, "REPO_ROOT", root)
    current = Path("papers/2026_Example/full_text.md")
    assert not bpa.paper_full_text_media_plane_enabled()
    assert bpa.is_published_path(current)


def test_current_full_text_is_never_omitted_without_a_base_url(
    tmp_path, monkeypatch
):
    root = _media_plane_root(tmp_path, {"full_text": True})
    monkeypatch.setattr(bpa, "REPO_ROOT", root)
    current = Path("papers/2026_Example/full_text.md")
    assert not bpa.paper_full_text_media_plane_enabled()
    assert bpa.is_published_path(current)


def test_historical_full_text_variants_are_omitted_only_beside_current_text():
    paths = [
        Path("papers/2026_Current/full_text.md"),
        Path("papers/2026_Current/full_text_before_2026-11-06.md"),
        Path("papers/2026_Current/full_text_r2052.md"),
        Path("papers/2026_Current/full_text_r2061.md"),
        Path("papers/2026_Current/full_text_v0.1.md"),
        Path("papers/2026_OnlyHistorical/full_text_before_2026-11-06.md"),
        Path("papers/2026_Current/full_text_notes.md"),
        Path("papers/2026_Current/notes.md"),
        Path("papers/2026_Current/full_text.md.bak"),
    ]

    assert bpa.superseded_full_text_paths(paths) == {
        Path("papers/2026_Current/full_text_before_2026-11-06.md"),
        Path("papers/2026_Current/full_text_r2052.md"),
        Path("papers/2026_Current/full_text_r2061.md"),
        Path("papers/2026_Current/full_text_v0.1.md"),
    }
    current = Path("papers/2026_Current/full_text.md")
    assert current not in bpa.superseded_full_text_paths(paths)
    assert not bpa.is_historical_full_text_variant(current)
    assert not bpa.is_historical_full_text_variant(
        Path("papers/2026_Current/full_text.md.bak")
    )


def test_manifest_comparison_fields_cover_historical_full_text():
    assert "omitted_full_text_variants" in bpa.MANIFEST_COMPARISON_FIELDS
    expected = {field: {} for field in bpa.MANIFEST_COMPARISON_FIELDS}
    stale = {**expected, "omitted_full_text_variants": {"count": 0}}
    assert bpa.manifest_drift_fields(stale, expected) == [
        "omitted_full_text_variants"
    ]


def test_growth_receipt_counts_the_superseded_class():
    payload = {
        "generated_at": "2026-09-11T00:00:00Z",
        "source_commit_at_generation": "source-commit",
        "budget": {"artifact_file_count": 10, "artifact_bytes": 2048},
        "omitted_paper_images": {"count": 2},
        "omitted_paper_pdfs": {"count": 4, "bytes": 40},
        "omitted_visual_qa_screenshots": {"count": 3, "bytes": 30},
        "omitted_superseded_reports": {"count": 7, "bytes": 70},
    }
    growth = bpa._growth_report_payload(payload)
    assert growth["omitted_paper_pdf_count"] == 4
    assert growth["omitted_paper_pdf_bytes"] == 40
    assert growth["omitted_superseded_report_count"] == 7
    assert growth["omitted_superseded_report_bytes"] == 70


def test_dangling_report_reference_guard(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    output = tmp_path / "_site"
    (output / "pages").mkdir(parents=True)
    (output / "reports" / "visual-qa" / "2026-09-11").mkdir(parents=True)
    # A referenced receipt that was copied resolves.
    (output / "reports" / "asset_size_2026-09-11.json").write_text(
        "{}", encoding="utf-8"
    )
    (output / "pages" / "index.html").write_text(
        '<a href="reports/asset_size_2026-09-11.json">latest</a>', encoding="utf-8"
    )
    # GitHub raw/tree fallback URLs are not local references.
    (output / "pages" / "fallback.html").write_text(
        '<img src="https://raw.githubusercontent.com/docxology/docxology/abc/reports/asset_size_2026-09-10.json">'
        ' and <a href="//raw.githubusercontent.com/docxology/docxology/abc/reports/x_2026-01-01.json">',
        encoding="utf-8",
    )
    # A visual-QA screenshot binary is intentionally served from the Git commit.
    (output / "pages" / "manifest.html").write_text(
        '<img src="reports/visual-qa/2026-08-26/home.png">', encoding="utf-8"
    )
    # References from the scan's excluded source scopes are ignored.
    (output / "reports" / "README.md").write_text(
        "see reports/asset_size_2026-09-10.json", encoding="utf-8"
    )
    (output / "data").mkdir()
    (output / "data" / "pages-artifact-manifest.json").write_text(
        json.dumps({"path": "reports/asset_size_2026-09-10.json"}), encoding="utf-8"
    )
    # A reference to a path that no longer exists in the repository is
    # pre-existing provenance drift, not an omission this policy created.
    (output / "pages" / "history.html").write_text(
        '<a href="reports/visual-qa/2026-07-18/manifest.json">pruned</a>',
        encoding="utf-8",
    )
    monkeypatch.setattr(bpa, "REPO_ROOT", tmp_path / "repo")
    assert bpa.dangling_report_references(output) == []

    # A repository path that exists but was not copied into the projection is a
    # shipped 404 and must fail the build.
    repo = tmp_path / "repo"
    (repo / "reports").mkdir(parents=True)
    _git(repo, "init", "-q")
    (repo / "reports" / "asset_size_2026-09-10.json").write_text("{}", encoding="utf-8")
    # The closed evidence inventory describes retained files; it does not link them.
    (output / "data" / "public-link-evidence.json").write_text(
        json.dumps({"entries": [{"path": "reports/asset_size_2026-09-10.json"}]}),
        encoding="utf-8",
    )
    assert bpa.dangling_report_references(output) == []

    (output / "pages" / "dangling.html").write_text(
        '<a href="reports/asset_size_2026-09-10.json">superseded</a>', encoding="utf-8"
    )
    assert bpa.dangling_report_references(output) == [
        "reports/asset_size_2026-09-10.json"
    ]

    # A bare dated-directory reference resolves when the kept dir was copied.
    (output / "pages" / "dangling.html").unlink()
    (output / "reports" / "browser-qa" / "2026-09-11").mkdir(parents=True)
    (output / "pages" / "dir.html").write_text(
        '<a href="reports/browser-qa/2026-09-11/">set</a>'
        '<a href="reports/browser-qa">family</a>',
        encoding="utf-8",
    )
    assert bpa.dangling_report_references(output) == []


def test_dangling_report_reference_guard_skips_gitignored(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    """A reference to a gitignored report path is not a shipped 404.

    Gitignored ephemera (e.g. the local regeneration-state file) are never
    copied into the projection by policy, so citing one in prose cannot be an
    omission the projection created. check-ignore returning 128 (no repo)
    still flags: outside a repository the guard fails closed.
    """
    repo = tmp_path / "repo"
    repo.mkdir()
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    (repo / ".gitignore").write_text(
        "reports/regeneration-state.json\n", encoding="utf-8"
    )
    # A tracked-class report sibling stays flaggable when not copied.
    (repo / "reports").mkdir()
    (repo / "reports" / "asset_size_2026-09-10.json").write_text("{}", encoding="utf-8")

    output = tmp_path / "_site"
    (output / "pages").mkdir(parents=True)
    (output / "pages" / "docs.html").write_text(
        "<p>state in the gitignored <code>reports/regeneration-state.json</code></p>"
        '<a href="reports/asset_size_2026-09-10.json">superseded</a>',
        encoding="utf-8",
    )
    monkeypatch.setattr(bpa, "REPO_ROOT", repo)
    assert bpa.dangling_report_references(output) == [
        "reports/asset_size_2026-09-10.json"
    ]


@pytest.mark.parametrize(
    "kind",
    [
        "current",
        "deployed",
        "misbound",
        "malformed",
        "invalid-snapshot",
        "other-evidence",
    ],
)
def test_no_write_prepayload_checks_keep_revision_and_evidence_boundary(
    tmp_path, monkeypatch, kind
):
    _git(tmp_path, "init", "-q")
    _git(tmp_path, "config", "user.email", "test@example.invalid")
    _git(tmp_path, "config", "user.name", "Pages fixture")
    name = "public_source_snapshot_2026-08-25.json"
    if kind == "other-evidence":
        name = "external_links_2026-08-25.json"
    report = tmp_path / "reports" / name
    report.parent.mkdir()
    report.write_text("{}\n")
    manifest = tmp_path / "data/pages-artifact-manifest.json"
    manifest.parent.mkdir()
    manifest.write_text("{}\n")
    _git(tmp_path, "add", ".")
    _git(tmp_path, "commit", "-qm", "baseline")
    head = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=tmp_path,
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    payload = {
        "source_commit": head if kind != "misbound" else "0" * 40,
        "source_worktree_clean": kind == "deployed",
    }
    report.write_text(
        "not JSON"
        if kind == "malformed"
        else json.dumps([] if kind == "invalid-snapshot" else payload)
    )
    manifest.write_text(json.dumps({"source_commit_at_generation": head}))
    monkeypatch.setattr(bpa, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(bpa, "ARTIFACT_MANIFEST", manifest)
    monkeypatch.setattr(bpa, "GROWTH_REPORT", tmp_path / "reports/missing-growth.json")
    original_source_path = bpa.source_path
    monkeypatch.setattr(
        bpa, "source_path", lambda path: original_source_path(path, repo_root=tmp_path)
    )
    monkeypatch.setattr(bpa, "_manifest_payload", lambda existing, **kw: existing)
    monkeypatch.setattr(bpa, "_relative_paths", lambda: [report.relative_to(tmp_path)])
    before = {path: path.read_bytes() for path in (report, manifest)}
    for check in (bpa.check_manifest, bpa.projected_size):
        with pytest.raises(SystemExit, match="dirty post-deploy"):
            check()
        if kind == "current":
            check(allow_dirty_prepayload_source_snapshot=True)
        else:
            with pytest.raises(SystemExit, match="dirty post-deploy"):
                check(allow_dirty_prepayload_source_snapshot=True)
    assert {path: path.read_bytes() for path in before} == before


def test_explicit_manifest_only_prepayload_cli_never_assembles(monkeypatch):
    calls = []
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "build_pages_artifact.py",
            "--check-manifest",
            "--allow-dirty-prepayload-evidence",
        ],
    )
    monkeypatch.setattr(bpa, "check_manifest", lambda **kw: calls.append(kw))
    monkeypatch.setattr(
        bpa, "assemble", lambda *_: pytest.fail("no-write check assembled output")
    )
    bpa.main()
    assert calls == [{"allow_dirty_prepayload_source_snapshot": True}]


def test_prepayload_cli_cannot_relax_assembly(monkeypatch):
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "build_pages_artifact.py",
            "--check-size",
            "--allow-dirty-prepayload-evidence",
        ],
    )
    with pytest.raises(SystemExit, match="assembly remains strict"):
        bpa.main()


def test_staged_report_retirement_is_not_a_mutable_projection_input(tmp_path):
    _git(tmp_path, "init", "-q")
    _git(tmp_path, "config", "user.email", "test@example.invalid")
    _git(tmp_path, "config", "user.name", "Pages fixture")
    older = Path("reports/browser-smoke/2026-08-25/manifest.json")
    current = Path("reports/browser-smoke/2026-08-26/manifest.json")
    for relative in (older, current):
        path = tmp_path / relative
        path.parent.mkdir(parents=True)
        path.write_text("committed")
    _git(tmp_path, "add", "reports")
    _git(tmp_path, "commit", "-qm", "capture baseline")
    (tmp_path / older).unlink()
    assert bpa.dirty_postdeploy_payload_paths(tmp_path) == [older]
    _git(tmp_path, "add", "--", str(older))
    assert bpa.dirty_postdeploy_payload_paths(tmp_path) == []
    (tmp_path / current).write_text("fresh mutable evidence")
    assert bpa.dirty_postdeploy_payload_paths(tmp_path) == [current]
    with pytest.raises(SystemExit, match="dirty post-deploy"):
        bpa.require_clean_postdeploy_payload_inputs(
            tmp_path, allow_dirty_prepayload_source_snapshot=True
        )


@pytest.mark.parametrize("failure", ["exit", "launch", "timeout"])
def test_pages_index_reader_failure_blocks_manifest(tmp_path, monkeypatch, failure):
    def fail(*args, **kwargs):
        assert kwargs["cwd"] == tmp_path and kwargs["timeout"] == 30
        if failure == "launch":
            raise OSError("git unavailable")
        if failure == "timeout":
            raise subprocess.TimeoutExpired("git", 30)
        return subprocess.CompletedProcess(args, 128, stdout=b"")

    monkeypatch.setattr(bpa.subprocess, "run", fail)
    with pytest.raises(SystemExit, match="indexed Pages inputs"):
        bpa.require_clean_postdeploy_payload_inputs(tmp_path)


def test_staged_new_and_renamed_evidence_remain_blocked(tmp_path):
    _git(tmp_path, "init", "-q")
    _git(tmp_path, "config", "user.email", "test@example.invalid")
    _git(tmp_path, "config", "user.name", "Pages fixture")
    older = Path("reports/browser-smoke/2026-08-25/manifest.json")
    newer = Path("reports/browser-smoke/2026-08-26/manifest.json")
    path = tmp_path / older
    path.parent.mkdir(parents=True)
    path.write_text("committed")
    _git(tmp_path, "add", "reports")
    _git(tmp_path, "commit", "-qm", "capture baseline")
    (tmp_path / newer).parent.mkdir(parents=True)
    _git(tmp_path, "mv", str(older), str(newer))
    assert bpa.dirty_postdeploy_payload_paths(tmp_path) == [newer]
    added = Path("reports/external_links_2026-08-26.json")
    (tmp_path / added).write_text("fresh evidence")
    _git(tmp_path, "add", "--", str(added))
    assert bpa.dirty_postdeploy_payload_paths(tmp_path) == sorted([newer, added])


def test_only_exact_pinned_archive_urls_stop_protecting_local_projection_bytes(
    tmp_path,
):
    target = "reports/paired_publications_2026-08-25.json"
    pinned = "https://github.com/docxology/docxology/blob/" + "a" * 40 + "/" + target
    assert report_references.local_report_paths(pinned) == set()
    assert (
        report_references.local_report_paths(pinned.replace("/blob/", "/tree/"))
        == set()
    )
    assert report_references.local_report_paths(pinned + " and " + target) == {target}
    for prefix in (
        "https://example.org/redirect?next=",
        "https://danielarifriedman.com/redirect?next=",
        "/redirect?next=",
        "//example.org/redirect?next=",
    ):
        assert report_references.local_report_paths(prefix + pinned) == {target}
    for url in (
        "https://danielarifriedman.com/" + target,
        pinned.replace("a" * 40, "main"),
        pinned.replace("a" * 40, "a" * 39),
        pinned.replace("github.com", "github.com.example.invalid"),
        pinned.replace("/docxology/docxology/", "/someone/another/"),
        pinned.replace("a" * 40, "a" * 41),
    ):
        assert report_references.local_report_paths(url) == {target}
    _git(tmp_path, "init", "-q")
    source = tmp_path / "source.md"
    source.write_text(pinned)
    assert target not in report_references.referenced_report_paths(tmp_path)
    _git(tmp_path, "add", "source.md")
    assert target not in report_references.referenced_report_paths(tmp_path)
    source.write_text(pinned + " Local citation: " + target)
    assert target in report_references.referenced_report_paths(tmp_path)


@pytest.fixture
def candidate_link_bundle(tmp_path):
    from check_external_links import collect_urls, scan_files
    from build_external_link_triage import outputs

    _git(tmp_path, "init", "-q")
    _git(tmp_path, "config", "user.email", "test@example.invalid")
    _git(tmp_path, "config", "user.name", "Pages fixture")
    (tmp_path / "README.md").write_text("https://example.org/baseline\n")
    report = tmp_path / "reports/external_links_2026-08-25.json"
    report.parent.mkdir()
    report.write_text("{}\n")
    for suffix in ("json", "md"):
        (report.parent / f"external_links_triage_2026-08-25.{suffix}").write_text(
            "baseline\n"
        )
    _git(tmp_path, "add", ".")
    _git(tmp_path, "commit", "-qm", "baseline")
    head = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=tmp_path, text=True
    ).strip()
    # This is the real intake trigger: a new source URL absent from the old scan.
    (tmp_path / "README.md").write_text(
        "https://example.org/baseline\nhttps://example.org/new-work\n"
    )
    sources = collect_urls(tmp_path)
    payload = {
        "generated_at": "2026-08-25T12:00:00Z",
        "source_commit": head,
        "source_worktree_clean": False,
        "scope": scan_files(tmp_path),
        "total_unique_urls": len(sources),
        "checked_urls": len(sources),
        "unchecked_urls": 0,
        "ok": len(sources),
        "warnings": 0,
        "results": [
            {
                "url": url,
                "sources": values,
                "ok": True,
                "status": 200,
                "method": "HEAD",
                "error": "",
            }
            for url, values in sorted(sources.items())
        ],
    }
    report.write_text(json.dumps(payload) + "\n")
    for target, content in outputs(report, repo_root=tmp_path).items():
        target.write_text(content)
    return tmp_path, report, payload


def test_complete_candidate_link_bundle_is_opt_in_and_no_write(
    candidate_link_bundle, monkeypatch
):
    root, report, _payload = candidate_link_bundle
    paths = [report, *sorted(report.parent.glob("external_links_triage_*"))]
    before = {path: path.read_bytes() for path in paths}
    assert bpa.dirty_postdeploy_payload_paths(root) == sorted(
        path.relative_to(root) for path in paths
    )
    assert (
        bpa.dirty_postdeploy_payload_paths(
            root, allow_dirty_prepayload_source_snapshot=True
        )
        == []
    )
    monkeypatch.setattr(bpa, "REPO_ROOT", root)
    monkeypatch.setattr(bpa, "ARTIFACT_MANIFEST", root / "data/absent.json")
    monkeypatch.setattr(
        bpa, "_relative_paths", lambda: [path.relative_to(root) for path in paths]
    )
    original_source_path = bpa.source_path
    monkeypatch.setattr(
        bpa,
        "source_path",
        lambda path, **kw: original_source_path(
            path, repo_root=kw.get("repo_root", root)
        ),
    )
    with pytest.raises(SystemExit, match="dirty post-deploy"):
        bpa.projected_size()
    count, size = bpa.projected_size(allow_dirty_prepayload_source_snapshot=True)
    assert count == len(paths) and size == sum(
        len(content) for content in before.values()
    )
    assert {path: path.read_bytes() for path in paths} == before


@pytest.mark.parametrize(
    "case",
    [
        "wrong-head",
        "clean",
        "missing-primary",
        "malformed",
        "not-object",
        "incomplete",
        "stale-sources",
        "stale-scope",
        "unchecked",
        "missing-triage-json",
        "missing-triage-md",
        "forged-triage-json",
        "forged-triage-md",
        "wrong-date",
        "bad-timestamp",
        "naive-timestamp",
        "duplicate-url",
        "unexpected-url",
        "new-source-url",
        "untracked-primary",
        "untracked-triage",
    ],
)
def test_candidate_link_bundle_rejects_stale_or_forged_inputs(
    candidate_link_bundle, case
):
    root, report, payload = candidate_link_bundle
    if case == "wrong-head":
        payload["source_commit"] = "0" * 40
    elif case == "clean":
        payload["source_worktree_clean"] = True
    elif case == "incomplete":
        payload["results"].pop()
    elif case == "stale-sources":
        payload["results"][0]["sources"] = []
    elif case == "stale-scope":
        payload["scope"] = []
    elif case == "unchecked":
        payload["unchecked_urls"] = 1
    elif case == "wrong-date":
        payload["generated_at"] = "2026-08-24T12:00:00Z"
    elif case == "bad-timestamp":
        payload["generated_at"] = "2026-08-25Tinvalid"
    elif case == "naive-timestamp":
        payload["generated_at"] = "2026-08-25T12:00:00"
    elif case == "duplicate-url":
        payload["results"].append(dict(payload["results"][0]))
    elif case == "unexpected-url":
        payload["results"][0]["url"] = "https://example.org/unexpected"
    report.write_text(json.dumps(payload) + "\n")
    if case == "untracked-primary":
        _git(root, "rm", "--cached", "--", str(report.relative_to(root)))
    elif case == "untracked-triage":
        _git(
            root, "rm", "--cached", "--", "reports/external_links_triage_2026-08-25.md"
        )
    elif case == "missing-primary":
        report.unlink()
    elif case == "malformed":
        report.write_text("not JSON")
    elif case == "not-object":
        report.write_text("[]")
    elif case.startswith(("missing-triage-", "forged-triage-")):
        suffix = case.rsplit("-", 1)[1]
        target = report.parent / f"external_links_triage_2026-08-25.{suffix}"
        if case.startswith("missing"):
            target.unlink()
        else:
            target.write_text("forged\n")
    elif case == "new-source-url":
        with (root / "README.md").open("a") as output:
            output.write("https://example.org/unscanned\n")
    assert not bpa.is_current_dirty_prepayload_link_snapshot(
        report.relative_to(root), root
    )
    assert bpa.dirty_postdeploy_payload_paths(
        root, allow_dirty_prepayload_source_snapshot=True
    )


def test_candidate_link_bundle_does_not_relax_unrelated_or_invalid_paths(
    candidate_link_bundle,
):
    root, report, _payload = candidate_link_bundle
    for path in [
        Path("reports/live_site_verification_2026-08-25.json"),
        Path("reports/external_links_2026-08-25.md"),
        Path("reports/external_links_2026-02-30.json"),
        Path("nested/reports/external_links_2026-08-25.json"),
    ]:
        assert not bpa.is_current_dirty_prepayload_link_snapshot(path, root)
    _git(root, "add", ".")
    _git(root, "commit", "-qm", "land source evidence")
    assert not bpa.is_current_dirty_prepayload_link_snapshot(
        report.relative_to(root), root
    )


@pytest.fixture
def root_bound_pages(tmp_path, monkeypatch):
    import importlib.util

    current = tmp_path / "current"
    foreign = tmp_path / "foreign"
    current.mkdir()
    script = foreign / "code/orchestrators/build_pages_artifact.py"
    script.parent.mkdir(parents=True)
    script.write_bytes(Path(bpa.__file__).read_bytes())
    foreign_report = foreign / "reports/external_links_2031-02-03.json"
    foreign_report.parent.mkdir()
    foreign_report.write_text("foreign baseline\n")
    (current / "index.html").write_text("<main>Current public fixture</main>\n")
    for repo in (current, foreign):
        _git(repo, "init", "-q")
        _git(repo, "config", "user.name", "Fixture")
        _git(repo, "config", "user.email", "fixture@example.invalid")
        _git(repo, "config", "commit.gpgsign", "false")
        _git(repo, "add", ".")
        _git(repo, "commit", "-qm", "fixture baseline")
    # Import a real module in the foreign root, then select the current root.
    # Its guard keeps the foreign default: only explicit production arguments
    # can cross this boundary, without replacing or delegating the guard.
    spec = importlib.util.spec_from_file_location("root_boundary_pages_fixture", script)
    module = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, spec.name, module)
    monkeypatch.setattr(sys, "path", list(sys.path))
    spec.loader.exec_module(module)
    module.REPO_ROOT = current
    module.ARTIFACT_MANIFEST = current / "data/pages-artifact-manifest.json"
    module.GROWTH_REPORT = current / "reports/pages_artifact_growth_2031-02-03.json"
    original_source_path = module.source_path
    module.source_path = lambda path: original_source_path(path, repo_root=current)
    # Exercise real public rendering to prepare a stable, committed manifest.
    # The foreign root is still clean during this setup.
    module.write_manifest()
    module.write_manifest()
    _git(current, "add", ".")
    _git(current, "commit", "-qm", "fixture control tail")
    foreign_report.write_text("changed foreign evidence\n")
    assert module.dirty_postdeploy_payload_paths(current) == []
    assert module.dirty_postdeploy_payload_paths(foreign) == [
        foreign_report.relative_to(foreign)
    ]
    return module, current, foreign_report


def test_pages_assembly_preserves_sources_and_unrelated_outputs(root_bound_pages, tmp_path):
    module, repo, _ = root_bound_pages
    unrelated = tmp_path / "existing"
    unrelated.mkdir()
    sentinel = unrelated / "notes.txt"
    sentinel.write_text("keep these notes")
    alias = tmp_path / "source-alias"
    alias.symlink_to(repo, target_is_directory=True)
    for destination in (repo, repo.parent, repo / ".git", repo / "data", alias / "data", unrelated):
        with pytest.raises(SystemExit, match="Pages output"):
            module.assemble(destination)
        assert (repo / "index.html").is_file()
        assert sentinel.read_text() == "keep these notes"


@pytest.mark.parametrize("location", ["_site", "external"])
def test_pages_assembly_replaces_only_previous_projection(root_bound_pages, tmp_path, location):
    module, repo, _ = root_bound_pages
    destination = repo / "_site" if location == "_site" else tmp_path / "external"
    destination.mkdir()
    module.assemble(destination)
    first_version = (destination / "index.html").read_bytes()
    (repo / "index.html").write_text("<main>New fixture</main>\n")

    extra = destination / "notes.txt"
    extra.write_text("keep this file")
    with pytest.raises(SystemExit, match="unexpected path"):
        module.assemble(destination)
    assert extra.read_text() == "keep this file"
    assert (destination / "index.html").read_bytes() == first_version

    extra.unlink()
    module.assemble(destination)
    assert (destination / "index.html").read_bytes() == (repo / "index.html").read_bytes()


def test_pages_copy_failure_preserves_prior_build_for_retry(root_bound_pages, tmp_path, monkeypatch):
    module, repo, _ = root_bound_pages
    destination = tmp_path / "output" / "site"
    module.assemble(destination)
    first_version = (destination / "index.html").read_bytes()
    (repo / "index.html").write_text("<main>New fixture</main>\n")
    original_copy = module.shutil.copy2

    def fail_after_first_copy(source, target):
        if source.name == "index.html":
            raise OSError("interrupted copy")
        return original_copy(source, target)

    with monkeypatch.context() as patch:
        patch.setattr(module.shutil, "copy2", fail_after_first_copy)
        with pytest.raises(OSError, match="interrupted copy"):
            module.assemble(destination)
    assert (destination / "index.html").read_bytes() == first_version
    assert list(destination.parent.iterdir()) == [destination]
    module.assemble(destination)
    assert (destination / "index.html").read_bytes() == (repo / "index.html").read_bytes()


@pytest.mark.parametrize("replacement_occupied", [False, True])
def test_pages_install_failure_preserves_previous_build(
    root_bound_pages, tmp_path, monkeypatch, replacement_occupied
):
    module, repo, _ = root_bound_pages
    destination = tmp_path / "output" / "site"
    module.assemble(destination)
    original = (destination / "index.html").read_bytes()
    (repo / "index.html").write_text("<main>replacement</main>")
    rename = Path.rename

    def fail_install(path, target):
        if path.name == "_site" and target == destination:
            if replacement_occupied:
                target.mkdir()
                (target / "notes.txt").write_text("unrelated")
            raise OSError("interrupted publication")
        return rename(path, target)

    monkeypatch.setattr(Path, "rename", fail_install)
    if replacement_occupied:
        with pytest.raises(RuntimeError, match="previous Pages build kept"):
            module.assemble(destination)
        [previous] = destination.parent.glob(".pages-previous-*/previous")
        assert (previous / "index.html").read_bytes() == original
        assert (destination / "notes.txt").read_text() == "unrelated"
    else:
        with pytest.raises(OSError, match="interrupted publication"):
            module.assemble(destination)
        assert (destination / "index.html").read_bytes() == original
        assert list(destination.parent.iterdir()) == [destination]


@pytest.mark.parametrize("operation", ["write", "check", "assemble", "size"])
def test_pages_operations_bind_current_root_with_real_public_outcomes(
    root_bound_pages, tmp_path, operation
):
    module, current, foreign_report = root_bound_pages
    expected = {
        "index.html",
        "data/pages-artifact-manifest.json",
        "reports/pages_artifact_growth_2031-02-03.json",
    }
    before = {name: (current / name).read_bytes() for name in expected}
    foreign_before = foreign_report.read_bytes()
    if operation == "write":
        payload = module.write_manifest()
        assert payload == json.loads(module.ARTIFACT_MANIFEST.read_text())
        assert {row["path"] for row in payload["included_files"]} == {"index.html"}
        assert payload["source_commit_at_generation"] == module._source_commit()
        assert module.GROWTH_REPORT.is_file()
    elif operation == "check":
        assert module.check_manifest() is None
    elif operation == "size":
        assert module.projected_size() == (
            len(expected),
            sum(map(len, before.values())),
        )
    else:
        output = tmp_path / "assembled"
        copied, size, omitted = module.assemble(output)
        actual = {
            path.relative_to(output).as_posix(): path.read_bytes()
            for path in output.rglob("*")
            if path.is_file()
        }
        assert actual == before
        assert (copied, size, omitted) == (
            len(expected),
            sum(map(len, before.values())),
            [],
        )
    assert {name: (current / name).read_bytes() for name in expected} == before
    assert foreign_report.read_bytes() == foreign_before


@pytest.mark.parametrize("operation", ["write", "check", "assemble", "size"])
def test_pages_current_root_still_blocks_dirty_evidence_before_any_write(
    root_bound_pages, tmp_path, operation
):
    module, current, foreign_report = root_bound_pages
    report = current / "reports/external_links_2031-02-04.json"
    report.write_text("current evidence baseline\n")
    _git(current, "add", "reports/external_links_2031-02-04.json")
    _git(current, "commit", "-qm", "current evidence baseline")
    report.write_text("changed current evidence\n")
    output = tmp_path / "assembled"
    output.mkdir()
    sentinel = output / "preserve.txt"
    sentinel.write_text("prior artifact\n")
    paths = (
        report,
        module.ARTIFACT_MANIFEST,
        module.GROWTH_REPORT,
        sentinel,
        foreign_report,
    )
    before = {path: path.read_bytes() for path in paths}
    calls = {
        "write": module.write_manifest,
        "check": module.check_manifest,
        "assemble": lambda: module.assemble(output),
        "size": module.projected_size,
    }
    with pytest.raises(SystemExit, match="reports/external_links_2031-02-04.json"):
        calls[operation]()
    assert {path: path.read_bytes() for path in before} == before


def test_manifest_summarizes_historical_full_text_variants(root_bound_pages):
    module, repo, _ = root_bound_pages
    paper = repo / "papers" / "2026_Example"
    paper.mkdir(parents=True)
    current = paper / "full_text.md"
    historical = paper / "full_text_before_2026-11-06.md"
    current.write_text("current paper text\n")
    historical.write_text("superseded paper text\n")
    only_historical = (
        repo / "papers" / "2026_OnlyHistorical" / "full_text_r2052.md"
    )
    only_historical.parent.mkdir(parents=True)
    only_historical.write_text("retained only full text\n")
    _git(repo, "add", "papers")
    _git(repo, "commit", "-qm", "paper full-text fixture")

    payload = module._manifest_payload()

    assert payload["omitted_full_text_variants"] == {
        "count": 1,
        "bytes": len("superseded paper text\n"),
        "examples": ["papers/2026_Example/full_text_before_2026-11-06.md"],
    }
    assert payload["media_plane"]["text_files"] == []
    included = {row["path"] for row in payload["included_files"]}
    assert "papers/2026_Example/full_text.md" in included
    assert "papers/2026_OnlyHistorical/full_text_r2052.md" in included


def test_manifest_records_current_full_text_on_the_media_plane(root_bound_pages):
    module, repo, _ = root_bound_pages
    data = repo / "data"
    data.mkdir(exist_ok=True)
    (data / "media-plane.json").write_text(
        json.dumps(
            {
                "base_url": "https://media.example.test",
                "full_text": True,
            }
        ),
        encoding="utf-8",
    )
    paper = repo / "papers" / "2026_Example"
    paper.mkdir(parents=True)
    current = paper / "full_text.md"
    text = b"current paper text\n"
    current.write_bytes(text)
    historical = paper / "full_text_before_2026-11-06.md"
    historical.write_text("superseded paper text\n")
    _git(repo, "add", "papers", "data")
    _git(repo, "commit", "-qm", "text media-plane fixture")

    payload = module._manifest_payload()

    assert payload["media_plane"]["text_files"] == [
        {
            "path": "papers/2026_Example/full_text.md",
            "bytes": len(text),
            "sha256": hashlib.sha256(text).hexdigest(),
        }
    ]
    included = {row["path"] for row in payload["included_files"]}
    assert "papers/2026_Example/full_text.md" not in included
    assert "papers/2026_Example/full_text_before_2026-11-06.md" not in included
    assert payload["omitted_full_text_variants"]["count"] == 1


def test_media_plane_only_publishes_current_reviewed_editions(root_bound_pages):
    module, repo, _ = root_bound_pages
    data = repo / "data"
    data.mkdir(exist_ok=True)
    (data / "media-plane.json").write_text(
        json.dumps({"base_url": "https://media.example.test"}),
        encoding="utf-8",
    )
    paper = repo / "papers" / "2026_Example"
    paper.mkdir(parents=True)
    current = paper / "current.pdf"
    historical = paper / "superseded.pdf"
    current.write_bytes(b"%PDF-1.7 current\n")
    historical.write_bytes(b"%PDF-1.7 superseded\n")
    (data / "paper-editions.json").write_text(
        json.dumps(
            {
                "entries": {
                    "2026_Example": {
                        "status": "current",
                        "local_pdf": "papers/2026_Example/current.pdf",
                    }
                }
            }
        ),
        encoding="utf-8",
    )
    _git(repo, "add", "papers", "data")
    _git(repo, "commit", "-qm", "media PDF fixture")

    payload = module._manifest_payload()

    assert payload["media_plane"]["files"] == [
        {
            "path": "papers/2026_Example/current.pdf",
            "bytes": len(b"%PDF-1.7 current\n"),
            "sha256": hashlib.sha256(b"%PDF-1.7 current\n").hexdigest(),
        }
    ]
    included = {row["path"] for row in payload["included_files"]}
    assert "papers/2026_Example/current.pdf" not in included
    assert "papers/2026_Example/superseded.pdf" not in included
    assert payload["omitted_paper_pdfs"]["count"] == 2
    assert paper_media_url(repo, current) == "https://media.example.test/papers/2026_Example/current.pdf"
    assert paper_media_url(repo, historical) == (
        "https://raw.githubusercontent.com/docxology/docxology/main/papers/2026_Example/superseded.pdf"
    )
