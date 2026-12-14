---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "The Iron Line: Comparing Recorded Recovery Exercises with Declared Targets"
description: "A reviewer of a recovery exercise needs to see which recorded outcomes meet the targets for a named disruption. Iron takes a scenario, the exercise records, and an explicit review date. Its Python command compares the declared procedure and environme..."
tags: ["documented-recovery", "scenario-bound-exercises", "recorded-target-comparisons", "restoration-time", "recovery-point-gap", "replayable-reports"]
domain: "Computational"
citation: "Daniel Ari Friedman (2026). *The Iron Line: Comparing Recorded Recovery Exercises with Declared Targets*. Zenodo."
doi: "10.5281/zenodo.25069692"
---

# The Iron Line: Comparing Recorded Recovery Exercises with Declared Targets

**Daniel Ari Friedman** (2026) · Computational

## Context

This work addresses topics in **Computational**: documented recovery, scenario-bound exercises, recorded target comparisons, restoration time.

## Methods

Primary methods and techniques applied in this work:

- **Deterministic Python evaluator (iron-line CLI) over strict typed** — Deterministic Python evaluator (iron-line CLI) over strict typed JSON scenario and exercise records: integer seconds, exact top-level keys, duplicate-field and non-finite rejection, and nullable measurements or targets that never become zero.
- **Canonical sorted-key JSON SHA-256 identity binds the full** — Canonical sorted-key JSON SHA-256 identity binds the full scenario (targets, required outcomes, procedure and environment digests, review window); applicability requires matching scenario, procedure and environment spellings.
- **Per-episode comparison of measured restoration time and recovery-point** — Per-episode comparison of measured restoration time and recovery-point gap against integer targets at an explicit review date, with signed deltas and independent miss, missing-material, aging and inapplicability precedence.
- **Complete JSON report plus lossless archive, explicit replay** — Complete JSON report plus lossless archive, explicit replay and a ten-field line.report-envelope/1.0; behavior tests cover boundary equality, aging, future dates, malformed intake and incomplete-episode round trips.

## Key Findings

Core contributions and results:

- In the synthetic teaching declaration, an earlier episode restoring in 2,400 s against a 1,800 s limit (+600 s) is a target miss, while a later 1,200 s restoration (-600 s) with a 600 s recovery-point gap (-300 s) is within declared targets.
- Precedence retains contrary evidence: an old episode with a failed manifest and a missing reference stays target-missed while carrying both aged and missing-material flags.
- Boundary tests treat measurements equal to their limits as within targets, an episode exactly at the 30-day window as within and 31 days as aged; future or identity-mismatched episodes are inapplicable but remain visible.
- Splitting a record into duration-only and gap-only episodes yields IRON_MATERIAL_MISSING in the transported report and cannot combine into a success, and a null measurement or target leaves that difference null.

## Related Works

See [BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md) for related publications.

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.25069692
- PDF SHA-256: Not recorded
- Pairing confidence: strong
- Last checked: 2026-12-11T21:11:00Z

## Prerequisites

- Familiarity with documented recovery, scenario-bound exercises, recorded target comparisons
- Background in Computational fundamentals
- Access to source repository: docxology/iron_line

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.25069692`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
