---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "Timing and tonal inference in changing musical ensembles"
description: "The first model compares beat forecasts that measure the age of a report from when it was sent or when it arrived. The second compares long and short memories for pitches after an unannounced key change. Accounting for transmission delay reduced timi..."
tags: ["generalized-notation-notation", "active-inference", "reproducibility", "simulation-studies"]
domain: "Active Inference"
citation: "Daniel Ari Friedman (2026). *Timing and tonal inference in changing musical ensembles*. Zenodo (preprint)."
doi: "10.5281/zenodo.25247866"
artifact_doi: "10.5281/zenodo.25247867"
---

# Timing and tonal inference in changing musical ensembles

**Daniel Ari Friedman** (2026) · Active Inference

## Context

This work addresses topics in **Active Inference**: Generalized Notation Notation, active inference, reproducibility, simulation studies.

## Methods

Primary methods and techniques applied in this work:

- **Cue timing** — Both forecasts use only delivered reports. They differ in whether the age of a cue is measured in beats since emission or since delivery.
- **Key identification** — The author compares cumulative pitch evidence with a rule that discounts earlier chords when estimating the current major key.
- **Paired replication** — The preregistered replication tested each comparison on 512 new pairs of simulated worlds. A follow-up comparison restored one factor to its original value on those same pairs.

## Key Findings

Core contributions and results:

- Under stress, measuring cue age from emission reduced beat period error by 0.7376 milliseconds (paired standard error 0.02539).
- Discounting older pitch evidence reduced the fraction of incorrect key assignments by 0.1003 under stress (paired standard error 0.008685).
- Cleaner pitch observations nearly doubled the advantage of discounting older evidence.

Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`).

## Related Works

See [BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md) for related publications.

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.25247866
- PDF SHA-256: 4821b7720c2c4c06060951c33a78966d24757e3416df9c3c7a9b3d12dccd4487
- Pairing confidence: manually_reviewed
- Last checked: 2026-12-16T22:20:56Z
- Artifact DOI: 10.5281/zenodo.25247867

## Prerequisites

- Familiarity with Generalized Notation Notation, active inference, reproducibility
- Background in Active Inference fundamentals
- Access to source repository: ActiveInferenceInstitute/gnn-domain-music

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.25247866`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
