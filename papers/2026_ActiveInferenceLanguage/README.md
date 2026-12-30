<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Active Inference Language Model: A Fully Explicit Discrete Language System and a Gate-Audit Method

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.22409418-blue)](https://doi.org/10.5281/zenodo.22409418)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026ActiveInferenceLanguageModel231.html) · [2026 Review · 01:35:44](https://www.youtube.com/watch?v=az3BW3_ymPo&t=5744s)

## Abstract

> Language offers a testbed for cognitive models that connect uncertain perception,
> structured representations and goal-directed action. AILM (Active Inference
> Language Model) explores this connection through explicit discrete generative
> models implemented in pymdp. Its six linguistic levels
> represent letters, phonemes, words, case roles, sentence types and document
> position. Conditional probabilities, preferences, habits and policy precision
> have declared meanings and inspectable parameter sources.
>
> AILM provides a bounded alternative to learned embedding representations for
> studying specified linguistic mechanisms, and a potential complement to the
> broader predictive capabilities of large language models. Its generative core
> uses no transformer, neural network or learned embedding. Generalized Notation
> Notation (GNN) specifies the models; pymdp executes their inference and, only
> on the generation path, selects policies under expected free energy. A connected runtime exchanges conditional messages and supports
> next-word policy selection. This composition does not establish a globally
> exact posterior, and the letter generator's expected-free-energy rule reduces
> to a preference-weighted softmax over the habit. These explicit mechanisms are
> candidates for cognitive investigation, not evidence of human-like understanding.
>
> On a locally frozen Georgetown University Multilayer (GUM) corpus population,
> the connected comparison indicates
> lower integrated loss than disabling the named channels while retaining
> the same train-fitted observation encoder. This result concerns normalized
> letters and token spaces; full-stream closed-vocabulary word loss remains
> infinite because out-of-vocabulary tokens receive zero word probability. The comparison is local evidence for a fixed
> composition, not external replication or unrestricted language competence.
>
> Separate component and intervention studies show that linguistic messages can
> help or harm a receiver; different insertion sites constrain their attribution.
> The accompanying gate-audit method compares thresholds with trivial baselines,
> typed comparators and deliberately broken variants, and binds numerical results
> to recorded runs through a claims ledger. Historical gates were largely repaired
> after construction, and held-back findings retain their stated task and
> uncertainty limits. The contribution is an inspectable platform for testing
> linguistic inference mechanisms together with an audit method that makes their
> failures visible. External neural models serve as supplemental reference probes;
> integration with them remains a proposal.

## Keywords

`active inference` · `Generalized Notation Notation` · `GNN` · `pymdp` · `discrete state space` · `language model` · `computational linguistics` · `hidden Markov model` · `gate audit` · `reproducibility`

## Methods

- **Six-level discrete Active Inference generative model in GNN and pymdp** — Specifies explicit discrete probability, preference, habit, and policy-precision tensors in Generalized Notation Notation (GNN) executed via pymdp across letter, phoneme, word, case-role, clause, and document-position levels without neural embeddings or transformers.
- **Gate-audit verification with trivial baselines, comparators, and broken** — Evaluates thresholds against uniform/unigram rungs, typed comparators, and broken variants, and checks pymdp inference against a closed-form NumPy Markov oracle across a bounded held-out subset.

## Key Findings

- On the frozen 22-document UD English-GUM evaluation subset, the connected runtime shows lower integrated loss than disabling the named inter-level channels while holding the train-fitted observation encoder fixed.
- Decoder equivalence passes with zero disagreements across the checked 13,224 of 42,820 held-out positions, while full-stream closed-vocabulary word loss stays infinite due to out-of-vocabulary tokens receiving zero probability.
- At the clause level, the case-only ablation fails its bigram-order gate over punctuation-typed sentences, illustrating that named linguistic state labels do not self-validate without controlled ablation.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/active_inference_language_model](https://github.com/ActiveInferenceInstitute/active_inference_language_model)
- GitHub release: [v1.0.0](https://github.com/ActiveInferenceInstitute/active_inference_language_model/releases/tag/v1.0.0)
- DOI: [10.5281/zenodo.22409418](https://doi.org/10.5281/zenodo.22409418)
- Zenodo record: [https://zenodo.org/records/22409418](https://zenodo.org/records/22409418)
- PDF: [Active_Inference_Language_Model_1.0.0.pdf](https://docxology.github.io/media/papers/2026_ActiveInferenceLanguage/Active_Inference_Language_Model_1.0.0.pdf)
- PDF SHA-256: [See Zenodo record](https://zenodo.org/records/22409418)

## Citation

> Daniel Ari Friedman (2026). *Active Inference Language Model: A Fully Explicit Discrete Language System and a Gate-Audit Method*. Zenodo. DOI: 10.5281/zenodo.22409418. URL: https://doi.org/10.5281/zenodo.22409418.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
