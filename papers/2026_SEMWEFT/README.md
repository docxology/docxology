<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 SEMWEFT: Semantic Embedding Maps With Explicit Fiber Terms

**Daniel Ari Friedman** (2026) · *Zenodo (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24910333-blue)](https://doi.org/10.5281/zenodo.24910333)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026SEMWEFTSemanticEmbeddingMaps251.html) · [2026 Review · 05:20:33](https://www.youtube.com/watch?v=az3BW3_ymPo&t=19233s)

## Abstract

> For the ambiguous word bank, a 2-coordinate chart of Qwen3-0.6B states at the word identified the authored sense of 16 of 16 held-out uses, while the decoder at a later answer cue chose the designated topic word for 9 of them. SEMWEFT (Semantic Embedding Maps With Explicit Fiber Terms) measures such discrepancies. It maps contextual states on calibration-fitted axes. The fiber over a point of the chart holds every hidden state with those displayed coordinates; changing the part of a state outside the chart moves it within its fiber. A peak rule asks whether held-out states form a separate prominent density maximum for each sense along a chart axis. For a final normalized state and a specified token pair, the contribution of the off-chart part to the log-odds is exact. For an earlier raw state, a donor edit replaces that part with another prompt’s and runs the remaining decoder.
>
> In an experiment on 8 nouns, the post-trained Qwen3-0.6B checkpoint and the base SmolLM2-135M checkpoint each received 8,192 raw completion prompts. On held-out formats and clues, 5 nouns retained sense-matched projected peaks in both checkpoints under every specified omission. Each held comparison is a binary choice between the displayed answer words, and several comparisons share a prefix. The intended displayed token won 1,574 of 2,048 such comparisons in Qwen and 1,331 in SmolLM2. In a separate crossed-material experiment on seal and bat, 14 of 16 terminal fields passed the projected full-sample rule, 8 passed the planar basin rule, and 2 of 16 planar fields kept a sense-matched pair under every format-and-clue omission. In a further donor experiment on 1,024 fresh prompts per checkpoint, adding the separately normalized chart-only and fiber-only effects predicted a different strict winner from the joint edit in 39 of 3,072 terminal donor cases, each within 0.0904 nats of a tie. On that donor battery the base release of the post-trained checkpoint passed the same peak tests and showed opposing chart and fiber allocations like those of the smaller base model. In decoders trained from 10 new matched seeds at several field weights, the advantage of true over shuffled field labels took different point estimates on the original and the newly authored grammar frames, and no step between adjacent weights changed it by an amount whose interval excluded zero. With the loss weight fixed in advance on a validation grammar, field training exceeded shuffled-label training on newly authored frames that reuse the training vocabulary by +5.50 percentage points averaged over training, with an exact interval from +2.72 to +8.39 over 10 further seeds. Together these measurements identify which conclusions depend on the chart, the wording of the alternatives, and the decoder computation at the site of an intervention.

## Keywords

`interpretability` · `language models` · `word senses` · `hidden states` · `kernel density`

## Methods

- **Calibration-fitted coordinate charts with explicit fiber decomposition** — Projects contextual LLM hidden states onto 2D calibration charts while isolating the off-chart fiber contribution via exact terminal log-odds decomposition and raw-state donor edits.
- **Multi-noun density-peak robustness and crossed answer-vocabulary battery** — Evaluates held-out sense peaks and downstream decoder choices across 8,192 prompts per checkpoint (Qwen3-0.6B and SmolLM2-135M), 3,072 donor edits, and 10 matched decoder seeds.

## Key Findings

- On bank, a 2D Qwen3-0.6B chart classified 16 of 16 held-out word uses by sense while the downstream decoder selected the topic word for only 9 of 16; on bat, an off-chart fiber contribution of -2.57 nats reversed a +0.21 nat chart preference to -2.36 nats.
- Across 8 nouns, 5 retained sense-matched projected density peaks in both checkpoints under every held-out format and clue omission; the intended token won 1,574 of 2,048 comparisons in Qwen and 1,331 in SmolLM2.
- In decoders trained from 10 fresh seeds at fixed loss weight, field-label training outperformed shuffled labels by +5.50 percentage points (+2.72 to +8.39 exact interval) on new grammar frames.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [docxology/SEMWEFT](https://github.com/docxology/SEMWEFT)
- GitHub release: [v0.20.0](https://github.com/docxology/SEMWEFT/releases/tag/v0.20.0)
- DOI: [10.5281/zenodo.24910333](https://doi.org/10.5281/zenodo.24910333)
- Artifact DOI: [10.5281/zenodo.24910334](https://doi.org/10.5281/zenodo.24910334)
- Zenodo record: [https://zenodo.org/records/24910334](https://zenodo.org/records/24910334)
- Verified local copy of the current edition: [SEMWEFT.pdf](https://docxology.github.io/media/papers/2026_SEMWEFT/SEMWEFT.pdf)
- Current PDF (Zenodo, version 0.20.0): [SEMWEFT.pdf](https://zenodo.org/api/records/24910334/files/SEMWEFT.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 9e9d1db24d67ed2c6aecaef13b85d40d3e07404dbd5d68c2d3f8b60ead0ee7b0

## Citation

> Daniel Ari Friedman (2026). *SEMWEFT: Semantic Embedding Maps With Explicit Fiber Terms*. Zenodo (preprint). DOI: 10.5281/zenodo.24910333. URL: https://doi.org/10.5281/zenodo.24910333.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
