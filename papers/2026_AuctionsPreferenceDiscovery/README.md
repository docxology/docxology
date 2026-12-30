<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Auctions and preference discovery: how many bundle valuations must a market ask for?

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25579822-blue)](https://doi.org/10.5281/zenodo.25579822)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026AuctionsPreferenceDiscoveryHow281.html) · [2026 Review · 04:47:42](https://www.youtube.com/watch?v=az3BW3_ymPo&t=17262s)

## Abstract

> Context. Combinatorial auctions allocate indivisible goods when bidders value bundles non-additively. Eliciting every bundle valuation is costly, so a market needs to choose which bundle valuations to ask for and how many queries are enough. Small instances with an exact oracle make it possible to measure the welfare cost of partial information without confusing optimizer error with ill-posed scoring.
>
> Approach. We construct 192 synthetic instances with three indivisible goods, two bidders and seven nonempty bundles per bidder, 64 seeded instances in each of three valuation families: additive, complements and substitutes. An exact oracle enumerates all eight splits of the goods and is independently cross-checked against all 27 assignments of each good to bidder 1, bidder 2 or unallocated. Three truthful-query policies — random, uncertainty-directed under an additive Bayesian surrogate and one-step worst-case regret — reveal one sealed valuation per query across fixed budgets up to full revelation. The primary outcome is welfare gap: oracle welfare minus the true welfare of the allocation chosen from posterior means.
>
> Findings. The independent oracle check agrees on all 192 instances, full revelation recovers the exact split for every policy and instance, and query paths contain no duplicate cells. At four truthful bundle queries, uncertainty-directed elicitation lowers mean welfare gap relative to random in every family: additive 2.016 versus 7.781, complements 7.266 versus 21.750 and substitutes 4.578 versus 8.328. Under complements, however, one-step regret is worse than uncertainty at four queries (14.312 versus 7.266; paired difference +7.047, 95% interval [+2.167, +11.927]), exposing a misspecified-surrogate trade-off even though both value-directed policies reach tolerance and exact splits with fewer queries than random.
>
> Scope. Three goods, two bidders, synthetic seeded valuation generators and truthful queries only. No strategic bidding, incentive compatibility, equilibrium or empirical auction claim is made. Full valuation tables are locally regenerable from published seeds; the sealed interface is an interface control, not a blind custodian. The additive Bayesian surrogate is deliberately misspecified for complements and substitutes.
>
> Outlook. Exact-oracle small instances provide a testing ground for elicitation policies before strategic-response models or larger exchange networks are introduced.
>
> Keywords: combinatorial auctions; preference elicitation; value of information; exact oracle; paired simulation; reproducibility
>
> This preprint reports controlled synthetic experiments. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source code and release: https://github.com/ActiveInferenceInstitute/gnn-domain-auctions · Release v2026.12.23.1 (https://github.com/ActiveInferenceInstitute/gnn-domain-auctions/releases/tag/v2026.12.23.1).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies` · `combinatorial auctions` · `preference elicitation` · `value of information` · `exact oracle` · `paired simulation`

## Methods

_No paper-specific methods have been summarized yet; see the abstract and the full text._

## Key Findings

_No paper-specific findings have been summarized yet; see the abstract and the full text._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-auctions](https://github.com/ActiveInferenceInstitute/gnn-domain-auctions)
- GitHub release: [v2026.12.23.1](https://github.com/ActiveInferenceInstitute/gnn-domain-auctions/releases/tag/v2026.12.23.1)
- DOI: [10.5281/zenodo.25579822](https://doi.org/10.5281/zenodo.25579822)
- Artifact DOI: [10.5281/zenodo.25581516](https://doi.org/10.5281/zenodo.25581516)
- Zenodo record: [https://zenodo.org/records/25581516](https://zenodo.org/records/25581516)
- Verified local copy of the current edition: [gnn-domain-auctions.pdf](gnn-domain-auctions.pdf)
- Current PDF (Zenodo, version 2026.12.23): [gnn-domain-auctions.pdf](https://zenodo.org/api/records/25581516/files/gnn-domain-auctions.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: cb80b337d713d90571077a402f6c0748a08fcb2a6b9c501d6bbe6f8d9febeffd

## Citation

> Daniel Ari Friedman (2026). *Auctions and preference discovery: how many bundle valuations must a market ask for?*. Zenodo. DOI: 10.5281/zenodo.25579822. URL: https://doi.org/10.5281/zenodo.25579822.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
