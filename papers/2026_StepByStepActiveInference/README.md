<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Step-by-Step Active Inference: A modular course in Generalized Notation Notation

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24664984-blue)](https://doi.org/10.5281/zenodo.24664984)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026StepByStepActiveInference243.html) · [2026 Review · 01:16:40](https://www.youtube.com/watch?v=az3BW3_ymPo&t=4600s)

## Abstract

> Step-by-Step Active Inference is a runnable course that follows Smith, Friston, and Whyte's 2022 tutorial on active inference (Journal of Mathematical Psychology 107, 102632). It starts with two hidden causes and one observation, then works through explore–exploit decisions, learning, hierarchical auditory inference, and behavioral model fitting. Every model is written in Generalized Notation Notation (GNN), and the manuscript links each calculation to its model inputs and inference traces.
>
> The record holds the PDF edition and the complete course bundle: the HTML edition, GNN models, figures, tables, inference traces, summaries, and the reference outputs used to check the Python implementation against the pinned SPM12 solver in GNU Octave.
>
> License. The course text, models, figures, tables, traces, and summaries are licensed under CC BY-NC-SA 4.0. The software in the bundle is licensed under GPL-2.0-or-later. The source tutorial is published under CC BY-NC-ND 4.0 and remains its authors' work; these licenses cover the course's own text, models, and figures, not the article or the authors' scripts.
>
> Source. The repository that builds this edition is https://github.com/ActiveInferenceInstitute/Step_By_Step_Active_Inference; release v1.0.0 carries the same PDF and bundle as this record.

## Keywords

`active inference` · `free energy principle` · `Generalized Notation Notation` · `partially observable Markov decision process` · `computational psychiatry` · `course` · `reproducible research` · `SPM12`

## Methods

- **GNN-validated progressive discrete active-inference modules** — Translates the Smith, Friston, and Whyte (2022) tutorial progression into normalized Generalized Notation Notation (GNN) models with JSON Lines step traces and dimension checks.
- **Pinned Octave SPM parity crosswalk and controlled parameter/model** — Maps every course formula and trace back to the pinned SPM solver, compares fixed vs. free learning-rate evidence, and diagnoses identifiability via parameter and model recovery.

## Key Findings

- On the reversal-learning demonstration history, freeing the learning-rate parameter improved mode log-likelihood (-13.65 vs. -13.75) while lowering approximate log evidence (-17.34 vs. -17.29).
- Scaling initial context prior concentrations 4x from (0.25, 0.25) to (1, 1) slowed trial-2 prior adaptation from 0.75 to 0.60 and changed hint counts from 24 to 26 under replayed RNG variates.
- Course modules cover static Bayesian inversion, two-step policy selection, Dirichlet learning, hierarchical auditory inference, and parametric empirical Bayes group averaging.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/Step_By_Step_Active_Inference](https://github.com/ActiveInferenceInstitute/Step_By_Step_Active_Inference)
- GitHub release: [v1.0.0](https://github.com/ActiveInferenceInstitute/Step_By_Step_Active_Inference/releases/tag/v1.0.0)
- DOI: [10.5281/zenodo.24664984](https://doi.org/10.5281/zenodo.24664984)
- Artifact DOI: [10.5281/zenodo.24664985](https://doi.org/10.5281/zenodo.24664985)
- Zenodo record: [https://zenodo.org/records/24664985](https://zenodo.org/records/24664985)
- Verified local copy of the current edition: [step-by-step-active-inference.pdf](https://docxology.github.io/media/papers/2026_StepByStepActiveInference/step-by-step-active-inference.pdf)
- Current PDF (Zenodo, version 1.0.0): [step-by-step-active-inference.pdf](https://zenodo.org/api/records/24664985/files/step-by-step-active-inference.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: b3e9aad7417685032a53aade7a50fbe362d5b9b8c291d7b41e2d2e156e708880

## Citation

> Daniel Ari Friedman (2026). *Step-by-Step Active Inference: A modular course in Generalized Notation Notation*. Zenodo. DOI: 10.5281/zenodo.24664984. URL: https://doi.org/10.5281/zenodo.24664984.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
