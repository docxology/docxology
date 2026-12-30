<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Thoughtseeds: A Hierarchical and Agentic Framework for Investigating Thought Dynamics in Meditative States

**Prakash Chandra Kavi, Gorka Zamora-López, Daniel Ari Friedman, Gustavo Patow** (2025) · *Entropy*

[![DOI](https://img.shields.io/badge/DOI-10.3390%2Fe27050459-blue)](https://doi.org/10.3390/e27050459)

---

[Publication page](https://danielarifriedman.com/works/Friedman2025ThoughtseedsHierarchicalAgenticFramework027.html)

## Abstract

> Thoughtseeds presents a hierarchical and agentic framework for investigating thought dynamics in meditative states. The framework models thoughts as self-organizing agents (thoughtseeds) that compete and cooperate within a cognitive landscape, using Active Inference to formalize the dynamics of attention, awareness, and thought emergence during meditation.

## Keywords

`Thoughtseeds` · `meditation` · `thought dynamics` · `hierarchical modeling` · `agentic framework` · `Active Inference` · `attention` · `mindfulness`

## Methods

- **Three-level agent-based model of focused-attention Vipassana meditation** — Levels are knowledge domains, a Thoughtseed Network of five competing thoughtseeds, and a meta-cognition layer regulating state transitions.
- **Novice and expert state-transition matrices drawn from prior** — Reference transition probabilities among four meditation states for experts and novices were derived from published focused-attention research.
- **Rule-based hybrid learning of attractor weight matrices** — Rule-based constraints optimize thoughtseed weights and interaction patterns, avoiding manual parameter tuning.
- **Granger causality extraction of thoughtseed interaction network** — Pairwise Granger tests (max lag five timesteps, chi-squared significance) define directional thoughtseed influences, then scaled and thresholded.
- **Modified Wilson-Cowan network dynamics with winner-takes-all dominance** — Competing thoughtseed populations are simulated with facilitatory/inhibitory connections and top-down meta-awareness; the most active thoughtseed dominates each timestep.

## Key Findings

- Four meditation states (breath_control, mind_wandering, meta_awareness, redirect_breath) emerge from thoughtseed interactions rather than being hard-coded.
- Simulated experts sustain control dominance of focused attention, whereas novices show more frequent, prolonged mind_wandering episodes.
- Learned weights show stronger breath_focus activation during breath_control in experts (0.98) than novices (0.78).
- In the interaction network, experts show strong facilitation from breath focus to self-reflection, absent in novices.
- The authors note the model is not a comprehensive theory of consciousness and needs validation against real neuroimaging or behavioral datasets.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- DOI: [10.3390/e27050459](https://doi.org/10.3390/e27050459)
- PDF: [2025_Thoughtseeds.pdf](https://docxology.github.io/media/papers/2025_Thoughtseeds/2025_Thoughtseeds.pdf)
- PDF SHA-256: Not recorded

## Citation

> Prakash Chandra Kavi, Gorka Zamora-López, Daniel Ari Friedman, Gustavo Patow (2025). *Thoughtseeds: A Hierarchical and Agentic Framework for Investigating Thought Dynamics in Meditative States*. Entropy. DOI: 10.3390/e27050459. URL: https://doi.org/10.3390/e27050459.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
