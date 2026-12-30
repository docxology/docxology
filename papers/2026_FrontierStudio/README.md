<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Frontier Studio

**Daniel Ari Friedman, Pru Mendez** (2026) · *Zenodo (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24690125-blue)](https://doi.org/10.5281/zenodo.24690125)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026FrontierStudio244.html) · [2026 Review · 02:49:18](https://www.youtube.com/watch?v=az3BW3_ymPo&t=10158s)

## Abstract

> The architecture paper describes how Frontier Studio uses one simulation to support three views and a reveal mechanic. It documents the shared model, the presentation interfaces, and the consequences of using a single simulation across the browser games.

## Keywords

`browser games` · `simulation architecture` · `interactive narrative`

## Methods

- **Single-writer fixed-step simulation across three read-only camera views** — Separates all mutable game state into one fixed-step simulation while driving top-down, chase, and first-person views strictly as pure read functions of that state.
- **Unified reveal ramp and layer-enforced TypeScript architecture** — Maps per-tile exploration through one pure reveal contract into five appearance and sound parameters across 228 TypeScript files in 18 import-checked layers.

## Key Findings

- Architecture contracts are stated as 49 explicit formal statements linked to enforcing source files, 12 diagrams, and a 17-check clean-export gate.
- Stored verification covers deterministic state-digest replays, 60 golden scenes, a >=1,000-state parity test, and byte-exact comparison against a slow reference renderer.
- Frame-budget measurements show all three views meet budget on fully explored scenes while exceeding budget on partly explored scenes.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [docxology/Frontier_Studio](https://github.com/docxology/Frontier_Studio)
- GitHub release: [v0.1.0](https://github.com/docxology/Frontier_Studio/releases/tag/v0.1.0)
- DOI: [10.5281/zenodo.24690125](https://doi.org/10.5281/zenodo.24690125)
- Artifact DOI: [10.5281/zenodo.24690126](https://doi.org/10.5281/zenodo.24690126)
- Verified local copy of the current edition: [Frontier_Studio_Architecture-0.1.0.pdf](https://docxology.github.io/media/papers/2026_FrontierStudio/Frontier_Studio_Architecture-0.1.0.pdf)
- Current PDF (Zenodo, version 0.1.0): [Frontier_Studio_Architecture-0.1.0.pdf](https://zenodo.org/api/records/24690126/files/Frontier_Studio_Architecture-0.1.0.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 37a000ee1960c8e4ae255d03ebf00a2033a143d78043e5195505c49c1b50a46b

## Citation

> Daniel Ari Friedman, Pru Mendez (2026). *Frontier Studio*. Zenodo (preprint). DOI: 10.5281/zenodo.24690125. URL: https://doi.org/10.5281/zenodo.24690125.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
