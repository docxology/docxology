<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Ancient inscriptions and damaged texts: which missing mark would resolve an attribution?

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25579981-blue)](https://doi.org/10.5281/zenodo.25579981)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026AncientInscriptionsDamagedTexts286.html) · [2026 Review · 05:08:01](https://www.youtube.com/watch?v=az3BW3_ymPo&t=18481s)

## Abstract

> Context. Ancient inscriptions and damaged texts: which missing mark would resolve an attribution? This study addresses Which missing mark would resolve an attribution? within the Active Inference Institute GNN program, field: Humanities.
>
> Approach. - Pinned synthetic corpus: 24 inscription groups (16 development, 8 held-out), 4 related witnesses per group (96 fragments), 20 glyphs each over 10-symbol alphabet, 6 provenance strata (3 periods × 2 regions). Each stratum follows a cyclic-stride transition (stride 1/6/2/7/3/8) with 15% noise; true dates are period years 300/600/900 ± 50 years. - Artificial masks: 4 positions per fragment (384 masked preserved characters, 128 held-out); every mask hides a preserved synthetic character with ground truth (mask_source: preserved_character), so query outcomes are evaluable; related witnesses stay in the same group split. - Models and reveal policy: - character_ngrams: global pooled bigram model on development visible transitions, add-0.5 smoothing; date baseline predicts development mean. - contextual_restorer: six stratum-specific bigram models, posterior over strata from visible adjacent pairs, posterior-predictive masked character distribution; date = posterior expected period year. - Entropy-based reveals q=0..3: reveal the masked position minimizing expected total predictive entropy of remaining masked characters. Revealed chars are fed back into posterior/context for the next prediction. - 7 tests, 5 evidence files (protocol, corpus data, restoration results, analysis, report), deterministic replay manifest.
>
> Findings. - Gate passes: 24 groups / 96 witnesses; group split disjoint; related witnesses same split; preserved characters supply evaluable masks (384) and query outcomes; contextual restorer beats n-grams; entropy reveals reduce held-out character log loss monotonically. - Held-out restoration (character log loss / date MAE): - character_ngrams q=0: 2.1540 / 134.81 years. - contextual_restorer q=0: 1.3733 / 21.25 years. - Entropy reveals: q=1 1.1955 / 21.25 (96 remaining chars); q=2 1.0691 / 21.25 (64 remaining); q=3 0.8480 / 21.25 (32 remaining). - Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
>
> Scope. Synthetic 24-group cyclic-stride corpus with six provenance strata and 10 glyphs; no licensed real inscription corpus, Ithaca weights, transcription states or parallel editions were downloaded. Masks hide preserved synthetic characters only; authentic losses remain unresolved without independent evidence and no historical or provenance claim follows. See docs/review.md (docs/review.md).
>
> Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated gate and release boundary. See [@fig:design], [@fig:results], [@fig:sensitivity] and [@fig:checks].
>
> Keywords: humanities; paired simulation; evidence registry; reproducibility
>
> This preprint reports controlled synthetic experiments. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source code and release: https://github.com/ActiveInferenceInstitute/gnn-domain-inscriptions · Release v2026.12.23.1 (https://github.com/ActiveInferenceInstitute/gnn-domain-inscriptions/releases/tag/v2026.12.23.1).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies` · `humanities` · `paired simulation` · `evidence registry`

## Methods

_No paper-specific methods have been summarized yet; see the abstract and the full text._

## Key Findings

_No paper-specific findings have been summarized yet; see the abstract and the full text._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-inscriptions](https://github.com/ActiveInferenceInstitute/gnn-domain-inscriptions)
- GitHub release: [v2026.12.23.1](https://github.com/ActiveInferenceInstitute/gnn-domain-inscriptions/releases/tag/v2026.12.23.1)
- DOI: [10.5281/zenodo.25579981](https://doi.org/10.5281/zenodo.25579981)
- Artifact DOI: [10.5281/zenodo.25579982](https://doi.org/10.5281/zenodo.25579982)
- Zenodo record: [https://zenodo.org/records/25579982](https://zenodo.org/records/25579982)
- Verified local copy of the current edition: [gnn-domain-inscriptions.pdf](gnn-domain-inscriptions.pdf)
- Current PDF (Zenodo, version 2026.12.23): [gnn-domain-inscriptions.pdf](https://zenodo.org/api/records/25579982/files/gnn-domain-inscriptions.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 1602c282f0ab6828ed713c216508d661f1f7501de729c0d39ad48bd951b49e1b

## Citation

> Daniel Ari Friedman (2026). *Ancient inscriptions and damaged texts: which missing mark would resolve an attribution?*. Zenodo. DOI: 10.5281/zenodo.25579981. URL: https://doi.org/10.5281/zenodo.25579981.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
