---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "daf-jev: Modular Decision Models, Orchestration, and Reproducible Evaluation"
description: "daf-jev 0.7.2 provides typed native decision clients, provider-neutral backends, pure composition, exact discrete graphical inference, independently labeled dataset preparation, frozen benchmark protocols, decimal cost accounting, and reproducible ma..."
tags: ["decision-models", "benchmarking", "typed-interfaces", "reproducibility", "bayesian-inference", "selective-prediction"]
domain: "Computational"
citation: "Daniel Ari Friedman (2026). *daf-jev: Modular Decision Models, Orchestration, and Reproducible Evaluation*. Zenodo."
doi: "10.5281/zenodo.22816187"
---

# daf-jev: Modular Decision Models, Orchestration, and Reproducible Evaluation

**Daniel Ari Friedman** (2026) · Computational

## Context

This work addresses topics in **Computational**: decision-models, benchmarking, typed-interfaces, reproducibility.

## Methods

Primary methods and techniques applied in this work:

- **daf-jev layered Python client for the System One endpoint** — Implements typed builders (noul, choice, score), sync/async clients with a pure retry policy, and a typed exception hierarchy over one HTTP endpoint.
- **Pure-function decision patterns and a concurrent batch Evaluator** — composite_score, confidence_gate, and route/pick turn typed answers into decisions locally; the Evaluator runs a fixed question set over many states without aborting on failures.
- **Live-API batching benchmark at batch widths 5, 10, and 20** — Compares one batched call against sequential single-question calls on the jev-latest model, recording wall time and token totals.
- **Self-consistency calibration benchmark (6 states × 5 repeats)** — Scores choice answers against the modal choice across repeats and noul answers by pairwise stability, computing ECE and Brier score without external ground truth.
- **No-mock test suite and hash-manifested documentation snapshot** — Unit tests drive the real transport against a local HTTP server; model claims are grounded in a 108-page hashed snapshot of the vendor documentation.

## Key Findings

Core contributions and results:

- Batching questions into one call gave wall-time speedups of 3.98, 8.77, and 18.55 across the configured batch widths.
- At the widest batch width the sequential strategy used 4.22 times the tokens of the batched call, so batching was both faster and cheaper.
- End-to-end decision pipelines had median wall times of 0.133 s (composite scoring) and 0.129 s (intent routing).
- Under a self-consistency proxy, the calibration benchmark reported ECE 0.0730 and Brier 0.0252; the author notes this shows consistency with proxy labels, not correctness about the world.
- The unit test suite reached 93.08 measured coverage.

Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`).

## Related Works

See [BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md) for related publications.

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.22816187
- PDF SHA-256: c5b3f5d21eee2a0b4ef7d44378eed85eb3e2af5a2c64888081ea9823bde4c7b6
- Pairing confidence: strong
- Last checked: 2026-10-12T18:48:29Z

## Prerequisites

- Familiarity with decision-models, benchmarking, typed-interfaces
- Background in Computational fundamentals
- Access to source repository: docxology/daf-jev

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.22816187`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
