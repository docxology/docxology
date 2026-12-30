<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Recognizing Mind Wandering: A Computational Phenomenology of Focused-Attention Meditation

**Prakash Chandra Kavi, Daniel Ari Friedman, Gustavo Patow** (2026) · *arXiv (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.48550%2FarXiv.2607.14833-blue)](https://doi.org/10.48550/arXiv.2607.14833)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026RecognizingMindWanderingComputational260.html) · [2026 Review · 00:59:28](https://www.youtube.com/watch?v=az3BW3_ymPo&t=3568s)

## Abstract

> This preprint models how attention can recover from mind wandering during focused-attention meditation. Its simulated architecture separates the experience of distraction, recognition of an attentional lapse, and return to the breath.

## Keywords

`Active Inference` · `focused-attention meditation` · `mind wandering` · `meta-awareness`

## Methods

- **Three-layer active-inference-inspired simulation architecture** — Combines a physiological generative process over seven large-scale brain networks, inference of thoughtseed contents, and a capacity-limited workspace with monitoring, detection, and a return policy.
- **Semi-Markov regimes and switching Ornstein–Uhlenbeck network dynamics** — Treats Breath Focus, Mind Wandering, Meta Awareness, and Redirect Attention as controlled explicit-duration regimes with Gamma dwell times and phenotype-specific transition tables, while seven network activations follow a switching multivariate OU process.
- **Switching Kalman filter for thoughtseed and regime inference** — L2 infers the regime belief and five thoughtseed activations from network activity with a switching Kalman filter and a learned linear decoder, passing corrected activations to the workspace.
- **Graded monitoring, discrete detection, and precision-weighted return policy** — A graded monitoring-clarity signal and lapse belief feed a detection rule with a departure-evidence flag; recognition then releases broadcast stabilization and weights a habit-versus-score return policy.

## Key Findings

- Same-distractor recognition overlapped briefly in both phenotypes, with medians under a second.
- Recognition during established mind wandering remained intermittent: the share of complete episodes with no recognition onset after the first 3 s was 0.59 (expert) and 0.44 (novice), and the 90th-percentile longest unrecognized stretch was 19.2 and 31.4 s.
- Recognition releases stabilization of the current regime and lets the Meta Awareness policy depart from the learned return habit.
- The model separates access to distracting content, monitoring of attention, and recognition of a lapse, showing that awareness of wandering can change its regulation without immediately ending it.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- DOI: [10.48550/arXiv.2607.14833](https://doi.org/10.48550/arXiv.2607.14833)
- PDF: [2026_RecognizingMindWandering.pdf](https://docxology.github.io/media/papers/2026_RecognizingMindWandering/2026_RecognizingMindWandering.pdf)
- PDF SHA-256: 106bb94ab4526723443aeda0ca1bc39f030e511d2f225658d36854cde92c059e

## Citation

> Prakash Chandra Kavi, Daniel Ari Friedman, Gustavo Patow (2026). *Recognizing Mind Wandering: A Computational Phenomenology of Focused-Attention Meditation*. arXiv (preprint). DOI: 10.48550/arXiv.2607.14833. URL: https://doi.org/10.48550/arXiv.2607.14833.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
