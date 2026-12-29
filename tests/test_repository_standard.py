"""Repository-standard sanity tests for compliance-docxology."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_required_docs_exist() -> None:
    for rel in (
        "docs/README.md",
        "docs/repository-standard.md",
        "docs/documentation-index.md",
        "docs/verification.md",
        "docs/manuscript/config.yaml",
        "docs/manuscript/references.bib",
        "docs/api/README.md",
        "docs/api/index.md",
    ):
        assert (ROOT / rel).is_file(), rel


def test_manuscript_sections_exist() -> None:
    text = (ROOT / "docs" / "manuscript" / "config.yaml").read_text(encoding="utf-8")
    assert "files:" in text


def test_api_index() -> None:
    """Check the hand-maintained command table against the local source tree."""
    text = (ROOT / "docs/api/index.md").read_text(encoding="utf-8")
    commands = text.split("## Orchestrator entry points", 1)[1].split("\n## ", 1)[0]
    roles = {}
    for line in commands.splitlines():
        if not line.startswith("| `"):
            continue
        modules, description, inputs, outputs = (
            cell.strip() for cell in line.strip("|").split("|")
        )
        names = re.findall(r"`([a-zA-Z0-9_]+\.py)`", modules)
        assert names and description and inputs and outputs, line
        for name in names:
            assert (ROOT / "code/orchestrators" / name).is_file(), name
            assert name not in roles, name
            roles[name] = (inputs, outputs)

    catalog_inputs, catalog_outputs = roles["build_catalog.py"]
    for source in ("data/works.json", "data/software.json"):
        assert source in catalog_inputs and source not in catalog_outputs
    assert "data/catalog.json" in catalog_outputs and "catalog.html" in catalog_outputs
    review_inputs, review_outputs = roles["build_public_source_review.py"]
    ledger = "data/public-source-observation-decisions.json"
    assert ledger in review_inputs and ledger not in review_outputs
    for extension in ("json", "md"):
        assert f"reports/public_source_review_YYYY-MM-DD.{extension}" in review_outputs
