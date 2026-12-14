"""Strict YAML validation for every paper CFF."""

from __future__ import annotations

import sys
from pathlib import Path

# docxology_tools owns the canonical bootstrap; this locate makes the package importable.
_DOCXOLOGY_ROOT = Path(__file__).resolve().parents[1]
for _path in (_DOCXOLOGY_ROOT / "src", _DOCXOLOGY_ROOT / "orchestrators"):
    if str(_path) not in sys.path:
        sys.path.insert(0, str(_path))


import generate_citation_cff as cff  # noqa: E402


def _write_cff(papers_dir: Path, folder: str, text: str) -> Path:
    path = papers_dir / folder / "CITATION.cff"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def test_unescaped_inner_quote_is_rejected(tmp_path: Path):
    papers = tmp_path / "papers"
    path = _write_cff(
        papers,
        "2026_Example",
        "cff-version: 1.2.0\n"
        'title: "Before Pragmatism Had a Name: Blake\'s "America A Prophecy""\n',
    )

    failures = cff.cff_yaml_failures(papers)

    assert len(failures) == 1
    assert failures[0].startswith(f"Invalid CITATION.cff YAML: {path}: ")


def test_valid_cff_passes(tmp_path: Path):
    papers = tmp_path / "papers"
    _write_cff(
        papers,
        "2026_Example",
        "cff-version: 1.2.0\n"
        'title: "Example work"\n'
        "authors:\n"
        '  - family-names: "Friedman"\n'
        '    given-names: "Daniel Ari"\n',
    )

    assert cff.cff_yaml_failures(papers) == []
