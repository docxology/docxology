<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Recovering Classical Evolutionary Ecology from Generative Models: Selection, Drift, and Coarse-Graining under Active Inference

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24522521-blue)](https://doi.org/10.5281/zenodo.24522521)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026RecoveringClassicalEvolutionaryEcology242.html) · [2026 Review · 01:59:56](https://www.youtube.com/watch?v=az3BW3_ymPo&t=7196s)

## Abstract

> Background. Organisms adjust their behavior within a lifetime. Populations change across generations through who reproduces, what is transmitted, and which environments descendants meet. Active inference describes the first process as inference and action under a generative model. Classical evolutionary theory describes the second with laws for selection, drift, inheritance and growth. We ask when the descriptions agree, what each must specify before they can be compared, and which predictions survive when a model is read at a coarser scale.
>
> Methods. We build finite models in which agents infer hidden environmental states from cues and choose actions by expected free energy. A separate reproductive law turns realized actions and environmental states into descendants, so inference and reproduction are never assumed to be the same thing. Each model whose inference is reported is authored as a Generalized Notation Notation (GNN) file. Each classical law is then studied in a setting where it can be computed exactly: Price accounting, Wright–Fisher sampling, the Lande–Arnold response, Kelly–Cohen growth with cue-driven switching, state filtering with synaptic change, coarse-graining of Moran dynamics, ecological feedback through a shared resource, and classical transport with ordered measurements. The evidence across these 9 settings comes from analytical identities, machine-checked Lean proofs of selected results, exact enumeration and controlled simulation. A single comparison uses measured behavior: leaving rules fitted to public mouse patch-foraging records and scored on held-out sessions and held-out animals.
>
> Results. Selection by reproductive weight equals Bayesian conditioning when the weights are proportional to the likelihood of a stated observation, and the models show where the correspondence stops. Selection and transmission are separate terms, and selection on measured traits predicts an inherited response only under stated covariance and inheritance conditions. Sampling only the lineages that later fix changes the apparent early course of a neutral population, so the sampling event belongs in the model. Using a cue raises long-run growth in some fluctuating environments and lowers it in others, depending on cue reliability, environmental persistence and the cost of switching. Scoring policies by expected free energy and maximizing long-run growth are different criteria, and in the primary experiment the policy scored by expected free energy and the preference-only policy grew at different rates. Changing synaptic contacts changes prediction on held-out sequences, which separates slow structural change from fast state estimation. Coarse descriptions can fail. A thresholded Moran process loses forecast accuracy. In a cyclic example, aggregating across a full cycle recovers the forecast, while reconstructing the hidden state at every census does not. A coarse record can keep the probability of absorption while merging fixation with loss. Survey models that assign the same probability to every record can still disagree about the next census, so the record alone does not fix the forecast. When agents share a resource, cue use in a generation alters the resource and the composition that later generations inherit. A diagonal operator embedding recovers classical stochastic transport, and a classical stored bit with disturbance reproduces the order effects of the measurement protocol, so neither result indicates a nonclassical substrate. In the mouse records, the rule with the lowest held-out loss within animal was belief-state reward rate, and with a held-out animal it was belief-state reward rate.
>
> Implications for biology. The results state what an empirical study must specify before an inference model and an evolutionary model can be tested together: who enters each census, what is transmitted, what each observer can miss, and the interval at which the population is read. With these stated, models of behavior and classical models of population change make joint predictions that link cue histories and actions to offspring counts and environmental measurements across generations. Without them, a behavioral fit carries no information about inheritance or fitness, and agreement at a single scale does not transfer to another. The evidence is analytical and synthetic apart from the mouse comparison, which concerns those animals and that task and does not test inheritance, reproduction or fitness.
>
> Availability. The monograph, the code that generates every reported value, and the Lean target are archived at https://doi.org/10.5281/zenodo.24522522. The source repository is https://github.com/ActiveInferenceInstitute/FEP_Evolution.

## Keywords

`active inference` · `free energy principle` · `evolutionary ecology` · `Price equation` · `selection and drift` · `coarse-graining` · `renormalization` · `patch foraging` · `Generalized Notation Notation` · `Lean`

## Methods

- **Finite GNN active-inference agents paired with separate reproductive** — Authors agent inference models in Generalized Notation Notation (GNN) while evaluating reproductive output, transmission, and environmental updates separately across nine classical evolutionary ecology settings.
- **Multi-method verification across exact laws, Lean 4 proofs** — Combines exact enumeration, analytical identities, machine-checked Lean proofs, controlled simulations, and leaving-rule evaluation on public mouse patch-foraging sessions.

## Key Findings

- Reproductive-weight selection matches Bayesian conditioning only when weights are proportional to stated observation likelihoods; expected free energy and long-run growth optimization diverge in the primary experiment.
- Coarse-graining a cyclic Moran process across a full cycle recovers the forecast, whereas per-census state reconstruction and thresholded models lose accuracy.
- In empirical mouse patch-foraging comparisons, the belief-state reward rate rule achieved the lowest held-out loss both within animal and on held-out animals.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/FEP_Evolution](https://github.com/ActiveInferenceInstitute/FEP_Evolution)
- GitHub release: [v0.1.0](https://github.com/ActiveInferenceInstitute/FEP_Evolution/releases/tag/v0.1.0)
- DOI: [10.5281/zenodo.24522521](https://doi.org/10.5281/zenodo.24522521)
- Artifact DOI: [10.5281/zenodo.24522522](https://doi.org/10.5281/zenodo.24522522)
- Zenodo record: [https://zenodo.org/records/24522522](https://zenodo.org/records/24522522)
- Verified local copy of the current edition: [fep_evolution-0.1.0.pdf](https://docxology.github.io/media/papers/2026_EvolutionaryEcology/fep_evolution-0.1.0.pdf)
- Current PDF (Zenodo, version 0.1.0): [fep_evolution-0.1.0.pdf](https://zenodo.org/api/records/24522522/files/fep_evolution-0.1.0.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: f0ba39cf43565b5a48aa2bd3f4f1512389893bab9043a2805382e0d000d883e7

## Citation

> Daniel Ari Friedman (2026). *Recovering Classical Evolutionary Ecology from Generative Models: Selection, Drift, and Coarse-Graining under Active Inference*. Zenodo. DOI: 10.5281/zenodo.24522521. URL: https://doi.org/10.5281/zenodo.24522521.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
