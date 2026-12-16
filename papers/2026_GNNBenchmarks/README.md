<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Independent checks for generative models under changing observation laws

**Daniel Ari Friedman** (2026) · *Zenodo (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25247819-blue)](https://doi.org/10.5281/zenodo.25247819)

---

## Abstract

> The benchmark recalculates paired scores and checks whether equal scores hide different recorded outputs. In a separate experiment, a flag tells the reader whether the second of two reports might copy the first. When flag errors and missing reports changed, a reader using the original calibration scored worse on average than one that ignored the flag. The analysis distinguishes arithmetic checks from checks on what a policy could observe.

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies`

## Methods

- **Score reconstruction** — The checker recomputes each paired gain before rounding and tests whether records belong to the correct study, appear in the right order and retain the expected observations.
- **Report provenance** — Four readers use the same two reports but differ in how they model copying and whether they trust the label that marks a copy.
- **Sensitivity to omissions** — An exploratory analysis ranks contributions to a lead and finds how few selected pairs could erase it.

## Key Findings

- Of 20,480 paired comparisons, 7,918 had equal scores. Recorded outputs differed in 2,340 of those ties.
- When flag reliability changed, using the original calibration increased average log loss by 0.04717 nats per decision relative to ignoring the flag (standard error 0.01829).
- In the exploratory analysis, selected omissions could erase 47 of 50 strict leads while leaving at least one pair. In the other three comparisons every pair favored the same policy.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-benchmarks](https://github.com/ActiveInferenceInstitute/gnn-benchmarks)
- DOI: [10.5281/zenodo.25247819](https://doi.org/10.5281/zenodo.25247819)
- Artifact DOI: [10.5281/zenodo.25247820](https://doi.org/10.5281/zenodo.25247820)
- Zenodo record: [https://zenodo.org/records/25247820](https://zenodo.org/records/25247820)
- Verified local copy of the current edition: [gnn-benchmarks.pdf](gnn-benchmarks.pdf)
- Current PDF (Zenodo, version 2026.12.16): [gnn-benchmarks.pdf](https://zenodo.org/api/records/25247820/files/gnn-benchmarks.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: e27de5c9adc787ab4a8fedd57ef547515d2df232ca5860a680f60c27e9cde4bf

## Citation

> Daniel Ari Friedman (2026). *Independent checks for generative models under changing observation laws*. Zenodo (preprint). DOI: 10.5281/zenodo.25247819. URL: https://doi.org/10.5281/zenodo.25247819.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Generated from `metadata.json`; edit the metadata source, then run `regenerate_docs.py --apply`._
