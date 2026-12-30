<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Distributed consensus under delay: what can a local observer know about agreement?

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25579914-blue)](https://doi.org/10.5281/zenodo.25579914)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026DistributedConsensusUnderDelay283.html) · [2026 Review · 04:51:15](https://www.youtube.com/watch?v=az3BW3_ymPo&t=17475s)

## Abstract

> Context. Distributed consensus under delay: what can a local observer know about agreement? This study addresses What can a local observer know about agreement? within the Active Inference Institute GNN program, field: Distributed systems.
>
> Approach. - Three-replica leader/follower timing abstraction (quorum 2/3, horizon 12 ticks, no-commit bin 13). Leader appends at tick 0 and commits at the earliest follower ack time; no follower ack within horizon is no-commit. - Reference replay uses leader-local observations only (own log + received acks) and is checked against known commit ((2,5)→2, (None,3)→3) and known no-commit ((None,None)). - Four delay patterns: fast development (uniform 1–3), held-out slow (uniform 4–7), burst_tail (80% 1–3, 20% 8–10), partition (both followers unavailable). 128 worlds per pattern × 4 patterns × 3 predictors = 1,536 rows. - Predictors: fixed_time (frozen development-fast distribution, 0 messages), empirical_poll2 (2 latency probes, smoothed empirical distribution, 2 messages), empirical_poll4 (4 probes, 4 messages). Score is negative log probability of the actual commit-time bin. - 7 tests, 5 evidence files, deterministic replay manifest.
>
> Findings. - Gate passes: reference local check passes; all predictor distributions sum to 1 (max error 0.0); all log scores finite; development fast, held-out patterns slow, burst_tail, partition. - Held-out combined mean log score (lower is better): fixed_time 14.155 (0 msgs), empirical_poll2 2.069 (2 msgs), empirical_poll4 1.713 (4 msgs). - Per-pattern nuance: fixed-time is adequate on fast development (.900) and burst_tail (1.018, slightly better than poll4 1.686), but fails on slow (20.723) and partition (20.723). Empirical polling adapts: poll4 reaches 1.759 slow / 1.695 partition; poll2 1.956 / 2.448. Extra probes help most when outcomes are rare or out-of-development (partition), less when the frozen prior already matches. - Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
>
> Scope. Synthetic three-replica leader timing abstraction, not a full Raft/network protocol simulation; probes sample independent latency from the same pattern and do not inspect follower state. No safety or production consensus claim follows; protocol safety and truth-oracle consistency are checked only for the frozen replay cases. No real cluster trace was used. See docs/review.md (docs/review.md).
>
> Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated gate and release boundary. See [@fig:design], [@fig:results], [@fig:sensitivity] and [@fig:checks].
>
> Keywords: distributed systems; paired simulation; evidence registry; reproducibility
>
> This preprint reports controlled synthetic experiments. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source code and release: https://github.com/ActiveInferenceInstitute/gnn-domain-consensus · Release v2026.12.23.1 (https://github.com/ActiveInferenceInstitute/gnn-domain-consensus/releases/tag/v2026.12.23.1).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies` · `distributed systems` · `paired simulation` · `evidence registry`

## Methods

_No paper-specific methods have been summarized yet; see the abstract and the full text._

## Key Findings

_No paper-specific findings have been summarized yet; see the abstract and the full text._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-consensus](https://github.com/ActiveInferenceInstitute/gnn-domain-consensus)
- GitHub release: [v2026.12.23.1](https://github.com/ActiveInferenceInstitute/gnn-domain-consensus/releases/tag/v2026.12.23.1)
- DOI: [10.5281/zenodo.25579914](https://doi.org/10.5281/zenodo.25579914)
- Artifact DOI: [10.5281/zenodo.25581604](https://doi.org/10.5281/zenodo.25581604)
- Zenodo record: [https://zenodo.org/records/25581604](https://zenodo.org/records/25581604)
- Verified local copy of the current edition: [gnn-domain-consensus.pdf](gnn-domain-consensus.pdf)
- Current PDF (Zenodo, version 2026.12.23): [gnn-domain-consensus.pdf](https://zenodo.org/api/records/25581604/files/gnn-domain-consensus.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 9c67739e39cd1a9d1efc7c354770efbf6fc568ed3b601ec17dc995d57d1b7130

## Citation

> Daniel Ari Friedman (2026). *Distributed consensus under delay: what can a local observer know about agreement?*. Zenodo. DOI: 10.5281/zenodo.25579914. URL: https://doi.org/10.5281/zenodo.25579914.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
