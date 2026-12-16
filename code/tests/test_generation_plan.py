"""The write pipeline and no-write gate must share one complete plan."""

from __future__ import annotations

import sys
from pathlib import Path

# docxology_tools owns the canonical bootstrap; this locate makes the package importable.
_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))


from docxology_tools.generation_plan import (  # noqa: E402
    EXCLUDED_OPERATIONS,
    LOCAL_GENERATION_STEPS,
    GenerationStep,
    coverage_errors,
)
import regenerate_all  # noqa: E402


def test_media_configuration_invalidates_exports_and_edition_dependent_pages():
    inputs = {step.identifier: step.inputs for step in LOCAL_GENERATION_STEPS}
    for name in ("export-bibliography", "sync-publications"):
        for suffix in ("", "-final"):
            assert "data/media-plane.json" in inputs[name + suffix]
    for name in ("work-pages", "paper-pages", "paper-documents", "paper-bundles"):
        assert {"data/paper-editions.json", "data/media-plane.json"} <= set(inputs[name])


def test_every_local_writer_has_a_non_writing_check_and_drives_regenerate_all():
    assert coverage_errors() == []
    assert regenerate_all.CHAIN == [
        (step.script, list(step.write_args)) for step in LOCAL_GENERATION_STEPS
    ]
    assert any(step.script == "regenerate_docs.py" for step in LOCAL_GENERATION_STEPS)
    assert any(
        step.script == "generate_citation_cff.py" for step in LOCAL_GENERATION_STEPS
    )
    assert any(
        step.script == "render_github_inventory.py" for step in LOCAL_GENERATION_STEPS
    )
    assert any(
        step.script == "generate_pillar_pages.py" for step in LOCAL_GENERATION_STEPS
    )


def test_coverage_check_rejects_a_writer_without_a_check_fixture(tmp_path):
    fixture = tmp_path / "fixture.py"
    fixture.write_text("# fixture\n", encoding="utf-8")
    incomplete = GenerationStep("fixture", "fixture.py", (), (), "negative fixture")
    assert coverage_errors((incomplete,), (), tmp_path) == [
        "fixture: missing no-write check arguments"
    ]


def test_coverage_check_rejects_an_unclassified_writer(tmp_path):
    (tmp_path / "unclassified.py").write_text(
        'from pathlib import Path\nPath("output.txt").write_text("x")\n',
        encoding="utf-8",
    )

    assert coverage_errors((), (), tmp_path) == [
        "unclassified write-capable orchestrators: unclassified.py"
    ]


def test_coverage_check_detects_an_open_write_bypass(tmp_path):
    (tmp_path / "open_writer.py").write_text(
        'with open("output.txt", "w", encoding="utf-8") as handle:\n    handle.write("x")\n',
        encoding="utf-8",
    )

    assert coverage_errors((), (), tmp_path) == [
        "unclassified write-capable orchestrators: open_writer.py"
    ]


def test_coverage_check_detects_a_path_open_write_bypass(tmp_path):
    (tmp_path / "path_open_writer.py").write_text(
        'Path("output.txt").open("w", encoding="utf-8")\n',
        encoding="utf-8",
    )

    assert coverage_errors((), (), tmp_path) == [
        "unclassified write-capable orchestrators: path_open_writer.py"
    ]


def test_network_manual_and_destructive_operations_are_explicitly_excluded():
    categories = {entry.script: entry.category for entry in EXCLUDED_OPERATIONS}
    assert categories["prune_old_reports.py"] == "destructive/manual-review"
    assert categories["refresh_public_sources.py"] == "network"
    assert categories["verify_live_site.py"] == "network/post-deploy"
    assert categories["fetch_youtube_data.py"] == "network/cache-refresh/manual-review"
    assert (
        categories["record_scholar_observation.py"] == "source-authoring/manual-review"
    )


def test_scholar_audit_hashes_normalized_pages_before_catalog_consumption():
    order = [step.identifier for step in LOCAL_GENERATION_STEPS]
    assert order.index("work-pages") < order.index("scholar-readiness")
    assert order.index("seo-security") < order.index("scholar-readiness")
    assert order.index("agent-navigation") < order.index("scholar-readiness")
    assert order.index("scholar-readiness") < order.index("catalog")
