<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Motor learning and tool use: did the tool change, or did the movement drift?

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25580562-blue)](https://doi.org/10.5281/zenodo.25580562)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026MotorLearningToolUse295.html) · [2026 Review · 05:15:12](https://www.youtube.com/watch?v=az3BW3_ymPo&t=18912s)

## Abstract

> Context. Motor learning and tool use: did the tool change, or did the movement drift? This study addresses Did the tool change, or did the movement drift? within the Active Inference Institute GNN program, field: Embodiment.
>
> Approach. - 24 synthetic participants (16 development, 8 held-out by participant ID), 60 trials each, 4-trial alternating cue A/B blocks: baseline trials 1–8 (0°), perturbation trials 9–45 (+30° cue A / −25° cue B), washout trials 46–60 (0°). Population two-rate parameters [a_fast, b_fast, a_slow, b_slow] = [0.65, 0.35, 0.95, 0.08]; deterministic per-participant heterogeneity ±0.05 fast / ±0.02 slow; noise sd 1.2°. - Models compared, each fit by deterministic grid search on development participants only: - two_rate_state_space: single context-agnostic fast/slow adaptation. - contextual_learner: separate two-rate states per cue A/B. - Scoring: held-out trial MSE, context-switch trial MSE, first-washout aftereffect error, washout MAE, and half-recovery trial error. - Known single-context 30° step recovery curve with preregistered criterion: |first washout error| ≥ 5° and half-recovery ≤ 10 trials; both model classes independently reproduce the reference recurrence. - Active calibration simulation on held-out participants with budget 3 aim reports each: no_calibration, fixed_schedule (trials 16/26/36), active_large_error (|predicted error| ≥ 10°, 4-trial cooldown). - 7 tests, 5 evidence files (protocol, trial data, results, analysis, report), deterministic replay manifest.
>
> Findings. - Gate passes: participant split disjoint; known recovery curve reproduced (max abs diff 0.0 for both models; first washout −20.358°, half-recovery 1 trial); preregistered recovery criterion met; contextual grid fit recovers exact population parameters [0.65, 0.35, 0.95, 0.08]; mechanism distinction rule passes; calibration budget respected; fixed schedule beats no calibration. - Held-out model comparison: - two_rate_state_space: fitted [0.5, 0.25, 0.98, 0.04], held-out MSE 197.702, switch-trial MSE 333.021, aftereffect error 19.823°, washout MAE 6.925°, half-life error 8.625 trials. - contextual_learner: fitted [0.65, 0.35, 0.95, 0.08], held-out MSE 11.660, switch-trial MSE 12.037, aftereffect error 4.388°, washout MAE 3.073°, half-life error 0.125 trials. - Calibration simulation (held-out, budget 3): no calibration MSE 13.294 (0 reports); fixed schedule 10.905 (3 reports); active large-error rule 12.496 (mean 2.88 reports, max 3). In this fixture fixed-schedule calibration beats the threshold-triggered active rule. - Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
>
> Scope. Synthetic 60-trial rotation sequences, synthetic participant heterogeneity and synthetic aim reports; no human cursor, aim-report or aftereffect records were downloaded. The contextual model reproduces the synthetic generator and strongly outperforms the single-context two-rate baseline under this criterion, but empirical mechanism interpretation Remains out of scope outside this synthetic benchmark. See docs/review.md (docs/review.md).
>
> Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated gate and release boundary. See [@fig:design], [@fig:results], [@fig:sensitivity] and [@fig:checks].
>
> Keywords: embodiment; paired simulation; evidence registry; reproducibility
>
> This preprint reports controlled synthetic experiments. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source code and release: https://github.com/ActiveInferenceInstitute/gnn-domain-motor · Release v2026.12.23 (https://github.com/ActiveInferenceInstitute/gnn-domain-motor/releases/tag/v2026.12.23).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies` · `embodiment` · `paired simulation` · `evidence registry`

## Methods

_No paper-specific methods have been summarized yet; see the abstract and the full text._

## Key Findings

_No paper-specific findings have been summarized yet; see the abstract and the full text._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-motor](https://github.com/ActiveInferenceInstitute/gnn-domain-motor)
- GitHub release: [v2026.12.23](https://github.com/ActiveInferenceInstitute/gnn-domain-motor/releases/tag/v2026.12.23)
- DOI: [10.5281/zenodo.25580562](https://doi.org/10.5281/zenodo.25580562)
- Artifact DOI: [10.5281/zenodo.25580563](https://doi.org/10.5281/zenodo.25580563)
- Zenodo record: [https://zenodo.org/records/25580563](https://zenodo.org/records/25580563)
- Verified local copy of the current edition: [gnn-domain-motor.pdf](gnn-domain-motor.pdf)
- Current PDF (Zenodo, version 2026.12.23): [gnn-domain-motor.pdf](https://zenodo.org/api/records/25580563/files/gnn-domain-motor.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: fd179daa440cba2d5dad5db6c4c5a87810727ac75fd2bdd73922adc8a650c7f4

## Citation

> Daniel Ari Friedman (2026). *Motor learning and tool use: did the tool change, or did the movement drift?*. Zenodo. DOI: 10.5281/zenodo.25580562. URL: https://doi.org/10.5281/zenodo.25580562.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
