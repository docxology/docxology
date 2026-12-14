---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "Persistence-linkage model: code and results"
description: "Code and results for a minimal discrete Active Inference model comparing specified, learned, and persistence-linked preferences. Accompanies a manuscript in preparation by S. L. Macrine and D. A. Friedman. The README explains each file and how to rer..."
tags: ["active-inference", "free-energy", "artificial-life", "agency", "prior-preferences", "simulation", "persistence-linkage"]
domain: "Active Inference"
citation: "Sheila L. Macrine, Daniel A. Friedman (2026). *Persistence-linkage model: code and results*. Zenodo."
doi: "10.5281/zenodo.24688362"
artifact_doi: "10.5281/zenodo.24804450"
---

# Persistence-linkage model: code and results

**Sheila L. Macrine, Daniel A. Friedman** (2026) · Active Inference

## Context

This work addresses topics in **Active Inference**: Active Inference, Free Energy, Artificial Life, Agency.

## Methods

Primary methods and techniques applied in this work:

- **Minimal discrete Active Inference model implemented in NumPy** — Minimal discrete Active Inference model implemented in NumPy, with expected free energy independently cross-checked against inferactively-pymdp 1.0.5.
- **Three-site world (nest, neutral site, and repair site)** — Three-site world (nest, neutral site, and repair site) in which agents select policies over a fixed horizon; preferences are specified, computed from a six-step integrity forecast, learned from observations, or flat.
- **Controlled simulation grids** — Controlled simulation grids: a 99-cell main grid, a 63-cell relink grid, and a 140-cell robustness grid, with 500 lifetimes per base cell and 300 per robustness or extension cell; block and relink interventions occur at step 21.
- **Validation and reproducibility** — Validation and reproducibility: 12 regression tests, paired matched-control experiments, seeded tie-breaking, and a manifest recording environment, package versions, and SHA-256 digests.

## Key Findings

Core contributions and results:

- In the deposited main grid, persistence-linked preferences at kappa 1.0 with placement=boundary reached a mean lifetime of 96.982 steps (95.0% of runs reaching the 100-step horizon, n=500), versus 81.232 for specified and 71.614 for flat preferences.
- At the same kappa with placement=none, persistence-linked preferences reached a mean lifetime of 85.704 steps (76.8% full runs), versus 57.654 for specified preferences.
- The learned_int and learned_ext preference variants reached 92.942 and 87.620 mean steps in the boundary/full cell, between persistence-linked and specified performance.
- Version 1.1 makes integrity zero absorbing and uninformative to both senses, counts only agents alive at the block, and resolves blocked-site ties with a dedicated seeded stream; expected free energy is cross-checked against pymdp 1.0.5.

## Related Works

See [BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md) for related publications.

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.24688362
- PDF SHA-256: Not recorded
- Pairing confidence: unknown
- Last checked: 2026-12-08T17:50:00Z
- Artifact DOI: 10.5281/zenodo.24804450

## Prerequisites

- Familiarity with Active Inference, Free Energy, Artificial Life
- Background in Active Inference fundamentals
- Access to source repository: N/A

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.24688362`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
