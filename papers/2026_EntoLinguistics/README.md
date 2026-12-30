<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🐜 Ento-Linguistics: Language, Ambiguity, and Scientific Communication in Entomology

**Daniel Ari Friedman, Tucker Cahill Chambers** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.19574117-blue)](https://doi.org/10.5281/zenodo.19574117)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026EntoLinguisticsLanguageAmbiguity109.html) · [2026 Review · 01:47:10](https://www.youtube.com/watch?v=az3BW3_ymPo&t=6430s)

## Abstract

> Ento-Linguistics v1.3.1 is a corpus-custody patch to the v1.3.0 complexity edition. A second exact-text PubMed reconciliation links 59 more archived abstracts to their source records (7,599 of 7,609 now identified; the 10 unreconciled strings stay excluded from headline results), and PMC records titled as corrections, errata, retraction notices or retracted items are excluded from full-text analysis (6,997 of 7,073 stored records analyzed). All analysis layers, both fixed-margin protocols and the vocabulary/threshold diagnostic were regenerated; the paper reports every value from those exports. Six overlapping terminology domains and four source layers retain their descriptive scope; fixed-margin comparisons and heuristic entropy/CACE measures remain distinct from biological interactions, validated meaning or causal reader effects. The 20-minute lecture remains the v1.3.0 GitHub release asset matched to the v1.3.0 paper. Paper figures are CC BY 4.0; software is MIT; source corpus materials retain their providers' terms. Previous version DOIs preserve earlier artifact identities.

## Keywords

`entomology` · `scientific terminology` · `language analysis` · `discourse analysis` · `ant biology` · `eusociality` · `conceptual frameworks` · `active inference` · `terminology networks` · `computational linguistics` · `complex systems` · `complexity`

## Methods

- **Identification of the abstract corpus** — The main analysis uses the 7,599 abstracts that could be linked to their sources. Ten unmatched strings were excluded.
- **Separate document and concept networks** — Distinguishes term co-occurrence in documents from vocabulary overlap among six predefined categories.
- **Sentence-context analysis** — Uses TF-IDF clustering and Shannon entropy to describe how terms appear across sentence contexts.
- **Fixed-margin network comparison** — Compares the selected-term network with a randomized reference that preserves the incidence margins.

## Key Findings

- The main corpus yielded 11,700 candidate terms from 998,645 processed tokens. Rules assigned 1,330 terms to domains.
- The six predefined concept categories shared vocabulary across fifteen relationships.
- Multiple labels applied to 11.9% of assigned terms. This percentage measures overlap in classification.
- The selected-term graph had fewer edges and lower clustering than the randomized reference.
- The proposed CACE scores still need validation against independent human judgments.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [docxology/ento_linguistics](https://github.com/docxology/ento_linguistics)
- GitHub release: [v1.3.1](https://github.com/docxology/ento_linguistics/releases/tag/v1.3.1)
- DOI: [10.5281/zenodo.19574117](https://doi.org/10.5281/zenodo.19574117)
- Artifact DOI: [10.5281/zenodo.23287623](https://doi.org/10.5281/zenodo.23287623)
- Zenodo record: [https://zenodo.org/records/19574117](https://zenodo.org/records/19574117)
- PDF: [Ento_Linguistics_DAF_TCC_v1_04-15-2026.pdf](https://raw.githubusercontent.com/docxology/docxology/main/papers/2026_EntoLinguistics/Ento_Linguistics_DAF_TCC_v1_04-15-2026.pdf)
- PDF: [Ento_Linguistics_manuscript.pdf](https://docxology.github.io/media/papers/2026_EntoLinguistics/Ento_Linguistics_manuscript.pdf)
- PDF SHA-256: 5a6c4f3356a7bf1ebd498c5423ff1b3f6ec24ab75557bb755c2b0cd908fd92e9

## Citation

> Daniel Ari Friedman, Tucker Cahill Chambers (2026). *Ento-Linguistics: Language, Ambiguity, and Scientific Communication in Entomology*. Zenodo. DOI: 10.5281/zenodo.19574117. URL: https://doi.org/10.5281/zenodo.19574117.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
