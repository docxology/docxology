<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Inference Cooperative and OpenRouter: Price and Performance Analysis of the Same Open-Weight Models on Green, Enclave, and Marketplace Routes

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25219739-blue)](https://doi.org/10.5281/zenodo.25219739)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026InferenceCooperativeOpenRouterPrice264.html) · [2026 Review · 04:23:44](https://www.youtube.com/watch?v=az3BW3_ymPo&t=15824s)

## Abstract

> The author ran 2,002 calls across 22 routes on December 14, 2026. Of those calls, 1,999 succeeded. OpenRouter had a lower overall cost per call in all 11 direct comparisons with cooperative routes. It kept that advantage in every round in ten comparisons. In ten comparisons, neither route consistently led on mean task score. The study measured the prices users paid. It did not measure power use, emissions, or the security guarantees of hardware enclaves.

## Keywords

`LLM inference` · `inference pricing` · `open-weight models` · `trusted execution environments` · `renewable-powered hosting` · `cooperatives` · `OpenRouter` · `benchmarking`

## Methods

- **Seven graded tasks** — Each of the 7 tasks stands for a kind of everyday agent work (tbl. 3).
- **Matched route comparisons** — A comparison sets route B against route A for the same model and divides B by A.
- **Endpoint price attribution** — For non-cached turns, the median call paid 1.00× of the route headline and the billed cost matched a serving endpoint list price on 98.9% of turns.
- **Round bootstrap uncertainty** — Uncertainty over rounds was estimated by a nonparametric bootstrap of the 13 rounds.

## Key Findings

- On 2026-12-22, 1,931 calls ran one at a time through one agent harness, across 22 routes for 8 models and 7 kinds of ordinary agent work; 1,907 succeeded.
- Against OpenRouter’s ordinary route for the same weights, the co-op’s green routes cost 1.12× to 3.09× as much per call across 4 models, with model time from 0.88× to 2.40× and a mean score difference of -0.02.
- Its enclave routes cost 1.63× to 3.40× as much across 4 models.
- Recording each OpenRouter call’s serving provider showed 46 providers across 998 of 998 successful calls; the billed cost matched a listed endpoint price on 98.9% of non-cached turns.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [docxology/inference-coop-study](https://github.com/docxology/inference-coop-study)
- GitHub release: [v2026.12.22](https://github.com/docxology/inference-coop-study/releases/tag/v2026.12.22)
- DOI: [10.5281/zenodo.25219739](https://doi.org/10.5281/zenodo.25219739)
- Artifact DOI: [10.5281/zenodo.25554775](https://doi.org/10.5281/zenodo.25554775)
- Zenodo record: [https://zenodo.org/records/25554775](https://zenodo.org/records/25554775)
- Verified local copy of the current edition: [inference-coop-study-2026.12.22.pdf](inference-coop-study-2026.12.22.pdf)
- Historical local PDF: [inference-coop-study.pdf](https://docxology.github.io/media/papers/2026_InferenceCooperative/inference-coop-study.pdf)
- Current PDF (Zenodo, version 2026.12.22): [inference-coop-study.pdf](https://zenodo.org/api/records/25554775/files/inference-coop-study.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 5873b85cb96cf172bbf622e9ebfd12358fb163e1dfd4e9500cdb83dfc529e435

## Citation

> Daniel Ari Friedman (2026). *Inference Cooperative and OpenRouter: Price and Performance Analysis of the Same Open-Weight Models on Green, Enclave, and Marketplace Routes*. Zenodo. DOI: 10.5281/zenodo.25219739. URL: https://doi.org/10.5281/zenodo.25219739.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
