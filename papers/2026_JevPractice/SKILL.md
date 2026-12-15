---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "daf-jev: Modular Decision Models, Orchestration, and Reproducible Evaluation"
description: "daf-jev 0.7.2 provides typed native decision clients, provider-neutral backends, pure composition, exact discrete graphical inference, independently labeled dataset preparation, frozen benchmark protocols, decimal cost accounting, and reproducible ma..."
tags: ["decision-models", "benchmarking", "typed-interfaces", "reproducibility", "bayesian-inference", "selective-prediction"]
domain: "Computational"
citation: "Daniel Ari Friedman (2026). *daf-jev: Modular Decision Models, Orchestration, and Reproducible Evaluation*. Zenodo."
doi: "10.5281/zenodo.22816187"
artifact_doi: "10.5281/zenodo.23270982"
---

# daf-jev: Modular Decision Models, Orchestration, and Reproducible Evaluation

**Daniel Ari Friedman** (2026) · Computational

## Context

This work addresses topics in **Computational**: decision-models, benchmarking, typed-interfaces, reproducibility.

## Methods

Primary methods and techniques applied in this work:

- **Typed decision clients and provider adapters** — Combines typed clients and pure composition with adapters for local models, hosted endpoints, constrained generation, and supervised references.
- **Grouped evaluation and decision policies** — Supports grouped evaluation, policy selection on validation data, cost-aware cascade replay, and per-attempt accounting.
- **Live-API batching benchmark at batch widths 5, 10, and 20** — Compares one batched call against sequential single-question calls on the jev-latest model, recording wall time and token totals.
- **Self-consistency calibration benchmark (6 states × 5 repeats)** — Scores choice answers against the modal choice across repeats and noul answers by pairwise stability, computing ECE and Brier score without external ground truth.
- **Scoring against independent labels** — Distinguishes scores based on independent labels from the concentration of predictions and agreement across repeated responses.

## Key Findings

Core contributions and results:

- Batching questions into one call gave wall-time speedups of 3.98, 8.77, and 18.55 across the configured batch widths.
- At the widest batch width, sequential calls used 4.22 times as many tokens as the batched call. The ratio measures token use.
- End-to-end decision pipelines had median wall times of 0.133 s (composite scoring) and 0.129 s (intent routing).
- Against proxy labels, the choice benchmark reported an expected calibration error of 0.0730 and a Brier score of 0.0252.
- The paper reports software coverage of 92.95% for the retained verification inputs.

Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`).

## Related Works

See [BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md) for related publications.

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.22816187
- PDF SHA-256: c5b3f5d21eee2a0b4ef7d44378eed85eb3e2af5a2c64888081ea9823bde4c7b6
- Pairing confidence: strong
- Last checked: 2026-10-12T18:48:29Z
- Artifact DOI: 10.5281/zenodo.23270982

## Prerequisites

- Familiarity with decision-models, benchmarking, typed-interfaces
- Background in Computational fundamentals
- Access to source repository: docxology/daf-jev

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.22816187`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
