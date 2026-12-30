<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Reading Declared Resource Use and Commitments with Copper Line

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25069690-blue)](https://doi.org/10.5281/zenodo.25069690)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026ReadingDeclaredResourceUse255.html) · [2026 Review · 03:23:09](https://www.youtube.com/watch?v=az3BW3_ymPo&t=12189s)

## Abstract

> Copper Line helps maintainers and reviewers read one dated declaration of finite resources. The caller provides each pool's capacity, unit and inclusive period, then lists recorded use, remaining commitments and proposals with quantities or explicit unknowns. A deterministic Python evaluator matches entries to their exact pools, sums nonnegative integer bounds and computes signed headroom wherever total exposure is complete. It returns per-pool capacity findings, intake diagnostics and entry-level burden records with attribution, withholding and contestation. The CLI also writes replayable archives and the common Line envelope. In the synthetic finite-time fixture, two person-hours used and five remaining produce exposure [7, 7] and headroom [1, 1] against eight person-hours. Executable variations test the capacity boundary, unroutable rows, and unknown proposals and commitments. The arithmetic applies to declared values. Fairness, consent, authority, liability, permission, the truth of the inputs and the usefulness of the tool in practice remain outside its evidence.
>
> This working paper and its original illustrations use CC BY 4.0. The separately licensed software uses Apache-2.0. See the tagged source for the exact license files and notices.

## Keywords

`finite resources` · `interval arithmetic` · `burden attribution` · `line set`

## Methods

- **Deterministic Python evaluator (copper-line CLI) with staged strict-JSON** — Deterministic Python evaluator (copper-line CLI) with staged strict-JSON intake: exact object shapes, duplicate-field and non-finite rejection, and typed rejection of booleans, floats, negative values, reversed bounds and unequal measured bands.
- **Per-pool interval arithmetic over nonnegative integer bounds** — Per-pool interval arithmetic over nonnegative integer bounds: recorded use and remaining commitments enter exposure, proposals stay separate, and completeness requires no blocking intake and no unknown exposure entries for that pool.
- **Pool-state precedence COPPER_LIMIT_EXCEEDED** — Pool-state precedence COPPER_LIMIT_EXCEEDED, COPPER_EXPOSURE_INCOMPLETE, COPPER_NO_ENTRIES, COPPER_LIMIT_UNCERTAIN and COPPER_WITHIN_DECLARED_LIMIT, with signed headroom [capacity - U, capacity - L] only for complete nonempty exposure.
- **Canonical sorted-key JSON SHA-256 identities bind the declaration** — Canonical sorted-key JSON SHA-256 identities bind the declaration, complete report and archive; the CLI archive, explicit replay and canonical report projection all consume the same native reading, exercised by worked cases C1-C7.

## Key Findings

- Against eight person-hours, two hours used plus five hours remaining give exposure [7, 7] and headroom [1, 1], reported as COPPER_WITHIN_DECLARED_LIMIT.
- Adding a separate three-hour commitment raises complete exposure to [10, 10] with headroom [-2, -2] (exceeded); widening the remaining band to [5, 7] gives exposure [7, 9] and headroom [-1, 1] (uncertain).
- A known subtotal [9, 9] plus an unknown commitment already proves exceedance of capacity 8 while headroom stays null; an unknown proposal leaves exposure [7, 7] and headroom [1, 1] and marks only proposal completeness false.
- Separate pools never combine even with the same unit: an added November cash pool reads [1,500, 1,500] exposure against 4,000 cents, and a December time pool reads [1, 1] against eight hours, while dimension-mismatched rows are retained but block the reading.

## Artifacts

- GitHub repository: [docxology/copper_line](https://github.com/docxology/copper_line)
- GitHub release: [v0.3.0](https://github.com/docxology/copper_line/releases/tag/v0.3.0)
- DOI: [10.5281/zenodo.25069690](https://doi.org/10.5281/zenodo.25069690)
- Zenodo record: [https://zenodo.org/records/25069690](https://zenodo.org/records/25069690)
- PDF: [copper_line_combined.pdf](https://docxology.github.io/media/papers/2026_ReadingDeclaredResource/copper_line_combined.pdf)
- PDF SHA-256: [See Zenodo record](https://zenodo.org/records/25069690)

## Citation

> Daniel Ari Friedman (2026). *Reading Declared Resource Use and Commitments with Copper Line*. Zenodo. DOI: 10.5281/zenodo.25069690. URL: https://doi.org/10.5281/zenodo.25069690.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
