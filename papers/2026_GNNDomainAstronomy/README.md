<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Transient follow-up and population inference under selective observation

**Daniel Ari Friedman** (2026) · *Zenodo (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25247907-blue)](https://doi.org/10.5281/zenodo.25247907)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026GNNDomainAstronomy269.html) · [2026 Review · 04:31:01](https://www.youtube.com/watch?v=az3BW3_ymPo&t=16261s)

## Abstract

> Selective observation couples what a transient survey chooses to follow with what it can infer afterwards. We ask two paired-simulation questions under a shared evidence discipline: when contingent telescope schedules diverge from rolling schedules under exposure caps and release deadlines, and whether calibrated spectroscopic follow-up propensities recover the rapid-transient population fraction. The preregistered replication uses 512 fresh synthetic labels per study across mechanism, stress and single-factor restored settings, with one paired difference per world and an independent generator, evaluator and exact finite enumeration providing separate checks. In the scheduling study, contingent and rolling policies tie on every prospective stress queue (paired gain 0, SE 0; 512/512 ties) and on the earlier 128 held-out worlds (0, SE 0; 128/128 ties); the prospective mechanism contrast is −0.0117 (SE 0.0123; 76 wins, 335 ties, 101 losses), while the independent validation gives +0.0259 (SE 0.0137) under its mechanism law. In the survey study, inverse-inclusion weighting lowers squared prevalence error under stress by 0.00641 (SE 0.00092; 433 wins, 4 ties, 75 losses; n=512) and under mechanism by 0.00638 (SE 0.00032; 431 wins, 0 ties, 81 losses), rising to 0.01227 (SE 0.00040) when faint-source coverage is restored; independent validation reproduces the direction. Formal results establish the shared-weather retry law, eligibility monotonicity, cell-mass recovery under positive inclusion and squared-error ranking boundaries. Both studies remain simulations: the scheduling tie is structural only within the tested action trees and weather laws, and the weighting gain depends on calibrated selection propensities. A prospective empirical replay with frozen catalog versions and randomized faint-source audit spectroscopy would test both mechanisms.
>
> This preprint reports controlled synthetic experiments. The supplementary sensitivity analyses reuse existing labels and are exploratory. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source repository: https://github.com/ActiveInferenceInstitute/gnn-domain-astronomy · Release v2026.12.23 (https://github.com/ActiveInferenceInstitute/gnn-domain-astronomy/releases/tag/v2026.12.23) · Zenodo record 25581070 (https://zenodo.org/records/25581070).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies`

## Methods

- **Telescope scheduling** — A single telescope has four observing slots and two classification deadlines. The study compares contingent and rolling schedules on the same queues.
- **Selection correction** — The analysis compares the fraction of rapid events among spectra with an estimate that divides each cell count by its inclusion probability.
- **Paired replication** — The preregistered replication tested each comparison on 512 new pairs of simulated worlds. A follow-up comparison restored one factor to its original value on those same pairs.

## Key Findings

- Under tight deadlines the two schedules tied in every simulated queue, including when observations became available earlier.
- Correcting for selective follow-up reduced squared prevalence error by 0.006412 under stress (paired standard error 0.0009172).
- The correction helped more when follow-up covered a larger share of faint events.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-astronomy](https://github.com/ActiveInferenceInstitute/gnn-domain-astronomy)
- GitHub release: [v2026.12.23](https://github.com/ActiveInferenceInstitute/gnn-domain-astronomy/releases/tag/v2026.12.23)
- DOI: [10.5281/zenodo.25247907](https://doi.org/10.5281/zenodo.25247907)
- Artifact DOI: [10.5281/zenodo.25581070](https://doi.org/10.5281/zenodo.25581070)
- Zenodo record: [https://zenodo.org/records/25581070](https://zenodo.org/records/25581070)
- Verified local copy of the current edition: [gnn-domain-astronomy-2026.12.23.pdf](gnn-domain-astronomy-2026.12.23.pdf)
- Historical local PDF: [gnn-domain-astronomy.pdf](https://raw.githubusercontent.com/docxology/docxology/main/papers/2026_GNNDomainAstronomy/gnn-domain-astronomy.pdf)
- Current PDF (Zenodo, version 2026.12.23): [gnn-domain-astronomy.pdf](https://zenodo.org/api/records/25581070/files/gnn-domain-astronomy.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: a32ee923b4b6190e9522e989dd23ca270c1ab51e47ff5977aa1dab9c948234ef

## Citation

> Daniel Ari Friedman (2026). *Transient follow-up and population inference under selective observation*. Zenodo (preprint). DOI: 10.5281/zenodo.25247907. URL: https://doi.org/10.5281/zenodo.25247907.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
