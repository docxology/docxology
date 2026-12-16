---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "Independent checks for generative models under changing observation laws"
description: "The benchmark recalculates paired scores and checks whether equal scores hide different recorded outputs. In a separate experiment, a flag tells the reader whether the second of two reports might copy the first. When flag errors and missing reports c..."
tags: ["generalized-notation-notation", "active-inference", "reproducibility", "simulation-studies"]
domain: "Active Inference"
citation: "Daniel Ari Friedman (2026). *Independent checks for generative models under changing observation laws*. Zenodo (preprint)."
doi: "10.5281/zenodo.25247819"
artifact_doi: "10.5281/zenodo.25247820"
---

# Independent checks for generative models under changing observation laws

**Daniel Ari Friedman** (2026) · Active Inference

## Context

This work addresses topics in **Active Inference**: Generalized Notation Notation, active inference, reproducibility, simulation studies.

## Methods

Primary methods and techniques applied in this work:

- **Score reconstruction** — The checker recomputes each paired gain before rounding and tests whether records belong to the correct study, appear in the right order and retain the expected observations.
- **Report provenance** — Four readers use the same two reports but differ in how they model copying and whether they trust the label that marks a copy.
- **Sensitivity to omissions** — An exploratory analysis ranks contributions to a lead and finds how few selected pairs could erase it.

## Key Findings

Core contributions and results:

- Of 20,480 paired comparisons, 7,918 had equal scores. Recorded outputs differed in 2,340 of those ties.
- When flag reliability changed, using the original calibration increased average log loss by 0.04717 nats per decision relative to ignoring the flag (standard error 0.01829).
- In the exploratory analysis, selected omissions could erase 47 of 50 strict leads while leaving at least one pair. In the other three comparisons every pair favored the same policy.

Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`).

## Related Works

See [BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md) for related publications.

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.25247819
- PDF SHA-256: e27de5c9adc787ab4a8fedd57ef547515d2df232ca5860a680f60c27e9cde4bf
- Pairing confidence: manually_reviewed
- Last checked: 2026-12-16T22:19:08Z
- Artifact DOI: 10.5281/zenodo.25247820

## Prerequisites

- Familiarity with Generalized Notation Notation, active inference, reproducibility
- Background in Active Inference fundamentals
- Access to source repository: ActiveInferenceInstitute/gnn-benchmarks

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.25247819`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
