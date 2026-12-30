<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Manufacturing and quality control: where is an inspection worth the delay?

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25580538-blue)](https://doi.org/10.5281/zenodo.25580538)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026ManufacturingQualityControlWhere292.html) · [2026 Review · 04:54:44](https://www.youtube.com/watch?v=az3BW3_ymPo&t=17684s)

## Abstract

> Context. Manufacturing and quality control: where is an inspection worth the delay? This study addresses Where is an inspection worth the delay? within the Active Inference Institute GNN program, field: Industrial operations.
>
> Approach. - Four pinned synthetic nine-job two-machine permutation flow-shop mixes (mix 0 development; mixes 1–3 held out), three named supplier batches per mix (M{mix}-B{0..2}, 3 jobs each), processing times/due dates fixed separately from a latent batch-defect layer. - Two defect scenarios sharing the same batch-risk rotation (0.15, 0.50, 0.80): - independent: per-job uniform draw against its batch risk. - batch_correlated: one batch-level uniform draw flags the entire batch; matched marginal risk with stronger within-batch correlation. - Inspection/rework station between M1 and M2: inspection costs 2 ticks, rework for a caught defect costs 3 ticks; uninspected defective jobs escape. Every policy receives identical latent fault draws per mix/scenario (certificate in instance.json). - 12 policy configurations × 4 mixes × 2 scenarios = 96 rows: - spt_dispatch: shortest processing time order, no inspection. - periodic_inspection (k=1..4): SPT order, inspect every k-th job. - rolling_risk_aware (mu ∈ {0, 0.02, 0.05, 0.1, 0.2, 0.5, 1.0}): deterministic rollout choosing next job and inspection flag to minimize expected escaped risk (batch posterior, prior 0.25 / strength 2) plus mu × tardiness; inspection outcomes update the batch posterior. - Independent schedule validator checks permutation feasibility, inspection membership, completions, tardiness, caught/escaped accounting for all rows. - 7 tests, 5 evidence files (protocol, instance, schedule results, analysis, report), deterministic replay manifest.
>
> Findings. - Gate passes: 96 rows all feasible; matched latent faults across all policies; two known schedules (SPT and periodic k=2) replayed exactly and feasible; matched-tardiness comparison computed; within-budget candidates exist; correlated-defect sensitivity present. - Predefined budget: mean total tardiness per mix ≤ 80.0. - Independent, all 4 mixes: SPT 72.25 tardiness / 4.50 escaped per mix (0 inspections); periodic inspection has no configuration within budget (lowest tardiness 91.25, 2.25 escaped at k=2); rolling best within budget mu=0.1: 78.50 tardiness / 0.75 escaped (7.0 inspections). - Independent, held-out mixes 1–3: SPT 66.00 / 4.33 escaped; periodic none within budget (lowest 82.67 / 2.33 escaped); rolling mu=0.1: 75.00 / 1.00 escaped per mix (7.0 inspections). - Batch-correlated, all mixes: SPT 72.25 / 3.00 escaped; periodic none within budget (lowest 87.25 / 1.50 escaped); rolling mu=0.2: 75.50 / 0.50 escaped per mix (6.5 inspections). - Batch-correlated, held-out mixes: SPT 66.00 / 4.00 escaped; periodic none within budget (lowest 82.67 / 2.00 escaped); rolling mu=0.05: 73.67 / 0.67 escaped per mix (8.33 inspections). - Full inspection tradeoff: periodic k=1 catches all defects (0 escaped, 9.0 inspections) but costs 94.00 independent / 88.00 correlated mean tardiness, above budget; rolling mu=0 also catches all at 98.50 / 88.25. - Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
>
> Scope. Synthetic pinned two-machine permutation flow shop with a separate all-or-none batch-defect sensitivity layer; no public job-shop benchmark or measured defect/rework records were downloaded. Processing times and due dates do not depend on latent faults, and every policy shares identical latent faults per mix and scenario. No real quality-effect or factory performance claim follows. See docs/review.md (docs/review.md).
>
> Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated gate and release boundary. See [@fig:design], [@fig:results], [@fig:sensitivity] and [@fig:checks].
>
> Keywords: industrial operations; paired simulation; evidence registry; reproducibility
>
> This preprint reports controlled synthetic experiments. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source code and release: https://github.com/ActiveInferenceInstitute/gnn-domain-manufacturing · Release v2026.12.23 (https://github.com/ActiveInferenceInstitute/gnn-domain-manufacturing/releases/tag/v2026.12.23).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies` · `industrial operations` · `paired simulation` · `evidence registry`

## Methods

_No paper-specific methods have been summarized yet; see the abstract and the full text._

## Key Findings

_No paper-specific findings have been summarized yet; see the abstract and the full text._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-manufacturing](https://github.com/ActiveInferenceInstitute/gnn-domain-manufacturing)
- GitHub release: [v2026.12.23](https://github.com/ActiveInferenceInstitute/gnn-domain-manufacturing/releases/tag/v2026.12.23)
- DOI: [10.5281/zenodo.25580538](https://doi.org/10.5281/zenodo.25580538)
- Artifact DOI: [10.5281/zenodo.25580539](https://doi.org/10.5281/zenodo.25580539)
- Zenodo record: [https://zenodo.org/records/25580539](https://zenodo.org/records/25580539)
- Verified local copy of the current edition: [gnn-domain-manufacturing.pdf](gnn-domain-manufacturing.pdf)
- Current PDF (Zenodo, version 2026.12.23): [gnn-domain-manufacturing.pdf](https://zenodo.org/api/records/25580539/files/gnn-domain-manufacturing.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 069bfa2eeb8af4f7b96920561381d5995da9cc0e5fd1c1eaa0bfd210000b88e5

## Citation

> Daniel Ari Friedman (2026). *Manufacturing and quality control: where is an inspection worth the delay?*. Zenodo. DOI: 10.5281/zenodo.25580538. URL: https://doi.org/10.5281/zenodo.25580538.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
