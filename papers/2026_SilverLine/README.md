<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 The Silver Line: A Memory-and-Succession Instrument

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24069438-blue)](https://doi.org/10.5281/zenodo.24069438)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026SilverLineMemorySuccession223.html) · [2026 Review · 03:21:25](https://www.youtube.com/watch?v=az3BW3_ymPo&t=12085s)

## Abstract

> A memory-and-succession instrument in the docxology line set. It reads a declared succession picture — what is preserved, what is entrusted to whom, what is allowed to lapse — and returns a verdict about declared provision and review gaps, pinned to a registry digest. A KEPT verdict describes declared custody at a review date; it is never permission and never a promise that anything survives. Subtitle: What is preserved, what is entrusted to whom, what is allowed to lapse Code is MIT licensed; see LICENSE in the repository.

## Keywords

`memory` · `succession` · `active inference` · `declared custody` · `review gaps`

## Methods

- **Keepsake registry with retention, restraint and lapse families** — Declares kept items in a registry that carries restraint and lapse families alongside retention, so lapse is part of the declaration.
- **Staged intake that sets aside malformed content with a note** — Normalizes each declared succession item at intake; malformed content is noted and set aside rather than crashing or being repaired.
- **Tag-intersection matching and present/missing evidence-label split** — Matches keepsakes to items by intersecting tags, then splits each keepsake's required evidence labels into present and missing.
- **Verdict pinned to ISO review date and SHA-256 registry digest** — Each succession reading's verdict is tied to the review date and a SHA-256 digest of the keepsake registry that produced it.
- **Worked example envelope: small lab-archive succession** — Runs the reading on a worked JSON example with one declared record, a named custodian and a partial evidence set, plus an empty-registry control.

## Key Findings

- On the worked lab-archive example, the reading returns NEEDS_PROVISION, while the empty-registry control fails closed.
- The formalism states that an empty scan set yields OUTSIDE_SCOPE with an intake note, and an unscorable registry yields NEEDS_REWORK with no findings.
- A gap on a lapse-accepted keepsake is treated as a declared release (NEEDS_PROVISION), not a defect.
- The paper limits verdicts to declaration coverage: it does not verify labels are real, judge quality, or guarantee survival.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- DOI: [10.5281/zenodo.24069438](https://doi.org/10.5281/zenodo.24069438)
- Artifact DOI: [10.5281/zenodo.22833486](https://doi.org/10.5281/zenodo.22833486)
- Zenodo record: [https://zenodo.org/records/22833485](https://zenodo.org/records/22833485)
- PDF: [silver_line_combined.pdf](https://docxology.github.io/media/papers/2026_SilverLine/silver_line_combined.pdf)
- PDF SHA-256: [See Zenodo record](https://zenodo.org/records/22833485)

## Citation

> Daniel Ari Friedman (2026). *The Silver Line: A Memory-and-Succession Instrument*. Zenodo. DOI: 10.5281/zenodo.24069438. URL: https://doi.org/10.5281/zenodo.24069438.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
