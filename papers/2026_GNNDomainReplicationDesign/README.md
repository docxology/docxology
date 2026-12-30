<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Replication design under cohort overlap and selective disclosure

**Daniel Ari Friedman** (2026) · *Zenodo (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25247846-blue)](https://doi.org/10.5281/zenodo.25247846)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026GNNDomainReplicationDesign275.html) · [2026 Review · 04:37:59](https://www.youtube.com/watch?v=az3BW3_ymPo&t=16679s)

## Abstract

> A registry can expose overlap between samples and show which sites have yet to report. We tested whether paying for an overlap audit before selecting a replication source, or treating an absent report as evidence, changes funding and deployment decisions in two paired synthetic studies. Each primary comparison used 512 fresh paired worlds under mechanism and stress settings, with an independent 512-label validation, a 512-label prospective replication, exact finite-model checks and Lean proofs; the original Gaussian controls supplied matched covariance, budget-frontier and variance-floor comparisons.
>
> In Study I, subject to a deadline, the paid overlap audit improved net deployment utility in the mechanism setting during independent validation by 0.01664 per funding decision (paired SE 0.01063; 74 wins, 420 ties, 18 losses), but under stress the audit delay consumed the deadline and all 512 validation pairs tied (0, SE 0; 512 ties; prospective replication 512/512 ties). In Study II, the registry likelihood improved net deployment utility by 0.349 per multisite replication under stress in validation (paired SE 0.02795; 182 wins, 294 ties, 36 losses), and by 0.4504 (paired SE 0.02791; 219 wins, 268 ties, 25 losses) in the prospective replication when negative reports were scarce; restoring negative-report disclosure to 0.90 under the retained policy assumption reversed the mean to −0.0213 (paired SE 0.01066). In the original Gaussian controls, covariance-aware fixed pooling reduced log loss by 0.086 nats per claim relative to independent pooling (world SE 0.060), and reusing one cohort for 16 reports left a posterior variance floor of 1/2 (17/33 versus 1/9 for distinct cohorts).
>
> All results come from finite simulators with stipulated prices, thresholds and disclosure rates. They establish conditional mechanisms and exact numerical benchmarks, not field-calibrated audit prices or realised publication bias. Prospective tests should randomise audit timing and independently recover missing-site outcomes before earlier disclosure models are reused.
>
> This preprint reports controlled synthetic experiments. The supplementary sensitivity analyses reuse existing labels and are exploratory. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source repository: https://github.com/ActiveInferenceInstitute/gnn-domain-replication-design · Release v2026.12.23 (https://github.com/ActiveInferenceInstitute/gnn-domain-replication-design/releases/tag/v2026.12.23) · Zenodo record 25581625 (https://zenodo.org/records/25581625).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies`

## Methods

- **Overlap audit** — The model weighs the cost and delay of a perfect overlap audit against the expected value of funding a report or stopping.
- **Selective disclosure** — Both policies receive the same registry and reported outcomes. One also uses site disclosure rates to interpret missing results.
- **Paired replication** — The preregistered replication tested each comparison on 512 new pairs of simulated worlds. A follow-up comparison restored one factor to its original value on those same pairs.

## Key Findings

- All 512 funding comparisons tied under stress, including when the audit arrived sooner.
- When sites rarely disclosed negative results, modeling selective disclosure gained 0.4504 utility units per multisite replication (paired standard error 0.02791).
- When sites disclosed more negative results, retaining the old reporting assumptions reversed the estimated advantage.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-replication-design](https://github.com/ActiveInferenceInstitute/gnn-domain-replication-design)
- GitHub release: [v2026.12.23](https://github.com/ActiveInferenceInstitute/gnn-domain-replication-design/releases/tag/v2026.12.23)
- DOI: [10.5281/zenodo.25247846](https://doi.org/10.5281/zenodo.25247846)
- Artifact DOI: [10.5281/zenodo.25581625](https://doi.org/10.5281/zenodo.25581625)
- Zenodo record: [https://zenodo.org/records/25581625](https://zenodo.org/records/25581625)
- Verified local copy of the current edition: [gnn-domain-replication-design-2026.12.23.pdf](gnn-domain-replication-design-2026.12.23.pdf)
- Historical local PDF: [gnn-domain-replication-design.pdf](https://raw.githubusercontent.com/docxology/docxology/main/papers/2026_GNNDomainReplicationDesign/gnn-domain-replication-design.pdf)
- Current PDF (Zenodo, version 2026.12.23): [gnn-domain-replication-design.pdf](https://zenodo.org/api/records/25581625/files/gnn-domain-replication-design.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 8c020b1616b00c7fed1259259eb08d60002ae961a33a2cb8b6f4f8a027964442

## Citation

> Daniel Ari Friedman (2026). *Replication design under cohort overlap and selective disclosure*. Zenodo (preprint). DOI: 10.5281/zenodo.25247846. URL: https://doi.org/10.5281/zenodo.25247846.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
