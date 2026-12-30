<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 REMAP and SPLICE: Replay and Intervention at a Shared Checkpoint

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25615072-blue)](https://doi.org/10.5281/zenodo.25615072)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026REMAPSPLICEReplayIntervention301.html) · [2026 Review · 01:44:40](https://www.youtube.com/watch?v=az3BW3_ymPo&t=6280s)

## Abstract

> Overview
>
> REMAP and SPLICE is the methods companion to MIRAGE. It specifies how to factor an optimizer step into row-wise movement allocation and within-row probability direction, replay budgets from donor or live trajectories, and branch at a shared checkpoint to exchange state and parameter components in controlled counterfactual experiments.
>
> What this release contains
>
> REMAP-SPLICE.pdf — the methods companion (Version 1.0.0, 24 December 2026), with cover, graphical abstract, formal definitions, propositions, equations, worked feasibility analysis, synthesis tables and an IEEE-style reference list.
>
> MIRAGE-1.0.0-source.zip — the shared Python and C++17 source, intervention modules, protocol definitions, tests, manuscript sources and analysis scripts.
>
> MIRAGE-1.0.0-evidence-summary.zip — the historical and prospective evidence summaries, qualification ledger, independent local readback and continuation checks.
>
> What the methods establish
>
> REMAP records per-row movement budgets and replays them on a common support. In the preserved five-layout historical study, direct donor replay recovered 75.80% of active clones, whereas recomputing logit budgets along the recipient's own trajectory recovered 90.17% and joint within-symbol reassignment reached 91.02%. The live-tape row reproduces live calculation exactly, validating the tape and deterministic playback machinery, while the 14.37-point gap between donor replay and live calculation is consistent across all 25 paired runs. SPLICE branches checkpoints to isolate common-feasibility movement, direction, probability base, gradient and Adam moment effects; the probability base accounts for the largest order-averaged contribution.
>
> Evidence boundary
>
> The historical five-layout results are conditional on the archived layouts, seeds and evaluation walks. The prospective 65-world campaign reported in the flagship paper is verified locally with an independent readback; a preserved 382-case cloud archive remains separate partial evidence and no cloud receipt is claimed. Feasibility filters, numerical failures and unavailable exchanges are retained without imputation.
>
> Code, data and citation
>
> Open-source software (MIT) and release artifacts: https://github.com/docxology/MIRAGE. Release: https://github.com/docxology/MIRAGE/releases/tag/v1.0.0. This companion is licensed CC-BY-4.0. Cite this record using its concept DOI; cite the version DOI when referring to the exact files in Version 1.0.0. The flagship report is archived at https://doi.org/10.5281/zenodo.25615069.

## Keywords

`cognitive maps` · `perceptual aliasing` · `clone-structured graphs` · `spherical optimization` · `mirror descent` · `replay interventions` · `reproducibility`

## Methods

_No paper-specific methods have been summarized yet; see the abstract and the full text._

## Key Findings

_No paper-specific findings have been summarized yet; see the abstract and the full text._

## Artifacts

- GitHub repository: [docxology/MIRAGE](https://github.com/docxology/MIRAGE)
- GitHub release: [v1.0.0](https://github.com/docxology/MIRAGE/releases/tag/v1.0.0)
- DOI: [10.5281/zenodo.25615072](https://doi.org/10.5281/zenodo.25615072)
- Zenodo record: [https://zenodo.org/records/25615072](https://zenodo.org/records/25615072)
- PDF: [REMAP-SPLICE.pdf](REMAP-SPLICE.pdf)
- PDF SHA-256: [See Zenodo record](https://zenodo.org/records/25615072)

## Citation

> Daniel Ari Friedman (2026). *REMAP and SPLICE: Replay and Intervention at a Shared Checkpoint*. Zenodo. DOI: 10.5281/zenodo.25615072. URL: https://doi.org/10.5281/zenodo.25615072.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
