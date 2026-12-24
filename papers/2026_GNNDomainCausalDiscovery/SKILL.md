---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "Experimental identification under incomplete compliance and confounding"
description: "Context. Experiments and causal-discovery campaigns often observe only a partial or noisy record of whether an intervention was delivered, while an observational contrast can be distorted by an unmeasured common cause. Two linked synthetic studies as..."
tags: ["generalized-notation-notation", "active-inference", "reproducibility", "simulation-studies"]
domain: "Active Inference"
citation: "Daniel Ari Friedman (2026). *Experimental identification under incomplete compliance and confounding*. Zenodo (preprint)."
doi: "10.5281/zenodo.25247922"
artifact_doi: "10.5281/zenodo.25581505"
---

# Experimental identification under incomplete compliance and confounding

**Daniel Ari Friedman** (2026) · Active Inference

## Context

This work addresses topics in **Active Inference**: Generalized Notation Notation, active inference, reproducibility, simulation studies.

## Methods

Primary methods and techniques applied in this work:

- **Compliance audit** — The model compares graph selection from intervention responses alone with selection that uses audit information to estimate whether each intervention was completed.
- **Randomized encouragement** — The author compares outcomes by treatment receipt with a ratio of assignment effects on outcomes and receipt. A cutoff governs how the ratio is handled when assignment barely changes receipt.
- **Paired replication** — The preregistered replication tested each comparison on 512 new pairs of simulated worlds. A follow-up comparison restored one factor to its original value on those same pairs.

## Key Findings

Core contributions and results:

- Under stress the audit increased estimated graph classification loss by 0.01758 (paired standard error 0.01691). A more accurate audit reversed the estimated direction.
- With weak encouragement and confounding, using assignment reduced squared effect error by 0.2514 (paired standard error 0.00306).
- The direct comparison by receipt performed better after outcome confounding was removed while encouragement stayed weak.

Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`).

## Related Works

See [BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md) for related publications.

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.25247922
- PDF SHA-256: 4055949b9b1dd025e3632420f163e0f08dc5f6c28082e0ebe13126dc2fa3087a
- Pairing confidence: strong
- Last checked: 2026-12-23T22:43:28Z
- Artifact DOI: 10.5281/zenodo.25581505

## Prerequisites

- Familiarity with Generalized Notation Notation, active inference, reproducibility
- Background in Active Inference fundamentals
- Access to source repository: ActiveInferenceInstitute/gnn-domain-causal-discovery

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.25247922`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
