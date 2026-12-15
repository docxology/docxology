---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "Canonical neural networks perform active inference"
description: "Transcript of a three-session series of discussions of the paper \"Canonical neural networks perform active inference\" by Takuya Isomura, Hideaki Shimazaki & Karl J. Friston. https://www.nature.com/articles/s42003-021-02994-2 LS #051.0: Background and..."
tags: ["canonical-neural-networks", "variational-bayesian-inference", "active-inference", "complete-class-theorem", "partially-observable-markov-decision-process", "free-energy-principle"]
domain: "Active Inference"
citation: "Takuya Isomura, Daniel Friedman (2022). *Canonical neural networks perform active inference*. Zenodo."
doi: "10.5281/zenodo.7400525"
artifact_doi: "10.5281/zenodo.7400536"
---

# Canonical neural networks perform active inference

**Takuya Isomura, Daniel Friedman** (2022) · Active Inference

## Context

This work addresses topics in **Active Inference**: canonical neural networks, variational Bayesian inference, active inference, complete class theorem.

## Methods

Primary methods and techniques applied in this work:

- **Analytical reverse-engineering of canonical network cost functions** — Derives a class of biologically plausible cost functions for two-layer recurrent rate-coding networks under three assumptions about activity, plasticity and delayed modulation.
- **One-to-one correspondence between network cost and variational free energy** — Transforms variational free energy under a POMDP generative model into a form that matches the network cost function component by component.
- **Maze-task simulations of delayed-reward learning** — Runs canonical networks as agents in discrete mazes with action and learning phases, in which risk-dependent modulation updates policy synapses.
- **Bayesian estimation of implicit priors and network reconstruction** — Estimates threshold-encoded priors from simulated neural activity, then reconstructs the network to predict learning in previously unseen mazes.

## Key Findings

Core contributions and results:

- A class of canonical rate-coding networks with sigmoid activation is shown to perform variational Bayesian inference under a particular but generic generative model.
- Delayed modulation of Hebbian plasticity, accompanied by adaptive firing thresholds, is argued to be a sufficient neuronal substrate for Bayes-optimal inference and control.
- Maze-task simulations indicate that delayed modulation is essential for canonical networks to solve delayed-reward tasks.
- A cost function reconstructed from estimated implicit priors predicts subsequent learning in previously unexperienced mazes without observed neural activity or behaviour.

Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`).

## Related Works

- [2018_WoodliceAndMen](../2018_WoodliceAndMen/)
- [2020_BehaviorEngineering](../2020_BehaviorEngineering/)
- [2021_ModelingConflict](../2021_ModelingConflict/)

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.7400525
- PDF SHA-256: 950fa58d244027187f8c48efa8531f0d87213d7a536669440cec3d15fbee74d4
- Pairing confidence: unknown
- Last checked: 2026-05-30T18:56:24Z
- Artifact DOI: 10.5281/zenodo.7400536

## Prerequisites

- Familiarity with canonical neural networks, variational Bayesian inference, active inference
- Background in Active Inference fundamentals
- Access to source repository: N/A

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.7400525`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
