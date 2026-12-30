"""Resource changes must invalidate cached work and paper-page generation."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))

from docxology_tools.generation_plan import (  # noqa: E402
    LOCAL_GENERATION_STEPS,
    step_input_fingerprint,
    step_skip_reason,
)


REVIEW_INPUTS = ("data/review-2026.tsv", "code/src/review_2026.py")

COMMON_INPUTS = (
    ".gitignore",
    ".python-version",
    "pyproject.toml",
    "uv.lock",
    "data/works.json",
    "data/media-plane.json",
    "data/paper-editions.json",
    "data/scholar-pdf-projections.json",
    "data/work-identifiers.json",
    "pages/BIBLIOGRAPHY.md",
    "code/src/scholar_pdf_projection.py",
    "papers/paper_metadata.json",
    "papers/Example/metadata.json",
    "papers/Example/README.md",
    "papers/Example/AGENTS.md",
    "papers/Example/SKILL.md",
    "papers/Example/CITATION.cff",
    "papers/Example/full_text.md",
    "papers/Example/full_text_v0.1.md",
    "papers/Example/source_evidence.json",
    "papers/Example/manuscript.PDF",
    "papers/Example/images/page1.png",
    "papers/Example/social/images/manifest.json",
    "code/src/paper_artifacts.py",
    "code/src/paper_gallery.py",
    "code/src/site_nav.py",
    "code/src/archive_projection.py",
    "data/pages-archive-documents.json",
    "code/src/publication_revisions.py",
    "code/orchestrators/build_work_pages.py",
    "code/src/metadata_templates.py",
    "code/src/abstract_text.py",
    "code/src/work_visuals.py",
    "data/work-covers-manifest.json",
)


def _seed_page_inputs(tmp_path, step):
    for relative in (
        *COMMON_INPUTS,
        *REVIEW_INPUTS,
        "code/src/build_stamp.py",
        "papers/generated-documents.json",
        "data/publishing-status.json",
        "data/published-editions.json",
        "data/blake-index.json",
        "data/work-authors.json",
        "bibliography.bib",
        "code/src/author_entities.py",
        "pages/SOFTWARE.md",
        "code/src/software_table.py",
        "code/src/research_questions.py",
        "code/src/paper_bundles.py",
        "code/src/software_project_pages.py",
        "code/orchestrators/build_work_years.py",
        "code/src/metadata_templates.py",
        "code/src/work_schema.py",
        "code/src/series_catalog.py",
        "code/data/youtube_institute.json",
        "code/data/youtube_personal.json",
        "data/software-project-media.json",
        "data/work-figures-manifest.json",
        "assets/software-projects/fixture.webp",
        f"code/orchestrators/{step.script}",
    ):
        path = tmp_path / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("original\n", encoding="utf-8")
    before = step_input_fingerprint(step, tmp_path)
    assert before is not None, "the fixture must exercise cached generation"
    state = {step.identifier: before}
    assert step_skip_reason(step, state, tmp_path) is not None
    return state


@pytest.mark.parametrize("identifier", ["work-pages", "paper-pages"])
@pytest.mark.parametrize("changed_path", COMMON_INPUTS)
def test_paper_resource_changes_invalidate_page_generation(
    tmp_path, identifier, changed_path
):
    step = next(
        item for item in LOCAL_GENERATION_STEPS if item.identifier == identifier
    )
    state = _seed_page_inputs(tmp_path, step)

    (tmp_path / changed_path).write_text("changed\n", encoding="utf-8")

    assert step_skip_reason(step, state, tmp_path) is None


@pytest.mark.parametrize("identifier", ["work-pages", "paper-pages"])
def test_abstract_display_boundary_is_an_explicit_page_generation_input(identifier):
    step = next(
        item for item in LOCAL_GENERATION_STEPS if item.identifier == identifier
    )
    assert "code/src/abstract_text.py" in step.inputs


@pytest.mark.parametrize(
    "changed_path",
    [
        "data/publishing-status.json",
        "data/published-editions.json",
        "code/src/work_schema.py",
        "bibliography.bib",
        "data/work-authors.json",
        "code/src/author_entities.py",
        "pages/SOFTWARE.md",
        "code/src/software_table.py",
        "code/src/research_questions.py",
        "code/src/paper_bundles.py",
        "code/src/series_catalog.py",
        "code/data/youtube_institute.json",
        "code/data/youtube_personal.json",
    ],
)
def test_work_platform_citation_and_software_changes_invalidate_page_generation(
    tmp_path, changed_path
):
    test_paper_resource_changes_invalidate_page_generation(
        tmp_path, "work-pages", changed_path
    )


@pytest.mark.parametrize("identifier", ["work-pages", "paper-pages"])
def test_adding_another_pdf_invalidates_the_cached_selection(tmp_path, identifier):
    step = next(
        item for item in LOCAL_GENERATION_STEPS if item.identifier == identifier
    )
    state = _seed_page_inputs(tmp_path, step)
    (tmp_path / "papers/Example/supplement.pdf").write_bytes(b"new PDF")

    assert step_skip_reason(step, state, tmp_path) is None


def test_blake_index_changes_invalidate_work_page_generation(tmp_path):
    step = next(
        item for item in LOCAL_GENERATION_STEPS if item.identifier == "work-pages"
    )
    state = _seed_page_inputs(tmp_path, step)
    (tmp_path / "data/blake-index.json").write_text("changed\n", encoding="utf-8")
    assert step_skip_reason(step, state, tmp_path) is None


@pytest.mark.parametrize("identifier", ["work-pages", "work-year-pages", "paper-documents"])
@pytest.mark.parametrize("changed_path", REVIEW_INPUTS)
def test_review_changes_invalidate_all_recorded_work_links(tmp_path, identifier, changed_path):
    step = next(item for item in LOCAL_GENERATION_STEPS if item.identifier == identifier)
    state = _seed_page_inputs(tmp_path, step)
    (tmp_path / changed_path).write_text("updated review input\n", encoding="utf-8")
    assert step_skip_reason(step, state, tmp_path) is None
