<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Canonical neural networks perform active inference

**Takuya Isomura, Daniel Friedman** (2022) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.7400525-blue)](https://doi.org/10.5281/zenodo.7400525)

---

[Publication page](https://danielarifriedman.com/works/Friedman2022CanonicalNeuralNetworksPerform140.html)

## Abstract

> Transcript of a three-session series of discussions of the paper "Canonical neural networks perform active inference" by Takuya Isomura, Hideaki Shimazaki &amp; Karl J. Friston. https://www.nature.com/articles/s42003-021-02994-2 LS #051.0: Background and context. https://www.youtube.com/watch?v=ZASG-rtkXDk LS #051.1: First participatory group discussion. https://www.youtube.com/watch?v=IM_NlUzyq8M LS #051.2: Second participatory group discussion. …

## Keywords

`canonical neural networks` · `variational Bayesian inference` · `active inference` · `complete class theorem` · `partially observable Markov decision process` · `free energy principle`

## Methods

- **Analytical reverse-engineering of canonical network cost functions** — Derives a class of biologically plausible cost functions for two-layer recurrent rate-coding networks under three assumptions about activity, plasticity and delayed modulation.
- **One-to-one correspondence between network cost and variational free energy** — Transforms variational free energy under a POMDP generative model into a form that matches the network cost function component by component.
- **Maze-task simulations of delayed-reward learning** — Runs canonical networks as agents in discrete mazes with action and learning phases, in which risk-dependent modulation updates policy synapses.
- **Bayesian estimation of implicit priors and network reconstruction** — Estimates threshold-encoded priors from simulated neural activity, then reconstructs the network to predict learning in previously unseen mazes.

## Key Findings

- A class of canonical rate-coding networks with sigmoid activation is shown to perform variational Bayesian inference under a particular but generic generative model.
- Delayed modulation of Hebbian plasticity, accompanied by adaptive firing thresholds, is argued to be a sufficient neuronal substrate for Bayes-optimal inference and control.
- Maze-task simulations indicate that delayed modulation is essential for canonical networks to solve delayed-reward tasks.
- A cost function reconstructed from estimated implicit priors predicts subsequent learning in previously unexperienced mazes without observed neural activity or behavior.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- DOI: [10.5281/zenodo.7400525](https://doi.org/10.5281/zenodo.7400525)
- Artifact DOI: [10.5281/zenodo.7400536](https://doi.org/10.5281/zenodo.7400536)
- Zenodo record: [https://zenodo.org/records/7400536](https://zenodo.org/records/7400536)
- PDF: [2022_CanonicalNeuralNetworks.pdf](https://docxology.github.io/media/papers/2022_CanonicalNeuralNetworks/2022_CanonicalNeuralNetworks.pdf)
- PDF SHA-256: 950fa58d244027187f8c48efa8531f0d87213d7a536669440cec3d15fbee74d4

## Citation

> Takuya Isomura, Daniel Friedman (2022). *Canonical neural networks perform active inference*. Zenodo. DOI: 10.5281/zenodo.7400525. URL: https://doi.org/10.5281/zenodo.7400525.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
