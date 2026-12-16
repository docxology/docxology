---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "Stale diagnostics and dependency-aware maintenance of Lean proofs"
description: "One model replays missing-name diagnostics from Lean and asks whether a cached message applies to the current goal. A separate model compares checking immediate and indirect dependents after an edit. Scope checks improved repair scores under a limite..."
tags: ["generalized-notation-notation", "active-inference", "reproducibility", "simulation-studies"]
domain: "Active Inference"
citation: "Daniel Ari Friedman (2026). *Stale diagnostics and dependency-aware maintenance of Lean proofs*. Zenodo (preprint)."
doi: "10.5281/zenodo.25247850"
artifact_doi: "10.5281/zenodo.25247851"
---

# Stale diagnostics and dependency-aware maintenance of Lean proofs

**Daniel Ari Friedman** (2026) · Active Inference

## Context

This work addresses topics in **Active Inference**: Generalized Notation Notation, active inference, reproducibility, simulation studies.

## Methods

Primary methods and techniques applied in this work:

- **Diagnostic replay** — Two recorded name failures supply the candidate validity and historical diagnostics. The simulation varies checking costs, available repairs and the work budget.
- **Dependency tracking** — The simulated proof graph links each proof to earlier proofs. The study compares rechecking immediate dependents with following the dependencies through the graph.
- **Paired replication** — The preregistered replication tested each comparison on 512 new pairs of simulated worlds. A follow-up comparison restored one factor to its original value on those same pairs.

## Key Findings

Core contributions and results:

- Under stress, checking diagnostic scope gained 0.3668 audited repair units per task (paired standard error 0.01143).
- Following indirect dependencies saved 0.163 penalized cost units per proof under stress (paired standard error 0.01075).
- Restoring missing dependency links narrowed the advantage of checking indirect dependents.

Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`).

## Related Works

See [BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md) for related publications.

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.25247850
- PDF SHA-256: 256f59bd4395ce20a86959dc1d27323878f40e55832d6b78e379b6ab3be20b7d
- Pairing confidence: manually_reviewed
- Last checked: 2026-12-16T22:21:15Z
- Artifact DOI: 10.5281/zenodo.25247851

## Prerequisites

- Familiarity with Generalized Notation Notation, active inference, reproducibility
- Background in Active Inference fundamentals
- Access to source repository: ActiveInferenceInstitute/gnn-domain-proof-repair

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.25247850`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
