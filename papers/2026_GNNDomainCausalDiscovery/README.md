<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Experimental identification under incomplete compliance and confounding

**Daniel Ari Friedman** (2026) · *Zenodo (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25247922-blue)](https://doi.org/10.5281/zenodo.25247922)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026GNNDomainCausalDiscovery272.html) · [2026 Review · 04:34:24](https://www.youtube.com/watch?v=az3BW3_ymPo&t=16464s)

## Abstract

> Context. Experiments and causal-discovery campaigns often observe only a partial or noisy record of whether an intervention was delivered, while an observational contrast can be distorted by an unmeasured common cause. Two linked synthetic studies ask when conditioning on an imperfect compliance audit improves graph recovery, and when randomized encouragement estimates a homogeneous effect more accurately than treatment association.
>
> Approach. Each study compares a proposed policy with a comparator on matched worlds, with unit, direction of improvement and uncertainty fixed before sampling. The design combines 64 development worlds, two 128-world evaluation settings, 512 fresh independent-validation worlds and 512 fresh prospective-replication worlds per study. A separate adaptive-campaign experiment compares random, greedy, audit-masked adaptive and exact adaptive rules under a five-credit budget. Exploratory grids cross audit accuracy with assumed compliance and outcome confounding with first-stage strength; earlier fixture controls examine conditioning, prior sensitivity and fixed schedules.
>
> Findings. In the prospective replication, audit-conditioned graph discovery changed graph misclassification loss per campaign by 0.0762 (paired SE 0.01727) in the mechanism setting and by -0.01758 (0.01691) under stress, where positive values favor conditioning; independent validation gave 0.08789 (0.01671) and -0.04102 (0.01706). Randomized encouragement reduced squared effect error per sample by 0.2514 (0.00306) under stress but not in the mechanism setting (-0.007354, SE 0.0004825); removing outcome confounding at a weak first stage reversed the ranking to -0.05004 (0.003389). Restoring audit accuracy moved the graph gain from -0.01758 to 0.08984 (change 0.1074, SE 0.02557). Under the fitted adaptive-campaign law, exact adaptive design attained lower risk (0.55092) than greedy replanning (0.55176) and audit-masked adaptive design (0.55183), but the held-out paired adaptive-minus-greedy difference was 0.04542 (SE 0.05959).
>
> Scope and outlook. All estimates are paired Monte Carlo contrasts in finite binary simulators; formal statements are conditional on stated channel, exclusion and homogeneity assumptions, and no field validation is claimed. Adjudicated compliance audits, independent manipulation of encouragement strength and confounding, and negative-control outcomes are the next tests.
>
> This preprint reports controlled synthetic experiments. The supplementary sensitivity analyses reuse existing labels and are exploratory. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source repository: https://github.com/ActiveInferenceInstitute/gnn-domain-causal-discovery · Release v2026.12.23 (https://github.com/ActiveInferenceInstitute/gnn-domain-causal-discovery/releases/tag/v2026.12.23) · Zenodo record 25581505 (https://zenodo.org/records/25581505).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies`

## Methods

- **Compliance audit** — The model compares graph selection from intervention responses alone with selection that uses audit information to estimate whether each intervention was completed.
- **Randomized encouragement** — The author compares outcomes by treatment receipt with a ratio of assignment effects on outcomes and receipt. A cutoff governs how the ratio is handled when assignment barely changes receipt.
- **Paired replication** — The preregistered replication tested each comparison on 512 new pairs of simulated worlds. A follow-up comparison restored one factor to its original value on those same pairs.

## Key Findings

- Under stress the audit increased estimated graph classification loss by 0.01758 (paired standard error 0.01691). A more accurate audit reversed the estimated direction.
- With weak encouragement and confounding, using assignment reduced squared effect error by 0.2514 (paired standard error 0.00306).
- The direct comparison by receipt performed better after outcome confounding was removed while encouragement stayed weak.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-causal-discovery](https://github.com/ActiveInferenceInstitute/gnn-domain-causal-discovery)
- GitHub release: [v2026.12.23](https://github.com/ActiveInferenceInstitute/gnn-domain-causal-discovery/releases/tag/v2026.12.23)
- DOI: [10.5281/zenodo.25247922](https://doi.org/10.5281/zenodo.25247922)
- Artifact DOI: [10.5281/zenodo.25581505](https://doi.org/10.5281/zenodo.25581505)
- Zenodo record: [https://zenodo.org/records/25581505](https://zenodo.org/records/25581505)
- Verified local copy of the current edition: [gnn-domain-causal-discovery-2026.12.23.pdf](gnn-domain-causal-discovery-2026.12.23.pdf)
- Historical local PDF: [gnn-domain-causal-discovery.pdf](https://raw.githubusercontent.com/docxology/docxology/main/papers/2026_GNNDomainCausalDiscovery/gnn-domain-causal-discovery.pdf)
- Current PDF (Zenodo, version 2026.12.23): [gnn-domain-causal-discovery.pdf](https://zenodo.org/api/records/25581505/files/gnn-domain-causal-discovery.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 4055949b9b1dd025e3632420f163e0f08dc5f6c28082e0ebe13126dc2fa3087a

## Citation

> Daniel Ari Friedman (2026). *Experimental identification under incomplete compliance and confounding*. Zenodo (preprint). DOI: 10.5281/zenodo.25247922. URL: https://doi.org/10.5281/zenodo.25247922.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
