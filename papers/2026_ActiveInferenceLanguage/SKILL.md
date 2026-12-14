---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "Active Inference Language Model: A Fully Explicit Discrete Language System and a Gate-Audit Method"
description: "Language offers a testbed for cognitive models that connect uncertain perception, structured representations and goal-directed action. AILM (Active Inference Language Model) explores this connection through explicit discrete generative models impleme..."
tags: ["active-inference", "generalized-notation-notation", "gnn", "pymdp", "discrete-state-space", "language-model", "computational-linguistics", "hidden-markov-model", "gate-audit", "reproducibility"]
domain: "Computational"
citation: "Daniel Ari Friedman (2026). *Active Inference Language Model: A Fully Explicit Discrete Language System and a Gate-Audit Method*. Zenodo."
doi: "10.5281/zenodo.22409418"
---

# Active Inference Language Model: A Fully Explicit Discrete Language System and a Gate-Audit Method

**Daniel Ari Friedman** (2026) · Computational

## Context

This work addresses topics in **Computational**: active inference, Generalized Notation Notation, GNN, pymdp.

## Methods

Primary methods and techniques applied in this work:

- **Six-level discrete Active Inference generative model in GNN and pymdp** — Specifies explicit discrete probability, preference, habit, and policy-precision tensors in Generalized Notation Notation (GNN) executed via pymdp across letter, phoneme, word, case-role, clause, and document-position levels without neural embeddings or transformers.
- **Gate-audit verification with trivial baselines, comparators, and broken controls** — Evaluates thresholds against uniform/unigram rungs, typed comparators, and broken variants, and checks pymdp inference against a closed-form NumPy Markov oracle across a bounded held-out subset.

## Key Findings

Core contributions and results:

- On the frozen 22-document UD English-GUM evaluation subset, the connected runtime shows lower integrated loss than disabling the named inter-level channels while holding the train-fitted observation encoder fixed.
- Decoder equivalence passes with zero disagreements across the checked 13,224 of 42,820 held-out positions, while full-stream closed-vocabulary word loss stays infinite due to out-of-vocabulary tokens receiving zero probability.
- At the clause level, the case-only ablation fails its bigram-order gate over punctuation-typed sentences, illustrating that named linguistic state labels do not self-validate without controlled ablation.

Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`).

## Related Works

See [BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md) for related publications.

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.22409418
- PDF SHA-256: Not recorded
- Pairing confidence: strong
- Last checked: 2026-11-01T01:04:10Z

## Prerequisites

- Familiarity with active inference, Generalized Notation Notation, GNN
- Background in Computational fundamentals
- Access to source repository: ActiveInferenceInstitute/active_inference_language_model

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.22409418`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
