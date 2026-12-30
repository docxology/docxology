<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 py-CIPro: Exact geometry of complete-intersection Calabi–Yau threefolds

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24352379-blue)](https://doi.org/10.5281/zenodo.24352379)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026PyCIProExactGeometry240.html) · [2026 Review · 04:15:38](https://www.youtube.com/watch?v=az3BW3_ymPo&t=15338s)

## Abstract

> py-CIPro provides Python bindings and exact native calculations for complete intersections in products of projective spaces. This release includes an interactive audit of the Riemann–Roch index fixed divisor on ambient CICY3 divisor lattices. The archive contains the software wheel, manuscript, graphical abstract, vector figures, and record-level analysis data. Source code: https://github.com/docxology/py-CIPro (release v0.9.3).

## Keywords

`Calabi–Yau threefolds` · `complete intersections` · `line-bundle cohomology` · `exact computation`

## Methods

- **Finite-difference fixed divisor audit of the Riemann–Roch index** — Evaluates the greatest common divisor of the Riemann–Roch polynomial across the full ambient divisor lattice using finite differences to distinguish configurations with identical Hodge numbers and cubic/Chern signatures.
- **Exact Euler, second Chern, and rational multiplication-map cohomology** — Recomputes Euler characteristics and second Chern pairings for all 7,890 archived CICY3 presentations and computes exact line-bundle cohomology dimensions on a specified smooth bicubic.

## Key Findings

- Finite-difference Riemann–Roch gcd invariants refine the 50 joint cubic/Chern signatures to 51 across 7,868 non-product CICY3 configurations, separating CIPro records 7626 (all even indices) and 7635 (index 5).
- Exhaustive integration reproduces the Euler characteristics and 51,606 second Chern pairings across all 7,890 pinned presentations; equal Hodge-pair weighting shifts median Euler characteristic from -40 to -62.
- Rational multiplication-map ranks on a specified smooth bicubic detect cohomology jumps away from the generic benchmark at 48 of 289 charges despite agreement on the index.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [docxology/py-CIPro](https://github.com/docxology/py-CIPro)
- GitHub release: [v0.9.3](https://github.com/docxology/py-CIPro/releases/tag/v0.9.3)
- DOI: [10.5281/zenodo.24352379](https://doi.org/10.5281/zenodo.24352379)
- Artifact DOI: [10.5281/zenodo.24352380](https://doi.org/10.5281/zenodo.24352380)
- Zenodo record: [https://zenodo.org/records/24352379](https://zenodo.org/records/24352379)
- Verified local copy of the current edition: [py-CIPro-manuscript.pdf](https://docxology.github.io/media/papers/2026_PyCIPro/py-CIPro-manuscript.pdf)
- Current PDF (Zenodo, version 0.9.3): [py-CIPro-manuscript.pdf](https://zenodo.org/api/records/24352380/files/py-CIPro-manuscript.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: [See Zenodo record](https://zenodo.org/records/24352379)

## Citation

> Daniel Ari Friedman (2026). *py-CIPro: Exact geometry of complete-intersection Calabi–Yau threefolds*. Zenodo. DOI: 10.5281/zenodo.24352379. URL: https://doi.org/10.5281/zenodo.24352379.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
