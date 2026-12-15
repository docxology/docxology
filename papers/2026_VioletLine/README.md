<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Violet Line: Reviewing Records of Affected-Party Consent

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.22833487-blue)](https://doi.org/10.5281/zenodo.22833487)

---

## Abstract

> Violet Line checks whether a dated project dossier documents its declared affected parties, their recorded statements, and the uses under review. A reviewer submits a bounded JSON project file and a review day. The software applies a versioned rule registry and emits a native assessment and optional transport envelope. Its ACCOUNTED, UNACCOUNTED, and OUT_OF_SCOPE outcomes describe documentation coverage. Permission remains a decision for the affected parties and governing process.
>
> This edition updates the earlier working paper (DOI 10.5281/zenodo.22833488). The manuscript and original prose are licensed CC BY 4.0. Software in the tagged source carries Apache-2.0, with the separate MIT notice retained for the vendored Witness test fixture.

## Keywords

`consent` · `affected parties` · `research ethics` · `governance`

## Methods

- **Dated review of a project dossier** — The reviewer supplies a project file and a review date. The evaluator checks the declared parties, statements and uses against a versioned set of rules.
- **Worked comparisons** — The study varies one type of evidence or the review date while holding the project description, tags and roster fixed.

## Key Findings

- Removing party B’s statement leaves a gap in the declared roster and changes the worked example to UNACCOUNTED.
- In the October 19 review, the evaluator sets aside a withdrawal dated October 20 and returns ACCOUNTED.
- The verdict describes documentation coverage. It cannot grant permission.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [docxology/violet_line_public](https://github.com/docxology/violet_line_public)
- GitHub release: [v0.5.0](https://github.com/docxology/violet_line_public/releases/tag/v0.5.0)
- DOI: [10.5281/zenodo.22833487](https://doi.org/10.5281/zenodo.22833487)
- Artifact DOI: [10.5281/zenodo.25069476](https://doi.org/10.5281/zenodo.25069476)
- Zenodo record: [https://zenodo.org/records/25069476](https://zenodo.org/records/25069476)
- PDF: [violet_line_combined.pdf](https://docxology.github.io/media/papers/2026_VioletLine/violet_line_combined.pdf)
- PDF SHA-256: e0f38467dfbbb0e95f3cef2e5c3069a0d860186c03dd09b260bcef264c4912e7

## Citation

> Daniel Ari Friedman (2026). *Violet Line: Reviewing Records of Affected-Party Consent*. Zenodo. DOI: 10.5281/zenodo.22833487. URL: https://doi.org/10.5281/zenodo.22833487.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Generated from `metadata.json`; edit the metadata source, then run `regenerate_docs.py --apply`._
