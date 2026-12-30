<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Cascadian Synergetics: Synergetic Geometry, Shown and Checked, in Two Browser Games

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24508082-blue)](https://doi.org/10.5281/zenodo.24508082)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026CascadianSynergeticsSynergeticGeometry241.html) · [2026 Review · 02:23:49](https://www.youtube.com/watch?v=az3BW3_ymPo&t=8629s)

## Abstract

> Buckminster Fuller's synergetics measures space in tetrahedra, and its geometry usually reaches a reader as text, diagrams and tables of volumes. Cascadian Synergetics puts that geometry into two browser games set in a fog-bound Cascadian redwood grove, a first-person field station built on three.js and an illustrated storybook patrol drawn on a flat canvas, and holds what a player sees to the code that draws it. Neither game explains anything. Both run QuadCraft's quadray coordinates byte for byte and a JavaScript port of QuadMath's exact tetravolume, held to QuadMath's own answers on 245 tetrahedra.
>
> Three results follow from that code, each stated formally and each tested. Any four nodes of the isotropic vector matrix span a whole number of tetravolumes, and the lattice ensures it, not integer coordinates: 73 of 120 tetrahedra with arbitrary integer quadrays come out fractional. The jitterbug's volume runs from 20 at the vector equilibrium through 5√2 φ² ≈ 18.512 at the icosahedron to 4 at the octahedron, yet on leaving the vector equilibrium the convex hull of its vertices first swells to 20.44. Fuller's A modules divide the regular tetrahedron into 24 pieces of exactly 1/24, 12 of each hand.
>
> The paper is built the same way. Every number in it is computed by the games' code and injected as it renders, its figures are drawn from the same computations, and the repository's local checks fail when a number, an imported file or this PDF drifts from its source.
>
> Play both games: https://docxology.github.io/Cascadian_Synergetics/
>
> The field station: https://docxology.github.io/Cascadian_Synergetics/field-station/
>
> The storybook: https://docxology.github.io/Cascadian_Synergetics/storybook/
>
> Source code, tests and this paper: https://github.com/docxology/Cascadian_Synergetics
>
> QuadCraft, imported: https://github.com/docxology/QuadCraft
>
> QuadMath, imported: https://github.com/docxology/QuadMath
>
> Every archived version, always the latest: https://doi.org/10.5281/zenodo.24508082
>
> This record archives release 0.5.1 of docxology/Cascadian_Synergetics (https://github.com/docxology/Cascadian_Synergetics) (tag v0.5.1 (https://github.com/docxology/Cascadian_Synergetics/tree/v0.5.1), commit bb0371d (https://github.com/docxology/Cascadian_Synergetics/commit/bb0371d100872554d08ed05f5ccb1912b8b8217b)): the paper as rendered through the docxology/template (https://github.com/docxology/template) pipeline, and the source at that tag, which holds both games, their shared geometry, the vendored QuadCraft and QuadMath files, the local checks and the manuscript. The repository's code, its games and the paper are under the MIT licence; the vendored QuadCraft and QuadMath files keep their Apache-2.0 licence, whose text travels with them.

## Keywords

`synergetics` · `Buckminster Fuller` · `quadray coordinates` · `isotropic vector matrix` · `tetravolume` · `jitterbug` · `A quanta modules` · `browser games` · `Cascadia` · `reproducible research`

## Methods

- **Dual browser-game implementation over shared quadray and tetravolume** — Embeds Buckminster Fuller's synergetic geometry inside a Three.js first-person field station and a 2D canvas storybook patrol running QuadCraft's quadray coordinates byte-for-byte alongside a JavaScript port of QuadMath.
- **Code-computed manuscript token injection and jitterbug parameter sweep** — Generates every numerical claim and figure directly from the browser games' JavaScript geometry engine, including a 1,001-point sweep of the jitterbug transformation.

## Key Findings

- Any four nodes of the isotropic vector matrix span an integer tetravolume (verified across 245 tetrahedra against QuadMath), whereas 73 of 120 tetrahedra with arbitrary integer quadray coordinates yield fractional volumes.
- Under the games' jitterbug parametrization, volume passes from 20 (vector equilibrium) through 5*sqrt(2)*phi^2 (~18.512, icosahedron) to 4 (octahedron), while the convex hull of its vertices initially swells to 20.44 upon leaving the vector equilibrium.
- Fuller's A modules partition the regular tetrahedron into 24 equal-volume pieces of exact tetravolume 1/24 (12 of each handedness).

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [docxology/Cascadian_Synergetics](https://github.com/docxology/Cascadian_Synergetics)
- GitHub release: [v0.5.1](https://github.com/docxology/Cascadian_Synergetics/releases/tag/v0.5.1)
- DOI: [10.5281/zenodo.24508082](https://doi.org/10.5281/zenodo.24508082)
- Artifact DOI: [10.5281/zenodo.24511763](https://doi.org/10.5281/zenodo.24511763)
- Zenodo record: [https://zenodo.org/records/24508082](https://zenodo.org/records/24508082)
- Verified local copy of the current edition: [Cascadian_Synergetics-0.5.1.pdf](https://docxology.github.io/media/papers/2026_CascadianSynergetics/Cascadian_Synergetics-0.5.1.pdf)
- Current PDF (Zenodo, version 0.5.1): [Cascadian_Synergetics-0.5.1.pdf](https://zenodo.org/api/records/24511763/files/Cascadian_Synergetics-0.5.1.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: [See Zenodo record](https://zenodo.org/records/24508082)

## Citation

> Daniel Ari Friedman (2026). *Cascadian Synergetics: Synergetic Geometry, Shown and Checked, in Two Browser Games*. Zenodo. DOI: 10.5281/zenodo.24508082. URL: https://doi.org/10.5281/zenodo.24508082.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
