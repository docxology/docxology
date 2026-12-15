---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "Recognizing Mind Wandering: A Computational Phenomenology of Focused-Attention Meditation"
description: "This preprint models how attention can recover from mind wandering during focused-attention meditation. Its simulated architecture separates the experience of distraction, recognition of an attentional lapse, and return to the breath."
tags: ["active-inference", "focused-attention-meditation", "mind-wandering", "meta-awareness"]
domain: "Active Inference"
citation: "Prakash Chandra Kavi, Daniel Ari Friedman, Gustavo Patow (2026). *Recognizing Mind Wandering: A Computational Phenomenology of Focused-Attention Meditation*. arXiv (preprint)."
doi: "10.48550/arXiv.2607.14833"
---

# Recognizing Mind Wandering: A Computational Phenomenology of Focused-Attention Meditation

**Prakash Chandra Kavi, Daniel Ari Friedman, Gustavo Patow** (2026) · Active Inference

## Context

This work addresses topics in **Active Inference**: Active Inference, focused-attention meditation, mind wandering, meta-awareness.

## Methods

Primary methods and techniques applied in this work:

- **Three-layer active-inference-inspired simulation architecture** — Combines a physiological generative process over seven large-scale brain networks, inference of thoughtseed contents, and a capacity-limited workspace with monitoring, detection, and a return policy.
- **Semi-Markov regimes and switching Ornstein–Uhlenbeck network dynamics** — Treats Breath Focus, Mind Wandering, Meta Awareness, and Redirect Attention as controlled explicit-duration regimes with Gamma dwell times and phenotype-specific transition tables, while seven network activations follow a switching multivariate OU process.
- **Switching Kalman filter for thoughtseed and regime inference** — L2 infers the regime belief and five thoughtseed activations from network activity with a switching Kalman filter and a learned linear decoder, passing corrected activations to the workspace.
- **Graded monitoring, discrete detection, and precision-weighted return policy** — A graded monitoring-clarity signal and lapse belief feed a detection rule with a departure-evidence flag; recognition then releases broadcast stabilization and weights a habit-versus-score return policy.

## Key Findings

Core contributions and results:

- Same-distractor recognition overlapped briefly in both phenotypes, with medians under a second.
- Recognition during established mind wandering remained intermittent: the share of complete episodes with no recognition onset after the first 3 s was 0.59 (expert) and 0.44 (novice), and the 90th-percentile longest unrecognized stretch was 19.2 and 31.4 s.
- Recognition releases stabilization of the current regime and lets the Meta Awareness policy depart from the learned return habit.
- The model separates access to distracting content, monitoring of attention, and recognition of a lapse, showing that awareness of wandering can change its regulation without immediately ending it.

Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`).

## Related Works

- [2026_FocusedAttentionMeditation](../2026_FocusedAttentionMeditation/)
- [2025_Thoughtseeds](../2025_Thoughtseeds/)

## Validation

Verification points for this work:

- Canonical DOI: 10.48550/arXiv.2607.14833
- PDF SHA-256: 106bb94ab4526723443aeda0ca1bc39f030e511d2f225658d36854cde92c059e
- Pairing confidence: unknown
- Last checked: 2026-12-12T00:00:00Z

## Prerequisites

- Familiarity with Active Inference, focused-attention meditation, mind wandering
- Background in Active Inference fundamentals
- Access to source repository: N/A

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.48550/arXiv.2607.14833`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
