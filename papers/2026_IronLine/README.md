<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 The Iron Line: Comparing Recorded Recovery Exercises with Declared Targets

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25069692-blue)](https://doi.org/10.5281/zenodo.25069692)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026IronLineComparingRecorded256.html) · [2026 Review · 03:24:44](https://www.youtube.com/watch?v=az3BW3_ymPo&t=12284s)

## Abstract

> A reviewer of a recovery exercise needs to see which recorded outcomes meet the targets for a named disruption. Iron takes a scenario, the exercise records, and an explicit review date. Its Python command compares the declared procedure and environment, measured restoration time, recovery-point gap and required outcomes for each episode. It produces a JSON report that preserves every episode and the reasons for findings, including misses, incomplete material, and expired or mismatched records. The same comparison supplies a replayable archive and an envelope for downstream review. The synthetic teaching declaration retains a restoration miss alongside a later within-target episode and shows how incomplete records stay separate. These cases establish the calculation on the supplied inputs. Questions about actual recovery, operating performance and the usefulness of separate packaging require independent evidence.
>
> This working paper and its original illustrations use CC BY 4.0. The separately licensed software uses Apache-2.0. See the tagged source for the exact license files and notices.

## Keywords

`documented recovery` · `scenario-bound exercises` · `recorded target comparisons`

## Methods

- **Deterministic Python evaluator (iron-line CLI) over strict typed** — Deterministic Python evaluator (iron-line CLI) over strict typed JSON scenario and exercise records: integer seconds, exact top-level keys, duplicate-field and non-finite rejection, and nullable measurements or targets that never become zero.
- **Canonical sorted-key JSON SHA-256 identity binds the full** — Canonical sorted-key JSON SHA-256 identity binds the full scenario (targets, required outcomes, procedure and environment digests, review window); applicability requires matching scenario, procedure and environment spellings.
- **Per-episode comparison of measured restoration time and recovery-point** — Per-episode comparison of measured restoration time and recovery-point gap against integer targets at an explicit review date, with signed deltas and independent miss, missing-material, aging and inapplicability precedence.
- **Complete JSON report plus lossless archive, explicit replay** — Complete JSON report plus lossless archive, explicit replay and a ten-field line.report-envelope/1.0; behavior tests cover boundary equality, aging, future dates, malformed intake and incomplete-episode round trips.

## Key Findings

- In the synthetic teaching declaration, an earlier episode restoring in 2,400 s against a 1,800 s limit (+600 s) is a target miss, while a later 1,200 s restoration (-600 s) with a 600 s recovery-point gap (-300 s) is within declared targets.
- Precedence retains contrary evidence: an old episode with a failed manifest and a missing reference stays target-missed while carrying both aged and missing-material flags.
- Boundary tests treat measurements equal to their limits as within targets, an episode exactly at the 30-day window as within and 31 days as aged; future or identity-mismatched episodes are inapplicable but remain visible.
- Splitting a record into duration-only and gap-only episodes yields IRON_MATERIAL_MISSING in the transported report and cannot combine into a success, and a null measurement or target leaves that difference null.

## Artifacts

- GitHub repository: [docxology/iron_line](https://github.com/docxology/iron_line)
- GitHub release: [v0.2.2](https://github.com/docxology/iron_line/releases/tag/v0.2.2)
- DOI: [10.5281/zenodo.25069692](https://doi.org/10.5281/zenodo.25069692)
- Zenodo record: [https://zenodo.org/records/25069692](https://zenodo.org/records/25069692)
- PDF: [iron-line-0.2.1.pdf](https://docxology.github.io/media/papers/2026_IronLine/iron-line-0.2.1.pdf)
- PDF SHA-256: [See Zenodo record](https://zenodo.org/records/25069692)

## Citation

> Daniel Ari Friedman (2026). *The Iron Line: Comparing Recorded Recovery Exercises with Declared Targets*. Zenodo. DOI: 10.5281/zenodo.25069692. URL: https://doi.org/10.5281/zenodo.25069692.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
