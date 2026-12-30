<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Tutoring and curriculum design: should a tutor teach, test or wait?

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25580568-blue)](https://doi.org/10.5281/zenodo.25580568)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026TutoringCurriculumDesignShould296.html) · [2026 Review · 05:16:57](https://www.youtube.com/watch?v=az3BW3_ymPo&t=19017s)

## Abstract

> Context. Tutoring and curriculum design: should a tutor teach, test or wait? This study addresses Should a tutor teach, test or wait? within the Active Inference Institute GNN program, field: Education.
>
> Approach. - Learner-disjoint response benchmark: 256 synthetic learners (128 train, 128 held-out), two prerequisite-ordered skills (12 trials each), latent mastery transitions, and a confusable misconception on skill 2. Both the fitted two-state BKT and a rolling mastery rule replay the identical observed response stream; only folds after 4 warm-up trials per skill are scored (16 predictions/learner). - BKT fit: deterministic grid search on the 128 training learners for each skill (p_init, p_transit, p_guess, p_slip); no held-out learner is used for fitting. - Tutoring simulation: 256 synthetic learners, fixed 12-session budget, equal teaching time of 8 sessions for teach_fixed and test_teach_adaptive; wait is a 0-teaching control. Adaptive policy uses four noisy tests (two per skill) and teaches the currently lower estimated mastery skill. Retention gap is 6 sessions with forgetting removed by design; retained mastery and expected assessment score are measured after the gap. - Sealed action boundary: BKT/mastery predictors see only observed response streams; the tutoring policies receive learner action effects/test outcomes through the simulator; generated response streams and full synthetic states are locally regenerable from pinned seeds.
>
> Findings. Learner-held-out response log loss (128 learners, 16 predictions each):
>
> Predictor Mean log loss per learner Per prediction
>
> BKT (fit on train learners) 7.8580 0.4911
>
> Rolling mastery rule 8.3608 0.5226
>
> Mastery minus BKT = +0.5028 per learner, 95% t CI [+0.3725, +0.6330]; mastery is worse for 96 learners, better for 32, tied 0. BKT wins here even though its two-state fit omits the generator's confusable-misconception state.
>
> Synthetic tutoring simulation (256 learners):
>
> Policy Teaching/test/wait Retained mastery Expected retention score
>
> wait 0 / 0 / 12 0.4323 0.4895
>
> teach_fixed 8 / 0 / 4 0.7305 0.7035
>
> test_teach_adaptive 8 / 4 / 0 0.7218 0.6977
>
> Adaptive testing did not beat fixed teaching under equal teaching time: retained mastery −0.0087 (95% CI [-0.0108, -0.0066]) and expected score −0.0058 ([-0.0073, -0.0044]). Both active policies greatly exceed wait (+0.2895/+0.2081 adaptive; +0.2982/+0.2140 fixed). In this fixture, noisy diagnostic tests plus a misspecified update model slightly misallocate teaching relative to even alternation; this is a negative result for the tested adaptive rule, not evidence against adaptive tutoring in general.
>
> Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
>
> Scope. All learners, test outcomes and action effects are synthetic; no ASSISTments or other empirical learner records were used. The response generator includes a confusable misconception that the two-state BKT omits. Tutoring action effects are modeled, not estimated from observational logs; no causal tutoring or empirical learner claim follows. Empirical validation requires a learner- disjoint time-ordered response dataset with recorded hints/latency and controlled action variation with delayed retention outcomes.
>
> Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated gate and release boundary. See [@fig:design], [@fig:results], [@fig:sensitivity] and [@fig:checks].
>
> Keywords: education; paired simulation; evidence registry; reproducibility
>
> This preprint reports controlled synthetic experiments. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source code and release: https://github.com/ActiveInferenceInstitute/gnn-domain-tutoring · Release v2026.12.23 (https://github.com/ActiveInferenceInstitute/gnn-domain-tutoring/releases/tag/v2026.12.23).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies` · `education` · `paired simulation` · `evidence registry`

## Methods

_No paper-specific methods have been summarized yet; see the abstract and the full text._

## Key Findings

_No paper-specific findings have been summarized yet; see the abstract and the full text._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-tutoring](https://github.com/ActiveInferenceInstitute/gnn-domain-tutoring)
- GitHub release: [v2026.12.23](https://github.com/ActiveInferenceInstitute/gnn-domain-tutoring/releases/tag/v2026.12.23)
- DOI: [10.5281/zenodo.25580568](https://doi.org/10.5281/zenodo.25580568)
- Artifact DOI: [10.5281/zenodo.25580569](https://doi.org/10.5281/zenodo.25580569)
- Zenodo record: [https://zenodo.org/records/25580569](https://zenodo.org/records/25580569)
- Verified local copy of the current edition: [gnn-domain-tutoring.pdf](gnn-domain-tutoring.pdf)
- Current PDF (Zenodo, version 2026.12.23): [gnn-domain-tutoring.pdf](https://zenodo.org/api/records/25580569/files/gnn-domain-tutoring.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: d0d602525892efbcc69a7487bd8168e7b82fc0dd3a27889dd5a0e98295c1929c

## Citation

> Daniel Ari Friedman (2026). *Tutoring and curriculum design: should a tutor teach, test or wait?*. Zenodo. DOI: 10.5281/zenodo.25580568. URL: https://doi.org/10.5281/zenodo.25580568.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
