# MIRAGE: Map Inference and Recovery in Aliased Graph Environments

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25615069.svg)](https://doi.org/10.5281/zenodo.25615069)

---

## Abstract

Overview MIRAGE studies how the parameterization of a transition model changes what an optimizer learns when different places look alike. Starting from an independent audit of the spherical transition coordinates used by Lázaro-Gredilla et al. (2026), it combines formal optimization geometry, controlled replay and checkpoint interventions, and a pre-specified 65-world campaign spanning symbolic and visual observation tracks. What this release contains MIRAGE.pdf — the flagship research report (Version 1.0.0, 24 December 2026), with cover, graphical abstract, numbered sections and equations, formal definitions and propositions, and an IEEE-style reference list. MIRAGE-1.0.0-source.zip — complete Python and C++17 source, protocol definitions, tests, manuscript sources, analysis scripts and release metadata. docxology_mirage-1.0.0-py3-none-any.whl — installable software package for the release. MIRAGE-1.0.0-evidence-summary.zip — qualification ledger, independent local readback, continuation checks, effect tables, failure records and masked-outcome summary. Headline findings In the verified local campaign (650 cases, 77,350 slots, 70,200 result groups), the signed-root Adam update outperformed ordinary logits in correct-successor mass by +47.35 percentage points on symbolic observations and +45.93 points on visual codes, with all 48/48 held-out worlds positive in each track. Post-Adam rescaling of logits hurt on both tracks ( −9.62 and −7.63 points ; 0/48 positive worlds). The same ranking appears in active-clone recovery, localization and predictive loss. Replay interventions show that copying row movement budgets from another learner loses 14.37 points relative to recomputing budgets on the recipient's own trajectory, and common-checkpoint experiments locate the largest contribution in the probability base. Evidence boundary The 650-case campaign ran locally on Apple Silicon under recorded protocol e94c671ad9d06527c0fb40d75a718c2d987246e458c5582b4f0b52c5e0b9cf5b and the frozen engine c1d8d4b12a435afb3a2400af2b5fd5368dd0524dff2bc1751563f806448782d3 . Strict campaign verification, archive qualification and an independent local readback passed. Reverse-match and exponentiated-gradient failure continuations were checked separately after qualification. A preserved 382-case cloud archive remains separate partial evidence; no cloud receipt is claimed, and local and cloud cells are never pooled because signed-root trajectories are sensitive to compiler and arithmetic details. All estimates are conditional on the frozen worlds, seeds and evaluation walks. Code, data and citation Open-source software (MIT) and release artifacts: https://github.com/docxology/MIRAGE . Release: https://github.com/docxology/MIRAGE/releases/tag/v1.0.0 . The report is licensed CC-BY-4.0. Cite this record using its concept DOI; cite the version DOI when referring to the exact files in Version 1.0.0. The methods companion is archived at https://doi.org/10.5281/zenodo.25615072 .

## Keywords

cognitive maps · perceptual aliasing · clone-structured graphs · spherical optimization · mirror descent · replay interventions · reproducibility

## Artifacts

| Field | Value |
|------|-------|
| **DOI** | [10.5281/zenodo.25615069](https://doi.org/10.5281/zenodo.25615069) |
| **Published** | 2026-12-24 |
| **Version** | 1.0.0 |
| **Zenodo record** | https://zenodo.org/records/25615069 |
| **GitHub release** | https://github.com/docxology/MIRAGE/releases/tag/v1.0.0 |
| **Source repository** | https://github.com/docxology/MIRAGE |

## Files

- `MIRAGE.pdf` - Zenodo PDF

## Citation

> Friedman, D. A. (2026). *MIRAGE: Map Inference and Recovery in Aliased Graph Environments*. Zenodo. DOI: 10.5281/zenodo.25615069. URL: https://doi.org/10.5281/zenodo.25615069.

## Related

- Zenodo record: https://zenodo.org/records/25615069
- GitHub release: https://github.com/docxology/MIRAGE/releases/tag/v1.0.0
- Source repository: https://github.com/docxology/MIRAGE
- [Full Bibliography](../../pages/BIBLIOGRAPHY.md) · [All Papers](../README.md)
