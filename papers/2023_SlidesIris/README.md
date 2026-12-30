<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Slides for Iris

**Daniel Ari Friedman** (2023) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.7838652-blue)](https://doi.org/10.5281/zenodo.7838652)

---

[Publication page](https://danielarifriedman.com/works/Friedman2023SlidesIris139.html)

## Abstract

> Eight-page conceptual slide deck comparing GPT token prediction against an Active Inference generative model (A, B, C, D, E, G, and policy terms). The slides propose adding temporal hidden-state dynamics via transition matrix B and modeling speaker-differentiated attention using a nested renormalization-group formulation from Friston, Friedman et al. (2023), closing with next steps for GNN specification, visualizations, and action selection.

## Keywords

`Active Inference` · `generative models` · `large language models` · `renormalization group` · `Generalized Notation Notation`

## Methods

- **Active Inference generative model drawn as a Bayesian graph** — The slides open with a labeled graph of the A, B, C, D, E, G and policy terms of an Active Inference generative model as the reference frame.
- **Mapping GPT onto a minimal prior/state/observation model** — A reduced D-s-o model is used to describe what GPT does: prior as training set and parameters, latent semantic state, and word strings as observations.
- **Perceptual-inference extension with a transition matrix B** — Temporal dynamics are added via the perceptual inference part of Active Inference, with hidden states changing over time and no action selection.
- **Renormalization-group model of nested attention (Friston et al. 2023)** — A figure from Friston, Friedman et al. 2023 is reused to sketch how speakers, groups and sets of groups could be modeled as nested attention.

## Key Findings

- The slides identify that in the GPT framing the latent semantic state is not separated by speaker, so speakers are admixed and cannot be weighted or attended to differentially.
- Reusing a renormalization-group figure from Friston, Friedman et al. 2023, the slides sketch speaker attention as a portfolio (regime) of nested attentions at all levels.
- Listed next steps are adding visualizations/dashboards, specifying the model in GNN toward implementation, and adding an action component.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- DOI: [10.5281/zenodo.7838652](https://doi.org/10.5281/zenodo.7838652)
- Artifact DOI: [10.5281/zenodo.7838653](https://doi.org/10.5281/zenodo.7838653)
- Zenodo record: [https://zenodo.org/records/7838653](https://zenodo.org/records/7838653)
- PDF: [Slides for Iris April 17 2023.pdf](https://docxology.github.io/media/papers/2023_SlidesIris/Slides%20for%20Iris%20April%2017%202023.pdf)
- PDF SHA-256: [See Zenodo record](https://zenodo.org/records/7838653)

## Citation

> Daniel Ari Friedman (2023). *Slides for Iris*. Zenodo. DOI: 10.5281/zenodo.7838652. URL: https://doi.org/10.5281/zenodo.7838652.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
