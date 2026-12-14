---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "The Violet Line: A Consent Ledger of Affected Parties"
description: "Violet Line checks whether a dated project dossier documents its declared affected parties, their recorded statements, and the uses under review. A reviewer submits a bounded JSON project file and a review day. The software applies a versioned rule r..."
tags: ["consent", "affected-parties", "research-ethics", "governance"]
domain: "Active Inference"
citation: "Daniel Ari Friedman (2026). *The Violet Line: A Consent Ledger of Affected Parties*. Zenodo."
doi: "10.5281/zenodo.22833487"
---

# The Violet Line: A Consent Ledger of Affected Parties

**Daniel Ari Friedman** (2026) · Active Inference

## Context

This work addresses topics in **Active Inference**: consent, affected parties, research ethics, governance.

## Methods

Primary methods and techniques applied in this work:

- **Per-project consent ledger with four recorded states** — Defines a ledger of (party, state, scope, date) records where absence of consent is represented only by an explicit UNRECORDED state.
- **Staged, fail-closed intake with set-aside codes** — Intake dispositions every submitted record as KEPT or one of four set-aside codes with a preserving note, never dropping or inventing states.
- **Tag-matched rule registry producing three verdicts** — Versioned consent rules are matched to projects by declared tags and scored against the kept ledger to yield ACCOUNTED, UNACCOUNTED, or OUT_OF_SCOPE.
- **Formal definitions and propositions bound to tests** — States the instrument's behaviour as definitions and propositions (non-permission, fail-closed, declines persist, scope travels) linked to a claim-ledger test.
- **Worked example reviews** — Illustrates behaviour with a community interview study, a fully set-aside submission, and an out-of-scope project.

## Key Findings

Core contributions and results:

- In the worked interview example, one UNRECORDED moderator entry causes the review to return UNACCOUNTED, with absence recorded rather than inferred.
- Empty, fully set-aside, or unscorable inputs return UNACCOUNTED with a note rather than raising an exception or a fabricated value.
- No verdict, including ACCOUNTED, grants or implies permission; it describes ledger coverage only.
- The author notes the instrument cannot verify that a recorded state was given honestly, freely, or recently, and that ACCOUNTED is coverage, not safety.

Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`).

## Related Works

See [BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md) for related publications.

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.22833487
- PDF SHA-256: Not recorded
- Pairing confidence: strong
- Last checked: 2026-12-11T21:11:00Z

## Prerequisites

- Familiarity with consent, affected parties, research ethics
- Background in Active Inference fundamentals
- Access to source repository: docxology/violet_line_public

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.22833487`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
