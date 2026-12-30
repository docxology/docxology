<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 The value of demand reports and substitution in inventory control

**Daniel Ari Friedman** (2026) · *Zenodo (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25247895-blue)](https://doi.org/10.5281/zenodo.25247895)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026GNNDomainSupplyChains276.html) · [2026 Review · 04:42:21](https://www.youtube.com/watch?v=az3BW3_ymPo&t=16941s)

## Abstract

> Context. Demand reports and flexible substitutes are two levers for controlling inventory when supply is slow and stock is scarce, but a report can help only if it arrives before an order can act, and a substitute can help only if suitable stock remains. We ask whether buying a demand report at the latest actionable snapshot reduces replenishment cost, and whether substitution-aware stocking reduces lost sales without increasing expiry costs.
>
> Approach. We study two linked inventory models in paired synthetic simulations: a single replenishment decision timed against a physical clock, and a nine-day expiry-and-substitution shop episode with daily stocking. The design combines a development sample, original mechanism and stress settings, independent validation on 512 fresh worlds per study and setting, a preregistered replication on 512 shared labels per study, and post hoc exploratory sensitivity grids. Outcomes are measured in study-specific cost units per episode, with paired standard errors across worlds or labels.
>
> Findings. Under stress, both comparisons tied on all 512 validation worlds and all 512 replication labels (mean gain 0; 0 recorded-output differences). In the mechanism setting, independent validation estimated mean gains of 1.79 (SE 0.70) inventory and report cost units per replenishment episode for deadline reporting (175 wins, 337 losses; 512 pairs) and 11.26 (SE 0.88) lost-sales and waste cost units per shop episode for substitution stocking (370 wins, 142 losses; 512 pairs). Prospective mechanism estimates were 0.70 (SE 0.75) and 10.9 (SE 0.85), respectively. In validation, substitution lowered total cost but raised discarded units by 0.953 (SE 0.075) per shop, with terminal disposal up 1.475 and ordinary expiry down 0.521. Restoring lead time or substitution acceptance alone left the stress ties unchanged.
>
> Scope and outlook. The evidence comes from stylized simulators with illustrative cost weights; ties are conditional on the compared arms, sample and parameter settings and do not establish field validity. Tests that vary report age, release and supplier delay independently, track rolling-horizon disposal, and measure accepted and declined substitutions would discriminate the mechanisms.
>
> This preprint reports controlled synthetic experiments. The supplementary sensitivity analyses reuse existing labels and are exploratory. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source repository: https://github.com/ActiveInferenceInstitute/gnn-domain-supply-chains · Release v2026.12.23 (https://github.com/ActiveInferenceInstitute/gnn-domain-supply-chains/releases/tag/v2026.12.23) · Zenodo record 25581784 (https://zenodo.org/records/25581784).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies`

## Methods

- **Report timing** — The buyer can purchase a noisy demand report at opening or at the latest time it can still inform an order. Costs include holding, shortages and the report fee.
- **Perishable stock** — The shop can use leftover units of one product to fill requests for the other. The model compares ordering with and without anticipating this substitution.
- **Paired replication** — The preregistered replication tested each comparison on 512 new pairs of simulated worlds. A follow-up comparison restored one factor to its original value on those same pairs.

## Key Findings

- Both policy comparisons tied in all 512 stressed worlds per study, with identical recorded outputs.
- Shortening delivery time in one study and increasing acceptance of substitutes in the other left the ties intact.
- In the original mechanism setting, waiting for information lost more often than it won despite a small positive estimate of mean savings.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-supply-chains](https://github.com/ActiveInferenceInstitute/gnn-domain-supply-chains)
- GitHub release: [v2026.12.23](https://github.com/ActiveInferenceInstitute/gnn-domain-supply-chains/releases/tag/v2026.12.23)
- DOI: [10.5281/zenodo.25247895](https://doi.org/10.5281/zenodo.25247895)
- Artifact DOI: [10.5281/zenodo.25581784](https://doi.org/10.5281/zenodo.25581784)
- Zenodo record: [https://zenodo.org/records/25581784](https://zenodo.org/records/25581784)
- Verified local copy of the current edition: [gnn-domain-supply-chains-2026.12.23.pdf](gnn-domain-supply-chains-2026.12.23.pdf)
- Historical local PDF: [gnn-domain-supply-chains.pdf](https://raw.githubusercontent.com/docxology/docxology/main/papers/2026_GNNDomainSupplyChains/gnn-domain-supply-chains.pdf)
- Current PDF (Zenodo, version 2026.12.23): [gnn-domain-supply-chains.pdf](https://zenodo.org/api/records/25581784/files/gnn-domain-supply-chains.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 8a8a94b8ef47629e8232cf1bb0832d78088cafc951c4f59afac0826709898ca6

## Citation

> Daniel Ari Friedman (2026). *The value of demand reports and substitution in inventory control*. Zenodo (preprint). DOI: 10.5281/zenodo.25247895. URL: https://doi.org/10.5281/zenodo.25247895.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
