<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Rendering H3 Cells on Mercator and Dymaxion Maps

**Daniel Ari Friedman** (2026) · *Zenodo (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24796566-blue)](https://doi.org/10.5281/zenodo.24796566)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026RenderingH3CellsMercator246.html) · [2026 Review · 05:01:46](https://www.youtube.com/watch?v=az3BW3_ymPo&t=18106s)

## Abstract

> The preprint compares how the same H3 cells are drawn on tiled Mercator maps and an unfolded Dymaxion net. It documents the coordinate and seam rules, checks point round trips and rendered edges, and distinguishes distortion from the completeness of a bounded viewport sampler.

## Keywords

`H3` · `cartography` · `Mercator` · `Dymaxion` · `map distortion` · `geospatial sampling`

## Methods

- **Coordinate-order interface specification and round-trip grid testing** — Separates Leaflet/H3 latitude-first boundaries from D3/GeoJSON longitude-first coordinates and tests point projection round-trip residuals across a 2,376-point grid and six cities.
- **Bounded viewport sampling comparison and spherical tangent distortion** — Compares the 121-probe-per-resolution sampler against exhaustive H3 cell-center references through resolution 4 and estimates local Jacobian stretch via calibrated coarse/fine spherical stencils.

## Key Findings

- Deduplicated sampling across resolutions 0–15 sends at most 16 × 121 = 1,936 H3 IDs to the renderer; the Airocean grid maximum round-trip residual occurred at -30° latitude, 102.5° longitude.
- At the antimeridian at resolution 4, 101 of 121 endpoint-grid probes had centers inside the window against 3,497 reference centers (83.5% center precision, 2.89% recall; 3.46% with midpoint probes).
- Distortion stencils filter step-size sensitivity (>0.001 relative Frobenius difference between h=0.05° and h=0.025°) to separate local Jacobian stretch from globe-scale cell area.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [docxology/h3-dymaxion](https://github.com/docxology/h3-dymaxion)
- GitHub release: [manuscript-v1](https://github.com/docxology/h3-dymaxion/releases/tag/manuscript-v1)
- DOI: [10.5281/zenodo.24796566](https://doi.org/10.5281/zenodo.24796566)
- Artifact DOI: [10.5281/zenodo.24796567](https://doi.org/10.5281/zenodo.24796567)
- Zenodo record: [https://zenodo.org/records/24796567](https://zenodo.org/records/24796567)
- Verified local copy of the current edition: [h3-dymaxion.pdf](https://docxology.github.io/media/papers/2026_H3Dymaxion/h3-dymaxion.pdf)
- Current PDF (Zenodo, version manuscript-v1): [h3-dymaxion.pdf](https://zenodo.org/api/records/24796567/files/h3-dymaxion.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: a83a55a0848cd73087a75f07d3cfe8d127984afe304cc9dc23e725ee10d3d2ff

## Citation

> Daniel Ari Friedman (2026). *Rendering H3 Cells on Mercator and Dymaxion Maps*. Zenodo (preprint). DOI: 10.5281/zenodo.24796566. URL: https://doi.org/10.5281/zenodo.24796566.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
