"""Recorded pairing reports keep their legacy action-type name; readers translate it."""

import copy
import sys
from pathlib import Path

import pytest

# docxology_tools owns the canonical bootstrap; this locate makes the package importable.
_DOCXOLOGY_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_DOCXOLOGY_SRC) not in sys.path:
    sys.path.append(str(_DOCXOLOGY_SRC))

from docxology_tools.publication_pairing import (  # noqa: E402
    LEGACY_ACTION_TYPES,
    current_pairing_report,
)


def _legacy_report() -> dict:
    return {
        "actions": [
            {"action_type": "software_catalogued", "doi": "10.5281/zenodo.1"},
            {"action_type": "create_new", "doi": "10.5281/zenodo.2"},
        ],
        "counts": {"software_catalogued": 1, "create_new": 1},
    }


def test_legacy_action_type_is_translated_on_load():
    report = current_pairing_report(_legacy_report())
    assert [a["action_type"] for a in report["actions"]] == ["software_cataloged", "create_new"]
    assert report["counts"] == {"software_cataloged": 1, "create_new": 1}


def test_recorded_report_is_not_modified():
    recorded = _legacy_report()
    before = copy.deepcopy(recorded)
    current_pairing_report(recorded)
    assert recorded == before


def test_current_report_passes_through_unchanged():
    current = current_pairing_report(_legacy_report())
    assert current_pairing_report(current) == current


def test_every_legacy_name_maps_to_a_distinct_current_name():
    assert set(LEGACY_ACTION_TYPES.values()).isdisjoint(LEGACY_ACTION_TYPES)


def test_conflicting_legacy_and_current_counts_are_not_silently_overwritten():
    report = _legacy_report()
    report["counts"]["software_cataloged"] = 3
    with pytest.raises(ValueError, match="Ambiguous pairing counts"):
        current_pairing_report(report)
