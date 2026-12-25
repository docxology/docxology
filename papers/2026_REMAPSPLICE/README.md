# REMAP and SPLICE: Replay and Intervention at a Shared Checkpoint

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25615072.svg)](https://doi.org/10.5281/zenodo.25615072)

---

## Abstract

Overview REMAP and SPLICE is the methods companion to MIRAGE. It specifies how to factor an optimizer step into row-wise movement allocation and within-row probability direction, replay budgets from donor or live trajectories, and branch at a shared checkpoint to exchange state and parameter components in controlled counterfactual experiments. What this release contains REMAP-SPLICE.pdf — the methods companion (Version 1.0.0, 24 December 2026), with cover, graphical abstract, formal definitions, propositions, equations, worked feasibility analysis, synthesis tables and an IEEE-style reference list. MIRAGE-1.0.0-source.zip — the shared Python and C++17 source, intervention modules, protocol definitions, tests, manuscript sources and analysis scripts. MIRAGE-1.0.0-evidence-summary.zip — the historical and prospective evidence summaries, qualification ledger, independent local readback and continuation checks. What the methods establish REMAP records per-row movement budgets and replays them on a common support. In the preserved five-layout historical study, direct donor replay recovered 75.80% of active clones, whereas recomputing logit budgets along the recipient's own trajectory recovered 90.17% and joint within-symbol reassignment reached 91.02%. The live-tape row reproduces live calculation exactly, validating the tape and deterministic playback machinery, while the 14.37-point gap between donor replay and live calculation is consistent across all 25 paired runs. SPLICE branches checkpoints to isolate common-feasibility movement, direction, probability base, gradient and Adam moment effects; the probability base accounts for the largest order-averaged contribution. Evidence boundary The historical five-layout results are conditional on the archived layouts, seeds and evaluation walks. The prospective 65-world campaign reported in the flagship paper is verified locally with an independent readback; a preserved 382-case cloud archive remains separate partial evidence and no cloud receipt is claimed. Feasibility filters, numerical failures and unavailable exchanges are retained without imputation. Code, data and citation Open-source software (MIT) and release artifacts: https://github.com/docxology/MIRAGE . Release: https://github.com/docxology/MIRAGE/releases/tag/v1.0.0 . This companion is licensed CC-BY-4.0. Cite this record using its concept DOI; cite the version DOI when referring to the exact files in Version 1.0.0. The flagship report is archived at https://doi.org/10.5281/zenodo.25615069 .

## Keywords

cognitive maps · perceptual aliasing · clone-structured graphs · spherical optimization · mirror descent · replay interventions · reproducibility

## Artifacts

| Field | Value |
|------|-------|
| **DOI** | [10.5281/zenodo.25615072](https://doi.org/10.5281/zenodo.25615072) |
| **Published** | 2026-12-24 |
| **Version** | 1.0.0 |
| **Zenodo record** | https://zenodo.org/records/25615072 |
| **GitHub release** | https://github.com/docxology/MIRAGE/releases/tag/v1.0.0 |
| **Source repository** | https://github.com/docxology/MIRAGE |

## Files

- `REMAP-SPLICE.pdf` - Zenodo PDF

## Citation

> Friedman, D. A. (2026). *REMAP and SPLICE: Replay and Intervention at a Shared Checkpoint*. Zenodo. DOI: 10.5281/zenodo.25615072. URL: https://doi.org/10.5281/zenodo.25615072.

## Related

- Zenodo record: https://zenodo.org/records/25615072
- GitHub release: https://github.com/docxology/MIRAGE/releases/tag/v1.0.0
- Source repository: https://github.com/docxology/MIRAGE
- [Full Bibliography](../../pages/BIBLIOGRAPHY.md) · [All Papers](../README.md)
