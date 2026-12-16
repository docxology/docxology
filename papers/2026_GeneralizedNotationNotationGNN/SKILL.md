---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "Generalized_Notation_Notation (GNN)"
description: "A sensor reports a change in position. Did the object move, or did the sensor drift? A model that attributes both effects to one hidden variable can fit a reading while giving a misleading account of its cause. Sharing the model therefore requires a ..."
tags: ["active-inference", "generative-models", "cognitive-modeling", "notation-system", "reproducibility", "computational-neuroscience", "bayesian-inference", "standards", "gnn", "python"]
domain: "Active Inference"
citation: "Daniel Ari Friedman (2026). *Generalized_Notation_Notation (GNN)*. Zenodo."
doi: "10.5281/zenodo.7803313"
artifact_doi: "10.5281/zenodo.25306355"
---

# Generalized_Notation_Notation (GNN)

**Daniel Ari Friedman** (2026) · Active Inference

## Context

This work addresses topics in **Active Inference**: active inference, generative models, cognitive modeling, notation system.

## Methods

Primary methods and techniques applied in this work:

- **Bayesian updating** — The paper derives how a binary sensor and a damped oscillator update beliefs about hidden states.
- **Model translation** — The parser converts each text specification into a common representation for export.
- **Sensor selection** — The analysis compares two readings from one instrument with a reading from each of two instruments. Each plan fixes both choices in advance.
- **Forecast comparison** — The author compares a continuous signal model with a simpler model that tracks only its sign.
- **Reproducibility checks** — The paper specifies which inputs, software versions and run records a reader needs to reproduce a result.

## Key Findings

Core contributions and results:

- In the oscillator example, a second sample distinguishes initial states that yield the same first readings in the noiseless model. Noise leaves some uncertainty.
- In the detector example, silence after a scheduled measurement changes the estimate of the hidden state. Skipping the measurement leaves the estimate unchanged.
- For the two instruments in the example, taking one reading from each reveals more about the sign of the state once the noise correlation between repeated readings exceeds about 0.653.
- After an alarm followed by silence, the continuous model favors the reliable bypass. The sign model favors the ordinary link despite assigning the same probability to those reports.
- Support across the 12 registered simulation backends varies by model family. Registration alone cannot establish that a particular model ran.

Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`).

## Related Works

- [2018_WoodliceAndMen](../2018_WoodliceAndMen/)
- [2020_BehaviorEngineering](../2020_BehaviorEngineering/)
- [2021_ModelingConflict](../2021_ModelingConflict/)

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.7803313
- PDF SHA-256: 8bacfe3356e474b1969eabe6f2b389ba2c59a5a92be92ca82b178c5c7af434be
- Pairing confidence: strong
- Last checked: 2026-12-16T22:18:19Z
- Artifact DOI: 10.5281/zenodo.25306355

## Prerequisites

- Familiarity with active inference, generative models, cognitive modeling
- Background in Active Inference fundamentals
- Access to source repository: ActiveInferenceInstitute/Generalized_Notation_Notation

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.7803313`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
