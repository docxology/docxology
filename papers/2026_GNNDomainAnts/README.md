<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🐜 Contact reliability and adaptive allocation in simulated ant colonies

**Daniel Ari Friedman** (2026) · *Zenodo (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25247914-blue)](https://doi.org/10.5281/zenodo.25247914)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026GNNDomainAnts268.html) · [2026 Review · 04:29:09](https://www.youtube.com/watch?v=az3BW3_ymPo&t=16149s)

## Abstract

> Context. In ant colonies, work is directed by local signals that are noisy, partial and sometimes stale. Two linked problems frame the question: how should a colony allocate reserve workers when encounter marks differ in reliability, and how should foragers allocate between routes when a persistent trail outlasts the yield it once described?
>
> Approach. We study both problems in paired-world synthetic simulations. Within each paired world, proposed and baseline policies receive identical exogenous draws, observation opportunities and pre-removal or obstruction checkpoint. For reserve activation, calibrated_marks weights each contact mark by its channel reliability and is paired against equal_marks, which gives every mark one vote. For trail allocation, inspection_blend combines a persistent trail with fresh private inspections and is paired against trail_following. Protocols and labels were preregistered; a second implementation and evaluator check the computation. The prospective replication contributes 512 fresh paired worlds per study, reusing labels across mechanism, stress and restoration settings.
>
> Findings. In the prospective replication, weighting contact marks by channel reliability reduced task and deployment cost under stress by 0.06072 units per tick (paired standard error 0.00752; 381 wins, 5 ties and 126 losses across 512 paired worlds), compared with a gain of 0.2302 (SE 0.01144) under the mechanism setting and 0.07028 (SE 0.006174) when the sparse encounter rate was restored. Blending fresh inspections into trail following reduced resource loss under stress by 0.5837 units per tick (SE 0.00095; 512 wins), with gains of 0.1922 (SE 0.001229) under mechanism and 0.3722 (SE 0.0007154) when retention was restored; restoration minus stress was −0.2116 (SE 0.0006262). Historical 128-world studies and an independent 512-label validation sample showed gains in the same direction and similar magnitude.
>
> Scope. All estimates are conditional on the specified synthetic generators. No empirical colony observations were fitted, and the simulations do not identify individual learning, communication or field behavior.
>
> Outlook. Separating contact frequency from mark content, and trail persistence from fresh inspection, motivates matched field manipulations that record contact identity, route yield and colony-level allocation together.
>
> This preprint reports controlled synthetic experiments. The supplementary sensitivity analyses reuse existing labels and are exploratory. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source repository: https://github.com/ActiveInferenceInstitute/gnn-domain-ants · Release v2026.12.23 (https://github.com/ActiveInferenceInstitute/gnn-domain-ants/releases/tag/v2026.12.23) · Zenodo record 25580919 (https://zenodo.org/records/25580919).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies`

## Methods

- **Worker allocation** — The model assigns contact marks to strong and weak channels. Workers can weight those marks equally or use the reliability of each channel.
- **Route inspection** — One policy follows the strongest trail. The other also uses noisy observations of current route conditions.
- **Paired replication** — The preregistered replication tested each comparison on 512 new pairs of simulated worlds. A follow-up comparison restored one factor to its original value on those same pairs.

## Key Findings

- Under stress, weighting contact marks by reliability saved 0.06072 task and movement cost units on average (paired standard error 0.00752).
- Inspection saved 0.5837 resource units per tick under stress (paired standard error 0.00095).
- Faster trail decay narrowed the advantage of inspection because obsolete information disappeared sooner.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-ants](https://github.com/ActiveInferenceInstitute/gnn-domain-ants)
- GitHub release: [v2026.12.23](https://github.com/ActiveInferenceInstitute/gnn-domain-ants/releases/tag/v2026.12.23)
- DOI: [10.5281/zenodo.25247914](https://doi.org/10.5281/zenodo.25247914)
- Artifact DOI: [10.5281/zenodo.25580919](https://doi.org/10.5281/zenodo.25580919)
- Zenodo record: [https://zenodo.org/records/25580919](https://zenodo.org/records/25580919)
- Verified local copy of the current edition: [gnn-domain-ants-2026.12.23.pdf](gnn-domain-ants-2026.12.23.pdf)
- Historical local PDF: [gnn-domain-ants.pdf](https://raw.githubusercontent.com/docxology/docxology/main/papers/2026_GNNDomainAnts/gnn-domain-ants.pdf)
- Current PDF (Zenodo, version 2026.12.23): [gnn-domain-ants.pdf](https://zenodo.org/api/records/25580919/files/gnn-domain-ants.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: e03a4d98782efdb00f2b1ce16b3f0c690492ca2c3656d228a6eacc886565d0de

## Citation

> Daniel Ari Friedman (2026). *Contact reliability and adaptive allocation in simulated ant colonies*. Zenodo (preprint). DOI: 10.5281/zenodo.25247914. URL: https://doi.org/10.5281/zenodo.25247914.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
