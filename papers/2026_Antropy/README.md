<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 antropy: native multidimensional entropy and configurable complexity analysis

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.23306200-blue)](https://doi.org/10.5281/zenodo.23306200)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026AntropyNativeMultidimensionalEntropy226.html) · [2026 Review · 04:13:53](https://www.youtube.com/watch?v=az3BW3_ymPo&t=15233s)

## Abstract

> antropy v0.3.1 provides typed, configurable entropy and complexity methods for native multidimensional data, including high-dimensional sample entropy (HDSE), related local-template estimators, probability and dependence measures, ordinal measures, FFT/SVD entropy, resource planning and whole-observation inference. This software archive includes reproducible synthetic experiments, prospective power and null-calibration studies, tests, documentation, configuration plans, provenance and the methods manuscript rendered through the pinned docxology/template pipeline. Synthetic demonstrations do not establish biological sample sizes or reproduce the original HDSE paper’s empirical results. Version 0.3.1 adds an authenticated root-level copy of the rendered manuscript; the underlying scientific study snapshots retain their original producer metadata. Repository: https://github.com/docxology/antropy.

## Keywords

`entropy` · `HDSE` · `complexity` · `reproducibility`

## Methods

- **Decoupled spatial template extraction and typed outcome semantics** — Separates multidimensional local spatial template construction from pair selection and estimator computation in antropy-hd 0.3.1, returning typed finite, undefined, or infinite outcomes.
- **Replicated multidimensional synthetic benchmark and prospective** — Evaluates a 54-row baseline, a 150-field replicated Bernoulli-replacement design (1,650 estimates across 1D/2D/3D geometries), and an 18,432-record prospective simulation comparing 4 estimators under Holm correction.

## Key Findings

- Native spatial HDSE and row-major flattened sample entropy differ systematically because their template feature counts and extension geometries differ rather than merely reflecting flattening.
- Retaining distinct undefined and infinite outcome denominators prevents silent bias when extended template matches vanish on finite 3D arrays (such as 6x7x8 fields at p=1, r=1.5).
- A prospective simulation across 18,432 whole-field estimator records and 6,912 decisions quantifies estimator availability separately from Holm-adjusted rejection power.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [docxology/antropy](https://github.com/docxology/antropy)
- GitHub release: [v0.3.1](https://github.com/docxology/antropy/releases/tag/v0.3.1)
- DOI: [10.5281/zenodo.23306200](https://doi.org/10.5281/zenodo.23306200)
- Zenodo record: [https://zenodo.org/records/23306200](https://zenodo.org/records/23306200)
- PDF: [antropy-methods.pdf](https://docxology.github.io/media/papers/2026_Antropy/antropy-methods.pdf)
- PDF SHA-256: [See Zenodo record](https://zenodo.org/records/23306200)

## Citation

> Daniel Ari Friedman (2026). *antropy: native multidimensional entropy and configurable complexity analysis*. Zenodo. DOI: 10.5281/zenodo.23306200. URL: https://doi.org/10.5281/zenodo.23306200.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
