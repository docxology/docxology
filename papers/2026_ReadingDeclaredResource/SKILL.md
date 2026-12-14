---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "Reading Declared Resource Use and Commitments with Copper Line"
description: "Copper Line helps maintainers and reviewers read one dated declaration of finite resources. The caller provides each pool's capacity, unit and inclusive period, then lists recorded use, remaining commitments and proposals with quantities or explicit ..."
tags: ["finite-resources", "interval-arithmetic", "burden-attribution", "line-set", "exposure-completeness", "declared-commitments"]
domain: "Computational"
citation: "Daniel Ari Friedman (2026). *Reading Declared Resource Use and Commitments with Copper Line*. Zenodo."
doi: "10.5281/zenodo.25069690"
---

# Reading Declared Resource Use and Commitments with Copper Line

**Daniel Ari Friedman** (2026) · Computational

## Context

This work addresses topics in **Computational**: finite resources, interval arithmetic, burden attribution, line set.

## Methods

Primary methods and techniques applied in this work:

- **Deterministic Python evaluator (copper-line CLI) with staged strict-JSON** — Deterministic Python evaluator (copper-line CLI) with staged strict-JSON intake: exact object shapes, duplicate-field and non-finite rejection, and typed rejection of booleans, floats, negative values, reversed bounds and unequal measured bands.
- **Per-pool interval arithmetic over nonnegative integer bounds** — Per-pool interval arithmetic over nonnegative integer bounds: recorded use and remaining commitments enter exposure, proposals stay separate, and completeness requires no blocking intake and no unknown exposure entries for that pool.
- **Pool-state precedence COPPER_LIMIT_EXCEEDED** — Pool-state precedence COPPER_LIMIT_EXCEEDED, COPPER_EXPOSURE_INCOMPLETE, COPPER_NO_ENTRIES, COPPER_LIMIT_UNCERTAIN and COPPER_WITHIN_DECLARED_LIMIT, with signed headroom [capacity - U, capacity - L] only for complete nonempty exposure.
- **Canonical sorted-key JSON SHA-256 identities bind the declaration** — Canonical sorted-key JSON SHA-256 identities bind the declaration, complete report and archive; the CLI archive, explicit replay and canonical report projection all consume the same native reading, exercised by worked cases C1-C7.

## Key Findings

Core contributions and results:

- Against eight person-hours, two hours used plus five hours remaining give exposure [7, 7] and headroom [1, 1], reported as COPPER_WITHIN_DECLARED_LIMIT.
- Adding a separate three-hour commitment raises complete exposure to [10, 10] with headroom [-2, -2] (exceeded); widening the remaining band to [5, 7] gives exposure [7, 9] and headroom [-1, 1] (uncertain).
- A known subtotal [9, 9] plus an unknown commitment already proves exceedance of capacity 8 while headroom stays null; an unknown proposal leaves exposure [7, 7] and headroom [1, 1] and marks only proposal completeness false.
- Separate pools never combine even with the same unit: an added November cash pool reads [1,500, 1,500] exposure against 4,000 cents, and a December time pool reads [1, 1] against eight hours, while dimension-mismatched rows are retained but block the reading.

## Related Works

See [BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md) for related publications.

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.25069690
- PDF SHA-256: Not recorded
- Pairing confidence: strong
- Last checked: 2026-12-11T21:11:00Z

## Prerequisites

- Familiarity with finite resources, interval arithmetic, burden attribution
- Background in Computational fundamentals
- Access to source repository: docxology/copper_line

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.25069690`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
