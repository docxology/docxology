<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 A Reproducible Multi-Phase Literature-Review Pipeline for Exoplanet Atmospheres

**Daniel Ari Friedman** (2026) · *GitHub Releases*

---

[Publication page](https://danielarifriedman.com/works/Friedman2026ReproducibleMultiPhaseLiterature261.html) · [2026 Review · 00:30:43](https://www.youtube.com/watch?v=az3BW3_ymPo&t=1843s)

## Abstract

> The methods manuscript presents a configurable literature-review pipeline using a synthetic exoplanet-atmosphere corpus. It describes source-aware retrieval, multi-phase review, and optional language-model analysis.

## Keywords

`literature review` · `evidence provenance` · `exoplanet atmospheres` · `reproducible research` · `synthetic data`

## Methods

- **Three-phase progressive search architecture** — Organizes retrieval into ordered foundation, JWST, and molecular-detection phases that share de-duplication and cross-phase citation validation while progressively narrowing coverage.
- **Multi-engine retrieval with canonical identifier de-duplication** — Dispatches configured queries to arXiv, OpenAlex, Semantic Scholar, and Crossref adapters, then reconciles records by DOI > arXiv ID > Semantic Scholar ID > OpenAlex ID > normalized-title digest.
- **Deterministic relevance and year screening with optional LLM filters** — Drops records whose title and abstract contain none of the configured relevance keywords, treats an empty keyword list as no filter, applies configured year bounds, and allows optional LLM classification by phase.
- **Offline deterministic fixture replay** — Replays a labeled synthetic corpus with reserved identifiers and generated authors through the phase-provenance contract, enabling CI and structural testing without network access or model providers.

## Key Findings

- The de-duplicated corpus contains 46 records spanning 2000–2023, with a 6.76% compound annual growth rate, a 2.1-year doubling time, and a 2023 peak of 9 records.
- Phase 3 retained 29 records under five configured molecule-oriented query groups (H2O, CO2, CH4, H2S, Na/K), a retrieval design that does not assert species prevalence or a scientific trend.
- Observational Methods is the largest configured subfield at 51.4% of the classified corpus.
- The retained corpus forms a citation network of 132 relationships across 70 papers, with 2.73% density.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [docxology/template_advanced_literature_review](https://github.com/docxology/template_advanced_literature_review)
- GitHub release: [v0.1.0](https://github.com/docxology/template_advanced_literature_review/releases/tag/v0.1.0)
- PDF: [2026_ExoplanetReviewPipeline.pdf](https://docxology.github.io/media/papers/2026_ExoplanetReviewPipeline/2026_ExoplanetReviewPipeline.pdf)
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

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
