<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 A Reproducible Multi-Phase Literature-Review Pipeline for Exoplanet Atmospheres

**Daniel Ari Friedman** (2026) · *GitHub Releases*

---

## Abstract

> The methods manuscript presents a configurable literature-review pipeline using a synthetic exoplanet-atmosphere corpus. It describes source-aware retrieval, multi-phase review, and optional language-model analysis.

## Keywords

`literature review` · `evidence provenance` · `exoplanet atmospheres` · `reproducible research` · `synthetic data`

## Methods

- **Configurable multi-phase literature-review pipeline with phase-aware** — Configurable multi-phase literature-review pipeline with phase-aware retrieval and preserved provenance, demonstrated on a tracked synthetic exoplanet-atmosphere corpus.
- **Three search phases—broad foundation (2010 onward), JWST-focused (2020** — Three search phases—broad foundation (2010 onward), JWST-focused (2020 onward), and molecular-detection (2015 onward)—with deterministic year, venue, and citation filters plus optional LLM-based abstract filtering and cross-phase validation.
- **Downstream stages for deduplication, bibliometrics, text analytics** — Downstream stages for deduplication, bibliometrics, text analytics, embeddings and topics, knowledge-graph extraction, and reproducibility scoring, followed by manuscript generation.
- **Offline replay regenerates the analysis, figures, and paper** — Offline replay regenerates the analysis, figures, and paper from the committed corpus without retrieval or model providers; a pinned verifier checks retained outputs.

## Key Findings

- The v0.1.0 release verified all 100 retained output records against the pinned source, including its 43-page PDF and HTML reader.
- All eight Stage 04 checks passed, and the qualification run passed 93 tests at 91.58% coverage.
- The offline workflow reproduces the analysis and manuscript from the synthetic corpus without live retrieval or model providers, keeping demonstration results distinct from empirical exoplanet claims.
- Phase provenance is preserved across search, filtering, and analysis, allowing later phases to validate or extend earlier-phase findings.

## Artifacts

- GitHub repository: [docxology/template_advanced_literature_review](https://github.com/docxology/template_advanced_literature_review)
- GitHub release: [v0.1.0](https://github.com/docxology/template_advanced_literature_review/releases/tag/v0.1.0)
- PDF SHA-256: 33315b3323227691506c1b6370f1ee7449f104e460bf6d9189681d395e06f27f

## Citation

> Daniel Ari Friedman (2026). *A Reproducible Multi-Phase Literature-Review Pipeline for Exoplanet Atmospheres*. GitHub Releases.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Generated from `metadata.json`; edit the metadata source, then run `regenerate_docs.py --apply`._
