<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Generalized_Notation_Notation (GNN)

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.7803313-blue)](https://doi.org/10.5281/zenodo.7803313)

---

## Abstract

> A sensor reports a change in position. Did the object move, or did the sensor drift? A model that attributes both effects to one hidden variable can fit a reading while giving a misleading account of its cause. Sharing the model therefore requires a precise record of what changes over time, what the instrument measures and what the analyst conditions on. Generalized Notation Notation (GNN) expresses generative models in structured text. We describe a common state-space interpretation and work through two examples from the model library. A binary sensor illustrates how a likelihood and a prior determine the posterior by exact enumeration. A damped oscillator with correlated noise shows how temporal evolution can distinguish position from an unobserved sensor bias. We derive a shared Bayesian update, calculate its finite and Gaussian forms, and separate the assumptions needed for prediction, estimation and action. We then distinguish variational, expected and generalized free energy by the variables each functional takes as arguments. Three experiments extend the analysis beyond direct readings. We derive the posterior moments when a silent detector might have failed or measured a value below threshold. We then find the correlation at which two different instruments reveal more about the sign of a continuous state than two readings from the more accurate instrument. Finally, two forecasts that agree on the probability of the same reports lead to opposite choices between an ordinary sensor link and a reliable bypass. The implementation connects these specifications to diagrams, generated programs and run records. We examine 40 examples across 9 model families and distinguish the 12 registered renderers from the 12 targets with execution adapters. The examples supply independently checkable mathematical results. Claims about a particular implementation additionally require evidence of the model, algorithm and runtime used.

## Keywords

`active inference` · `generative models` · `cognitive modeling` · `notation system` · `reproducibility` · `computational neuroscience` · `bayesian inference` · `standards` · `gnn` · `python`

## Methods

- **Bayesian updating** — The paper derives how a binary sensor and a damped oscillator update beliefs about hidden states.
- **Model translation** — The parser converts each text specification into a common representation for export.
- **Sensor selection** — The analysis compares two readings from one instrument with a reading from each of two instruments. Each plan fixes both choices in advance.
- **Forecast comparison** — The author compares a continuous signal model with a simpler model that tracks only its sign.
- **Reproducibility checks** — The paper specifies which inputs, software versions and run records a reader needs to reproduce a result.

## Key Findings

- In the oscillator example, a second sample distinguishes initial states that yield the same first readings in the noiseless model. Noise leaves some uncertainty.
- In the detector example, silence after a scheduled measurement changes the estimate of the hidden state. Skipping the measurement leaves the estimate unchanged.
- For the two instruments in the example, taking one reading from each reveals more about the sign of the state once the noise correlation between repeated readings exceeds about 0.653.
- After an alarm followed by silence, the continuous model favors the reliable bypass. The sign model favors the ordinary link despite assigning the same probability to those reports.
- Support across the 12 registered simulation backends varies by model family. Registration alone cannot establish that a particular model ran.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/Generalized_Notation_Notation](https://github.com/ActiveInferenceInstitute/Generalized_Notation_Notation)
- GitHub release: [v2026.12.16](https://github.com/ActiveInferenceInstitute/Generalized_Notation_Notation/releases/tag/v2026.12.16)
- DOI: [10.5281/zenodo.7803313](https://doi.org/10.5281/zenodo.7803313)
- Artifact DOI: [10.5281/zenodo.25306355](https://doi.org/10.5281/zenodo.25306355)
- Zenodo record: [https://zenodo.org/records/25306355](https://zenodo.org/records/25306355)
- PDF: [GeneralizedNotationNotation_v2026.12.16.pdf](GeneralizedNotationNotation_v2026.12.16.pdf)
- PDF: [GeneralizedNotationNotation_v3.6.0.pdf](https://docxology.github.io/media/papers/2026_GeneralizedNotationNotationGNN/GeneralizedNotationNotation_v3.6.0.pdf)
- PDF SHA-256: 8bacfe3356e474b1969eabe6f2b389ba2c59a5a92be92ca82b178c5c7af434be

## Citation

> Daniel Ari Friedman (2026). *Generalized_Notation_Notation (GNN)*. Zenodo. DOI: 10.5281/zenodo.7803313. URL: https://doi.org/10.5281/zenodo.7803313.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Generated from `metadata.json`; edit the metadata source, then run `regenerate_docs.py --apply`._
