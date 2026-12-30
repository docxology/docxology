<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Team sport and collective anticipation: can local views explain a team's next pass?

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25580184-blue)](https://doi.org/10.5281/zenodo.25580184)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026TeamSportCollectiveAnticipation290.html) · [2026 Review · 05:11:40](https://www.youtube.com/watch?v=az3BW3_ymPo&t=18700s)

## Abstract

> Context. Team sport and collective anticipation: can local views explain a team's next pass? This study addresses Can local views explain a team's next pass? within the Active Inference Institute GNN program, field: Joint action.
>
> Approach. - Pinned synthetic pass-event fixture: 6 matches (4 development, 2 held-out), 10 events per match (60 events), each with carrier, 4 visible teammates, visible opponents, match/possession IDs and monotonic clocks. Visibility mask radius 16: entities beyond the radius are stored only as hidden_entities and never read by predictors. - Ground-truth next receiver sampled from a softmax (temperature 0.55) over visible teammates with utility 0.45·openness/20 + 0.35·lane/20 + 0.5·trajectory_lead. - Three predictors sharing identical masked observations, temperature fit per predictor on development matches via deterministic grid: - nearest_player: score −distance/10. - geometry_only: 0.6·openness/20 + 0.4·lane/20. - trajectory_based: 0.35·openness/20 + 0.3·lane/20 + 0.55·trajectory_lead. - Held-out scoring: next-receiver log loss, top-1 accuracy, multiclass Brier, top-1 confidence and 5-bin ECE. - Deterministic action simulator on held-out events only: model_pass (trajectory top teammate), carry and delay scored by retention probability, progress and expected value retention·progress − (1−retention)·8. - 7 tests, 5 evidence files (protocol, match data, evaluation results, analysis, report), deterministic replay manifest.
>
> Findings. - Gate passes: 6 matches / 60 events; match split disjoint with alignment checked at pass events (monotonic clocks, tamper rejections); shared visibility masks and hidden-entity exclusion audited; held-out evaluations complete; trajectory predictor best log loss; action simulator evaluated. - Held-out next-receiver prediction (20 events): - nearest_player (T=12.0): log loss 1.3932, accuracy 0.050, Brier 0.7535, ECE 0.206. - geometry_only (T=0.5): log loss 1.4353, accuracy 0.250, Brier 0.7667, ECE 0.089. - trajectory_based (T=0.5): log loss 1.2150, accuracy 0.450, Brier 0.6756, ECE 0.028. - Action simulator (held-out events, simulator only): model_pass retention 0.814 / progress −1.80 / expected −3.030; carry 0.747 / 2.50 / −0.155; delay 0.858 / −1.00 / −1.994. The top-probability pass is not progress-aware in this fixture and carry has the best simulated expected value; this is a simulator trade-off only. - Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
>
> Scope. Synthetic 6-match, 60-event pass snapshot fixture with a separately stored visibility mask; no Metrica sample tracking/event files, real player trajectories, gaze or mental states were downloaded. Predictors share masked observations and trajectory features improve held-out log loss; alternative actions are evaluated only in a deterministic simulator. Real intent and action-effect claims remain out of scope. See docs/review.md (docs/review.md).
>
> Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated gate and release boundary. See [@fig:design], [@fig:results], [@fig:sensitivity] and [@fig:checks].
>
> Keywords: joint action; paired simulation; evidence registry; reproducibility
>
> This preprint reports controlled synthetic experiments. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source code and release: https://github.com/ActiveInferenceInstitute/gnn-domain-sport · Release v2026.12.23 (https://github.com/ActiveInferenceInstitute/gnn-domain-sport/releases/tag/v2026.12.23).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies` · `joint action` · `paired simulation` · `evidence registry`

## Methods

_No paper-specific methods have been summarized yet; see the abstract and the full text._

## Key Findings

_No paper-specific findings have been summarized yet; see the abstract and the full text._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-sport](https://github.com/ActiveInferenceInstitute/gnn-domain-sport)
- GitHub release: [v2026.12.23](https://github.com/ActiveInferenceInstitute/gnn-domain-sport/releases/tag/v2026.12.23)
- DOI: [10.5281/zenodo.25580184](https://doi.org/10.5281/zenodo.25580184)
- Artifact DOI: [10.5281/zenodo.25580185](https://doi.org/10.5281/zenodo.25580185)
- Zenodo record: [https://zenodo.org/records/25580185](https://zenodo.org/records/25580185)
- Verified local copy of the current edition: [gnn-domain-sport.pdf](gnn-domain-sport.pdf)
- Current PDF (Zenodo, version 2026.12.23): [gnn-domain-sport.pdf](https://zenodo.org/api/records/25580185/files/gnn-domain-sport.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 6d87c03cdbe1f608b11f769a2e26f44a824a343f4d6f098c2764ae39e667fbe4

## Citation

> Daniel Ari Friedman (2026). *Team sport and collective anticipation: can local views explain a team's next pass?*. Zenodo. DOI: 10.5281/zenodo.25580184. URL: https://doi.org/10.5281/zenodo.25580184.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
