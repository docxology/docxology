<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 The Violet Line: A Consent Ledger of Affected Parties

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

- **Per-project consent ledger with four recorded states** — Defines a ledger of (party, state, scope, date) records where absence of consent is represented only by an explicit UNRECORDED state.
- **Staged, fail-closed intake with set-aside codes** — Intake dispositions every submitted record as KEPT or one of four set-aside codes with a preserving note, never dropping or inventing states.
- **Tag-matched rule registry producing three verdicts** — Versioned consent rules are matched to projects by declared tags and scored against the kept ledger to yield ACCOUNTED, UNACCOUNTED, or OUT_OF_SCOPE.
- **Formal definitions and propositions bound to tests** — States the instrument's behaviour as definitions and propositions (non-permission, fail-closed, declines persist, scope travels) linked to a claim-ledger test.
- **Worked example reviews** — Illustrates behaviour with a community interview study, a fully set-aside submission, and an out-of-scope project.

## Key Findings

- In the worked interview example, one UNRECORDED moderator entry causes the review to return UNACCOUNTED, with absence recorded rather than inferred.
- Empty, fully set-aside, or unscorable inputs return UNACCOUNTED with a note rather than raising an exception or a fabricated value.
- No verdict, including ACCOUNTED, grants or implies permission; it describes ledger coverage only.
- The author notes the instrument cannot verify that a recorded state was given honestly, freely, or recently, and that ACCOUNTED is coverage, not safety.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [docxology/violet_line_public](https://github.com/docxology/violet_line_public)
- GitHub release: [v0.5.0](https://github.com/docxology/violet_line_public/releases/tag/v0.5.0)
- DOI: [10.5281/zenodo.22833487](https://doi.org/10.5281/zenodo.22833487)
- Zenodo record: [https://zenodo.org/records/22833487](https://zenodo.org/records/22833487)
- PDF: [violet_line_combined.pdf](https://docxology.github.io/media/papers/2026_VioletLine/violet_line_combined.pdf)
- PDF SHA-256: [See Zenodo record](https://zenodo.org/records/22833487)

## Citation

> Daniel Ari Friedman (2026). *The Violet Line: A Consent Ledger of Affected Parties*. Zenodo. DOI: 10.5281/zenodo.22833487. URL: https://doi.org/10.5281/zenodo.22833487.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Generated from `metadata.json`; edit the metadata source, then run `regenerate_docs.py --apply`._
