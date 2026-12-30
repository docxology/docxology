<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Open-source maintenance networks: which review prevents a queue from stalling?

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25580016-blue)](https://doi.org/10.5281/zenodo.25580016)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026OpenSourceMaintenanceNetworks289.html) · [2026 Review · 04:52:58](https://www.youtube.com/watch?v=az3BW3_ymPo&t=17578s)

## Abstract

> Context. Open-source maintenance networks: which review prevents a queue from stalling? This study addresses Which review prevents a queue from stalling? within the Active Inference Institute GNN program, field: Software ecosystems.
>
> Approach. - 10 synthetic repositories (6 train / 4 held out), 48 pull requests each over a 30-day arrival window with a 45-day observation horizon. Four anonymized reviewers cover four required skills; service time is task size for a matching reviewer and task size + 2 for a mismatch. - Right-censored historical FIFO logs fit a Kaplan-Meier survival baseline on training repositories and replay/evaluate it on held-out repositories. - Routing policy replay on matched held-out PR streams: fifo, spt (shortest task first), expertise (matching-skill first).
>
> Findings. - Repository-held-out split disjoint: 6 train / 4 held out; 480 historical observations, with 39/249 train censored and 24/168 held-out censored; all PRs accounted per policy/repo; KM replay deterministic. - KM mean absolute survival gap at days 1/3/7/14/30 between train and held-out logs: 0.0397 (largest gap 0.0868 at day 7). - Held-out mean policy results: FIFO 42 responded, 6 censored, 10.23 d response, 28.75 long waits, 0.746 mismatch; SPT 44, 4, 7.01 d, 14.00, 0.708; expertise 48, 0, 4.95 d, 11.25, 0.167. Load HHI is ~0.252–0.254 for all policies, so no large concentration difference appears. - Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
>
> Scope. Synthetic PR streams and anonymized modeled reviewer availability; GH Archive was not ingested. Routing comparisons are hypothetical replays, not causal effects observed in real logs, and no individual reviewer ranking is produced. See docs/review.md (docs/review.md).
>
> Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated gate and release boundary. See [@fig:design], [@fig:results], [@fig:sensitivity] and [@fig:checks].
>
> Keywords: software ecosystems; paired simulation; evidence registry; reproducibility
>
> This preprint reports controlled synthetic experiments. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source code and release: https://github.com/ActiveInferenceInstitute/gnn-domain-maintenance · Release v2026.12.23 (https://github.com/ActiveInferenceInstitute/gnn-domain-maintenance/releases/tag/v2026.12.23).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies` · `software ecosystems` · `paired simulation` · `evidence registry`

## Methods

_No paper-specific methods have been summarized yet; see the abstract and the full text._

## Key Findings

_No paper-specific findings have been summarized yet; see the abstract and the full text._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-maintenance](https://github.com/ActiveInferenceInstitute/gnn-domain-maintenance)
- GitHub release: [v2026.12.23](https://github.com/ActiveInferenceInstitute/gnn-domain-maintenance/releases/tag/v2026.12.23)
- DOI: [10.5281/zenodo.25580016](https://doi.org/10.5281/zenodo.25580016)
- Artifact DOI: [10.5281/zenodo.25580017](https://doi.org/10.5281/zenodo.25580017)
- Zenodo record: [https://zenodo.org/records/25580017](https://zenodo.org/records/25580017)
- Verified local copy of the current edition: [gnn-domain-maintenance.pdf](gnn-domain-maintenance.pdf)
- Current PDF (Zenodo, version 2026.12.23): [gnn-domain-maintenance.pdf](https://zenodo.org/api/records/25580017/files/gnn-domain-maintenance.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: d74debec0cf712eb15a210dc989d5af2d360a8dee2bdcd4a1ae2b2d5495d914a

## Citation

> Daniel Ari Friedman (2026). *Open-source maintenance networks: which review prevents a queue from stalling?*. Zenodo. DOI: 10.5281/zenodo.25580016. URL: https://doi.org/10.5281/zenodo.25580016.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
