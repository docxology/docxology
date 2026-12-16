<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Inference Cooperative and OpenRouter: Price and Performance Analysis of the Same Open-Weight Models on Green, Enclave, and Marketplace Routes

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25219739-blue)](https://doi.org/10.5281/zenodo.25219739)

---

## Abstract

> The author ran 2,002 calls across 22 routes on December 14, 2026. Of those calls, 1,999 succeeded. OpenRouter had a lower overall cost per call in all 11 direct comparisons with cooperative routes. It kept that advantage in every round in ten comparisons. In ten comparisons, neither route consistently led on mean task score. The study measured the prices users paid. It did not measure power use, emissions, or the security guarantees of hardware enclaves.

## Keywords

`LLM inference` · `inference pricing` · `open-weight models` · `trusted execution environments` · `renewable-powered hosting` · `cooperatives` · `OpenRouter` · `benchmarking`

## Methods

- **Sequential calls in shuffled rounds** — Each of 13 rounds visited every combination of route and task in a shuffled order.
- **Matched route comparisons** — The report compares the costs and times of two routes serving the same named model.
- **Task selection for cost and timing** — The analysis excludes a task from the cost and time ratios when the routes differ in whether the model performs reasoning.
- **Scoring completed tasks** — Mean score comparisons include the tasks that both routes completed.

## Key Findings

- The study recorded 1,999 successful calls out of 2,002 across eight models, 22 routes, and seven tasks.
- OpenRouter had the lower overall cost per call in each of the 11 direct comparisons.
- Under the stricter rule requiring a lead in every round, OpenRouter led on cost in ten comparisons.
- Neither route consistently led on model time in eight comparisons or on mean score in ten.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [docxology/inference-coop-study](https://github.com/docxology/inference-coop-study)
- GitHub release: [v2026.12.14](https://github.com/docxology/inference-coop-study/releases/tag/v2026.12.14)
- DOI: [10.5281/zenodo.25219739](https://doi.org/10.5281/zenodo.25219739)
- Artifact DOI: [10.5281/zenodo.25219740](https://doi.org/10.5281/zenodo.25219740)
- Zenodo record: [https://zenodo.org/records/25219740](https://zenodo.org/records/25219740)
- Historical local PDF: [inference-coop-study.pdf](https://docxology.github.io/media/papers/2026_InferenceCooperative/inference-coop-study.pdf)
- Current PDF (Zenodo, version 2026.12.14): [inference-coop-study.pdf](https://zenodo.org/api/records/25219740/files/inference-coop-study.pdf/content)
- Local PDFs remain preserved historical archives.
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 45f17efaf44ed561ed622a383d29c05e035eb4adb03593c2a9da2033b5f8889d

## Citation

> Daniel Ari Friedman (2026). *Inference Cooperative and OpenRouter: Price and Performance Analysis of the Same Open-Weight Models on Green, Enclave, and Marketplace Routes*. Zenodo. DOI: 10.5281/zenodo.25219739. URL: https://doi.org/10.5281/zenodo.25219739.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Generated from `metadata.json`; edit the metadata source, then run `regenerate_docs.py --apply`._
