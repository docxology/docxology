---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "Frontier Studio"
description: "The architecture paper describes how Frontier Studio uses one simulation to support three views and a reveal mechanic. It documents the shared model, the presentation interfaces, and the consequences of using a single simulation across the browser ga..."
tags: ["browser-games", "simulation-architecture", "interactive-narrative"]
domain: "Computational"
citation: "Daniel Ari Friedman, Pru Mendez (2026). *Frontier Studio*. Zenodo (preprint)."
doi: "10.5281/zenodo.24690125"
artifact_doi: "10.5281/zenodo.24690126"
---

# Frontier Studio

**Daniel Ari Friedman, Pru Mendez** (2026) · Computational

## Context

This work addresses topics in **Computational**: browser games, simulation architecture, interactive narrative.

## Methods

Primary methods and techniques applied in this work:

- **Single-writer fixed-step simulation across three read-only camera views** — Separates all mutable game state into one fixed-step simulation while driving top-down, chase, and first-person views strictly as pure read functions of that state.
- **Unified reveal ramp and layer-enforced TypeScript architecture** — Maps per-tile exploration through one pure reveal contract into five appearance and sound parameters across 228 TypeScript files in 18 import-checked layers.

## Key Findings

Core contributions and results:

- Architecture contracts are stated as 49 explicit formal statements linked to enforcing source files, 12 diagrams, and a 17-check clean-export gate.
- Stored verification covers deterministic state-digest replays, 60 golden scenes, a >=1,000-state parity test, and byte-exact comparison against a slow reference renderer.
- Frame-budget measurements show all three views meet budget on fully explored scenes while exceeding budget on partly explored scenes.

Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`).

## Related Works

- [2026_FrontierHandbook](../2026_FrontierHandbook/)

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.24690125
- PDF SHA-256: 37a000ee1960c8e4ae255d03ebf00a2033a143d78043e5195505c49c1b50a46b
- Pairing confidence: strong
- Last checked: 2026-12-07T22:00:00Z
- Artifact DOI: 10.5281/zenodo.24690126

## Prerequisites

- Familiarity with browser games, simulation architecture, interactive narrative
- Background in Computational fundamentals
- Access to source repository: docxology/Frontier_Studio

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.24690125`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
