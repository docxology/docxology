"""Regression coverage for canonical and artifact DOI metadata roles."""

from __future__ import annotations

import sys
from pathlib import Path

# docxology_tools owns the canonical bootstrap; this locate makes the package importable.
_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))


from docxology_tools.paper_metadata_schema import PaperMetadata  # noqa: E402


def test_schema_preserves_distinct_canonical_and_artifact_doi_fields():
    metadata = PaperMetadata.from_dict(
        {
            "title": "Example",
            "doi": "10.5281/zenodo.100",
            "doi_url": "https://doi.org/10.5281/zenodo.100",
            "artifact_doi": "10.5281/zenodo.101",
            "artifact_doi_url": "https://doi.org/10.5281/zenodo.101",
        }
    )

    assert metadata.artifact_doi == "10.5281/zenodo.101"
    assert (
        metadata.to_dict()["artifact_doi_url"] == "https://doi.org/10.5281/zenodo.101"
    )
    assert metadata.validate() == []


def test_schema_rejects_an_artifact_doi_without_a_canonical_identity():
    metadata = PaperMetadata.from_dict(
        {"title": "Example", "artifact_doi": "10.5281/zenodo.101"}
    )

    assert metadata.validate() == [
        "Missing both DOI and venue",
        "Artifact DOI requires a canonical DOI",
    ]


def test_schema_round_trip_preserves_the_explicit_source_pdf_choice():
    metadata = PaperMetadata.from_dict(
        {"title": "Example", "venue": "Example venue", "primary_pdf": "manuscript.pdf"}
    )

    restored = PaperMetadata.from_dict(metadata.to_dict())
    assert restored.primary_pdf == "manuscript.pdf"
    assert restored.validate() == []


def test_schema_accepts_manually_reviewed_pairing_confidence():
    metadata = PaperMetadata.from_dict(
        {
            "title": "Example",
            "venue": "Example venue",
            "pairing_confidence": "manually_reviewed",
        }
    )
    assert metadata.validate() == []
