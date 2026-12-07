---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "Chess as Generative Models"
description: "Orthodox chess is a deterministic, perfect-information game. A fixed Markov opponent policy yields a single-agent decision process. A hidden opponent type, a noisy board reading, and an unseen piece in Kriegspiel introduce distinct inference problems..."
tags: ["active-inference", "chess", "generalized-notation-notation", "kriegspiel", "epistemic-foraging", "markov-decision-process"]
domain: "Active Inference"
citation: "Daniel Ari Friedman (2026). *Chess as Generative Models*. Zenodo (preprint)."
doi: "10.5281/zenodo.24837995"
artifact_doi: "10.5281/zenodo.24837996"
---

# Chess as Generative Models

**Daniel Ari Friedman** (2026) · Active Inference

## Context

This work addresses topics in **Active Inference**: active inference, chess, Generalized Notation Notation, Kriegspiel.

## Methods

Primary methods and techniques applied in this work:

- **Twelve-family GNN chess hierarchy with digest-pinned rules oracle** — Specifies Hexapawn, tablebase endgames (KPK/KRK/KQK), noisy perception, Kriegspiel, and full-board opponent-type models in Generalized Notation Notation backed by a digest-pinned rules oracle.
- **Differential rule verification, objective ablations, and closed-pool ratings** — Audits 74,843 plies against the rules oracle, ablates KL risk vs. expected cost, and evaluates epistemic probing, metareasoning, and search cost in closed-pool matches.

## Key Findings

Core contributions and results:

- Differential checks recorded 0 mismatches across 74,843 plies and 20 perft suites, while exact KPK, KRK, and KQK planners matched tablebase outcomes (2,000/2,000 KPK agreements).
- In restricted Kriegspiel KRK endgames, adding epistemic information gain yielded 19 vs. 2 mates out of 30 against a seeded uniform defender.
- In the closed pool, search depth spanned 382 internal Elo (99% of between-cell variance), with selective metareasoning reaching 1,052 Elo vs. 932 at fixed horizon two.

Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`).

## Related Works

See [BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md) for related publications.

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.24837995
- PDF SHA-256: d2174cccac78b2080853ba9a13c9063505b206d4be99bb2e4003018b7216755e
- Pairing confidence: strong
- Last checked: 2026-12-07T22:00:00Z
- Artifact DOI: 10.5281/zenodo.24837996

## Prerequisites

- Familiarity with active inference, chess, Generalized Notation Notation
- Background in Active Inference fundamentals
- Access to source repository: ActiveInferenceInstitute/Active_Chessference

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.24837995`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
