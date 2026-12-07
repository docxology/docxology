---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "Step-by-Step Active Inference: A modular course in Generalized Notation Notation"
description: "Step-by-Step Active Inference is a runnable course that follows Smith, Friston, and Whyte's 2022 tutorial on active inference (Journal of Mathematical Psychology 107, 102632). It starts with two hidden causes and one observation, then works through e..."
tags: ["active-inference", "free-energy-principle", "generalized-notation-notation", "partially-observable-markov-decision-process", "computational-psychiatry", "course", "reproducible-research", "spm12"]
domain: "Active Inference"
citation: "Daniel Ari Friedman (2026). *Step-by-Step Active Inference: A modular course in Generalized Notation Notation*. Zenodo."
doi: "10.5281/zenodo.24664984"
artifact_doi: "10.5281/zenodo.24664985"
---

# Step-by-Step Active Inference: A modular course in Generalized Notation Notation

**Daniel Ari Friedman** (2026) · Active Inference

## Context

This work addresses topics in **Active Inference**: active inference, free energy principle, Generalized Notation Notation, partially observable Markov decision process.

## Methods

Primary methods and techniques applied in this work:

- **GNN-validated progressive discrete active-inference modules** — Translates the Smith, Friston, and Whyte (2022) tutorial progression into normalized Generalized Notation Notation (GNN) models with JSON Lines step traces and dimension checks.
- **Pinned Octave SPM parity crosswalk and controlled parameter/model recovery** — Maps every course formula and trace back to the pinned SPM solver, compares fixed vs. free learning-rate evidence, and diagnoses identifiability via parameter and model recovery.

## Key Findings

Core contributions and results:

- On the reversal-learning demonstration history, freeing the learning-rate parameter improved mode log-likelihood (-13.65 vs. -13.75) while lowering approximate log evidence (-17.34 vs. -17.29).
- Scaling initial context prior concentrations 4x from (0.25, 0.25) to (1, 1) slowed trial-2 prior adaptation from 0.75 to 0.60 and changed hint counts from 24 to 26 under replayed RNG variates.
- Course modules cover static Bayesian inversion, two-step policy selection, Dirichlet learning, hierarchical auditory inference, and parametric empirical Bayes group averaging.

Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`).

## Related Works

See [BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md) for related publications.

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.24664984
- PDF SHA-256: b3e9aad7417685032a53aade7a50fbe362d5b9b8c291d7b41e2d2e156e708880
- Pairing confidence: strong
- Last checked: 2026-12-07T22:00:00Z
- Artifact DOI: 10.5281/zenodo.24664985

## Prerequisites

- Familiarity with active inference, free energy principle, Generalized Notation Notation
- Background in Active Inference fundamentals
- Access to source repository: ActiveInferenceInstitute/Step_By_Step_Active_Inference

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.24664984`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
