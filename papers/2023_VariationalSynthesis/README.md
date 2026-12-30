<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 A variational synthesis of evolutionary and developmental dynamics

**Karl Friston, Daniel A. Friedman, Axel Constant, V. Bleu Knight, Chris Fields, Thomas Parr, John O. Campbell** (2023) · *Entropy*

[![DOI](https://img.shields.io/badge/DOI-10.3390%2Fe25070964-blue)](https://doi.org/10.3390/e25070964)

---

[Publication page](https://danielarifriedman.com/works/Friedman2023VariationalSynthesisEvolutionaryDevelopmental048.html)

## Abstract

> This paper introduces a variational formulation of natural selection, paying special atten-
> tion to the nature of ‘things’ and the way that different ‘kinds’ of ‘things’ are individuated from —
> and influence—each other. We use the Bayesian mechanics of particular partitions to understand
> how slow phylogenetic processes constrain —and are constrained by —fast, phenotypic processes.
> The main result is a formulation of adaptive fitness as a path integral of phenotypic fitness. Paths of
> least action, at the phenotypic and phylogenetic scales, can then be read as inference and learning
> processes, respectively. In this view, a phenotype actively infers the state of its econiche under a
> generative model, whose parameters are learned via natural (Bayesian model) selection. The ensu-
> ing variational synthesis features some unexpected aspects. Perhaps the most notable is that it is not
> possible to describe or model a population of conspecifics per se. Rather, it is necessary to consider
> populations of distinct natural kinds that influence each other. This paper is limited to a description
> of the mathematical apparatus and accompanying ideas. Subsequent work will use these methods
> for simulations and numerical analyses —and identify points of contact with related mathematical
> formulations of evolution.

## Keywords

`variational synthesis` · `natural selection` · `Free Energy Principle` · `Bayesian mechanics` · `path integral` · `evo-devo` · `adaptive fitness` · `particular partition`

## Methods

- **Bayesian mechanics of particular partitions (free energy principle)** — Particular partitions are used to analyze how slow phylogenetic processes constrain and are constrained by fast phenotypic processes.
- **Two coupled random dynamical systems linked by a renormalization group** — Phylogenetic and phenotypic processes are modeled as two random dynamical systems coupled via renormalization-group reduction and grouping operators.
- **Variational recipe: Bayesian filtering plus stochastic gradient descent** — A four-step protocol samples particles, finds least-action paths by generalized Bayesian filtering, scores the free-energy path integral, and updates parameters.
- **Numerical simulation of synaptic selection in a single neuron** — A single dendrite with 20 synapses over five segments was simulated over 64 cycles, with synapses eliminated via Bayesian model reduction on synaptic precision.

## Key Findings

- The main result is a formulation of adaptive fitness as a path integral of phenotypic fitness, with least-action paths read as inference (phenotypic) and learning (phylogenetic).
- The synthesis implies that a population of conspecifics cannot be modeled per se; one must consider populations of distinct natural kinds that influence each other.
- Genotype and phenotype fitness are both selected through minimization of the same free energy functional (Bayesian model evidence).
- In the synaptic-selection simulation, free energy progressively decreased at the slow timescale as synapses enabling the cell to predict its inputs were selected.
- The authors caution that the account is limited to mathematical apparatus, is not a process theory, and did not examine when the variational fitness lemma holds.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- DOI: [10.3390/e25070964](https://doi.org/10.3390/e25070964)
- PDF: [2023_VariationalSynthesis.pdf](https://docxology.github.io/media/papers/2023_VariationalSynthesis/2023_VariationalSynthesis.pdf)
- PDF SHA-256: Not recorded

## Citation

> Karl Friston, Daniel A. Friedman, Axel Constant, V. Bleu Knight, Chris Fields, Thomas Parr, John O. Campbell (2023). *A variational synthesis of evolutionary and developmental dynamics*. Entropy. DOI: 10.3390/e25070964. URL: https://doi.org/10.3390/e25070964.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
