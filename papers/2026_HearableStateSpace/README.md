<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Hearable State-Space Music Inference in RxInfer.jl: exact GNN state-space inference, formal guarantees, exact three-seed statistics, and proof-bound MIDI clocks in a continuation program

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25579146-blue)](https://doi.org/10.5281/zenodo.25579146)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026HearableStateSpaceMusic279.html) · [2026 Review · 02:36:47](https://www.youtube.com/watch?v=az3BW3_ymPo&t=9407s)

## Abstract

> Hearable State-Space Music Inference in RxInfer.jl reports a six-study continuation of the GNN-MIDI program in which Generalized Notation Notation (GNN) models are compiled into exact categorical chains and executed in Julia 1.13.4 with RxInfer 6.2.0. Every posterior is checked against an independent Python forward–backward recursion, and recovered timing is written back to editable Standard MIDI and synchronized audio.
>
> The 42-page manuscript develops 36 auto-numbered formal blocks across eight kinds (10 definitions, 12 propositions, 1 theorem, 2 lemmas, 3 corollaries, 1 axiom, 4 examples, 3 remarks) and 19 numbered equations. Formal results cover flat telescoping hazards and uniform support priors, run-length semi-Markov compression, feasibility-conditioned multi-cut paths and a Kullback–Leibler dilution identity, clipped conditional-logit calibration, Hamming-risk decoding versus path-MAP decoding, truth-poisoning invariance, and layered soundness of additive LilyPond clock-proof extensions.
>
> Across six fresh studies, 429 native RxInfer chains evaluate 429 registered mask realizations on three seeds per work. Targeted fixes repair three preserved negatives without hiding tradeoffs: nested sparse selection repairs Schumann Op. 48/5 onset recovery (1/3 to 3/3), extended multi-scale exit cues repair Chopin Op. 28/4 return timing (0/3 to 3/3), and externally selected onset context resolves Grieg Op. 65/6 and Naujalis Op. 7 long-dwell alias ties (0/3 to 3/3) while compressing 660 and 564 per-pulse states to five run-length states. Exact three-seed statistics (95% Clopper–Pearson intervals, paired seed-level trajectories and exact two-sided sign-flip randomization tests) are derived deterministically from frozen benchmark rows: a 3/3 count carries interval [0.292, 1.000], the minimum two-sided sign-flip p-value is 0.25, and the Chopin return repair shifts exact recovery from 0/3 to 3/3 with only +0.001 mean true-pair probability change (wins/ties/losses 2/0/1).
>
> Meter-change-aware LilyPond proofs verify 10/12 screening entries (plus tracked Schubert D. 828, for 11 total verified proof entries) against publisher MIDI clocks; two entries remain explicitly blocked with documented diagnostics. Parents and additive proof extensions keep all prior registries and proof engines byte-identical.
>
> Preserved negative findings include joint ten-feature onset regressions, uniform extended exit-cue slippage on Bach BWV 847, the conditioned seed-47 near-tie at p = 0.480, geometric hazard survival bias, and decoder disagreements between path-MAP and marginal-median rules. Audit receipts record zero cross-Python differences on Python 3.14 and 3.15, 167/167 coupled_midi tests on both interpreters, native forward–backward errors at most 1.44e-15, and 9/9 template validation checks with zero unsupported manuscript tokens in an evidence registry of 100,468 facts.
>
> Files: the final 42-page PDF, a self-contained offline HTML edition, the combined continuation program bundle (studies, code, models, protocols, corpus sources, tools, manuscript source, web bundle, reports and receipts), MANIFEST.json and RELEASE-ASSETS.sha256. Code and manuscript source: https://github.com/ActiveInferenceInstitute/gnn-domain-music (release v2026.12.23). Original paper DOI: 10.5281/zenodo.25247867. License: Apache-2.0.

## Keywords

`active inference` · `generalized notation notation` · `RxInfer.jl` · `symbolic music` · `MIDI` · `semi-Markov models` · `Bayesian inference` · `beat tracking` · `tempo inference` · `reproducible research`

## Methods

_No paper-specific methods have been summarized yet; see the abstract and the full text._

## Key Findings

_No paper-specific findings have been summarized yet; see the abstract and the full text._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-music](https://github.com/ActiveInferenceInstitute/gnn-domain-music)
- GitHub release: [v2026.12.23](https://github.com/ActiveInferenceInstitute/gnn-domain-music/releases/tag/v2026.12.23)
- DOI: [10.5281/zenodo.25579146](https://doi.org/10.5281/zenodo.25579146)
- Artifact DOI: [10.5281/zenodo.25579147](https://doi.org/10.5281/zenodo.25579147)
- Zenodo record: [https://zenodo.org/records/25579147](https://zenodo.org/records/25579147)
- Verified local copy of the current edition: [continuation-manuscript.pdf](continuation-manuscript.pdf)
- Current PDF (Zenodo, version 2026.12.23): [continuation-manuscript.pdf](https://zenodo.org/api/records/25579147/files/continuation-manuscript.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: b9fc0c6a34ba54301e6eb022b62194e01df773aab061bd5c23d34081d27722fa

## Citation

> Daniel Ari Friedman (2026). *Hearable State-Space Music Inference in RxInfer.jl: exact GNN state-space inference, formal guarantees, exact three-seed statistics, and proof-bound MIDI clocks in a continuation program*. Zenodo. DOI: 10.5281/zenodo.25579146. URL: https://doi.org/10.5281/zenodo.25579146.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
