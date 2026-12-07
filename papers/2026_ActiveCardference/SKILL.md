---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "Active Inference at the Card Table"
description: "A move in a card game can change what a player earns, learns, and reveals. Cardference records replayable transitions and supplies the acting seat with the observations and actions permitted by the rules. Executable models in Generalized Notation Not..."
tags: ["active-inference", "card-games", "generalized-notation-notation", "bayesian-inference", "kuhn-poker", "game-replay"]
domain: "Active Inference"
citation: "Daniel Ari Friedman (2026). *Active Inference at the Card Table*. Zenodo (preprint)."
doi: "10.5281/zenodo.24837981"
artifact_doi: "10.5281/zenodo.24837982"
---

# Active Inference at the Card Table

**Daniel Ari Friedman** (2026) · Active Inference

## Context

This work addresses topics in **Active Inference**: active inference, card games, Generalized Notation Notation, Bayesian inference.

## Methods

Primary methods and techniques applied in this work:

- **Replayable seat-level card engine linked to GNN encoders** — Separates hidden card deals from per-seat legal observations and actions in a deterministic replay engine wired to executable Generalized Notation Notation models.
- **Matched-deal cross-game evaluation and independent decision verification** — Independently verifies 423 decisions across 15 game/seat configurations and contrasts fixed/learned GNN policies against deterministic, stochastic, random, and neural baselines.

## Key Findings

Core contributions and results:

- Independent numerical verification reproduced beliefs and policy scores across 423 decisions in 15 game and seat configurations.
- In Five-card Draw, fixed GNN earned 64.1% of available score directly against the neural policy even though the roster-wide fitted rating assigned that pairing 44.0%.
- Across 11,520 training and 50,816 held-out episodes, joint likelihood/transition learning had positive mean contrasts in 7 configurations (pointwise intervals included zero in 14 of 15).

Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`).

## Related Works

See [BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md) for related publications.

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.24837981
- PDF SHA-256: c815b934055f5e3ac1f2e980f431149da0faa4c57063dddec31362981a9fa737
- Pairing confidence: strong
- Last checked: 2026-12-07T22:00:00Z
- Artifact DOI: 10.5281/zenodo.24837982

## Prerequisites

- Familiarity with active inference, card games, Generalized Notation Notation
- Background in Active Inference fundamentals
- Access to source repository: ActiveInferenceInstitute/Active_Cardference

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.24837981`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
