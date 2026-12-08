---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "SEMWEFT: Semantic Embedding Maps With Explicit Fiber Terms"
description: "For the ambiguous word bank, a 2-coordinate chart of Qwen3-0.6B states at the word identified the authored sense of 16 of 16 held-out uses, while the decoder at a later answer cue chose the designated topic word for 9 of them. SEMWEFT (Semantic Embed..."
tags: ["interpretability", "language-models", "word-senses", "hidden-states", "kernel-density", "reproducibility", "research-software"]
domain: "Computational"
citation: "Daniel Ari Friedman (2026). *SEMWEFT: Semantic Embedding Maps With Explicit Fiber Terms*. Zenodo (preprint)."
doi: "10.5281/zenodo.24910333"
artifact_doi: "10.5281/zenodo.24910334"
---

# SEMWEFT: Semantic Embedding Maps With Explicit Fiber Terms

**Daniel Ari Friedman** (2026) · Computational

## Context

This work addresses topics in **Computational**: interpretability, language models, word senses, hidden states.

## Methods

Primary methods and techniques applied in this work:

- **Calibration-fitted coordinate charts with explicit fiber decomposition** — Projects contextual LLM hidden states onto 2D calibration charts while isolating the off-chart fiber contribution via exact terminal log-odds decomposition and raw-state donor edits.
- **Multi-noun density-peak robustness and crossed answer-vocabulary battery** — Evaluates held-out sense peaks and downstream decoder choices across 8,192 prompts per checkpoint (Qwen3-0.6B and SmolLM2-135M), 3,072 donor edits, and 10 matched decoder seeds.

## Key Findings

Core contributions and results:

- On bank, a 2D Qwen3-0.6B chart classified 16 of 16 held-out word uses by sense while the downstream decoder selected the topic word for only 9 of 16; on bat, an off-chart fiber contribution of -2.57 nats reversed a +0.21 nat chart preference to -2.36 nats.
- Across 8 nouns, 5 retained sense-matched projected density peaks in both checkpoints under every held-out format and clue omission; the intended token won 1,574 of 2,048 comparisons in Qwen and 1,331 in SmolLM2.
- In decoders trained from 10 fresh seeds at fixed loss weight, field-label training outperformed shuffled labels by +5.50 percentage points (+2.72 to +8.39 exact interval) on new grammar frames.

Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`).

## Related Works

See [BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md) for related publications.

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.24910333
- PDF SHA-256: 9e9d1db24d67ed2c6aecaef13b85d40d3e07404dbd5d68c2d3f8b60ead0ee7b0
- Pairing confidence: strong
- Last checked: 2026-12-07T22:00:00Z
- Artifact DOI: 10.5281/zenodo.24910334

## Prerequisites

- Familiarity with interpretability, language models, word senses
- Background in Computational fundamentals
- Access to source repository: docxology/SEMWEFT

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.24910333`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
