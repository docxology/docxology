<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Independent checks for generative models under changing observation laws

**Daniel Ari Friedman** (2026) · *Zenodo (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25247819-blue)](https://doi.org/10.5281/zenodo.25247819)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026GNNBenchmarks267.html) · [2026 Review · 04:27:25](https://www.youtube.com/watch?v=az3BW3_ymPo&t=16045s)

## Abstract

> Numerical receipts can be checked for arithmetic, but an evaluator that sees only recorded outcomes may accept a score computed from an impossible action. We ask what independent recalculation, paired replay and explicit observation models can establish about copied evidence and passive filtering across twenty synthetic GNN studies. In ten frozen controls, an independent implementation matched all 37 declared metrics within an absolute tolerance of 10−1210^{-12} (maximum deviation 4.257×10−134.257\times10^{-13}) and rejected nine deliberately altered receipts. Across twenty prospective studies (512 labels per phase; 20,480 mechanism-and-stress pairs), an independent audit reconstructed gains, tie counts and posterior summaries and identified 7,918 score ties, including 2,340 ties whose recorded outputs still differed; six of forty settings tied on every label, leaving the probability of winning conditional on a decisive outcome unmeasured. On 1,001-point copy-probability grids for three frozen decision cases, the entropy and log-loss calculations agreed to 2.78×10−162.78\times10^{-16} nats, and copy-blind choices disagreed with the true optimum on 401, 928 and 0 grid points. At frozen settings, the choice and belief penalties reached 0.006644 and 0.128521 nats in swarm choice and 0.076238 and 0.043951 nats in replication. A copy flag added 0.031315, 0.022410 and 0.010791 nats per repeat, changing the preferred action on 13, 5 and 0 of 101 copy probabilities; a 10% flag error preserved repeat in swarm choice while a 25% error favored fresh. In a held-out transport test with 128 worlds, the reader calibrated to the source flag incurred 0.04717 nats per decision more loss than the flag-blind reader (SE 0.01829; better in 66 worlds, worse in 62), reversing a small exact source advantage. Across seven passive filters, information about the earlier state was no larger than information about the current state (largest gap 0.176181 nats in transit). All results concern synthetic finite models and shared simulator assumptions; they do not establish field validity, producer execution or peer review. Each check isolates a failure mode that can be tested next in an adjudicated archive.
>
> This preprint reports controlled synthetic experiments. The supplementary sensitivity analyses reuse existing labels and are exploratory. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source repository: https://github.com/ActiveInferenceInstitute/gnn-benchmarks · Release v2026.12.23 (https://github.com/ActiveInferenceInstitute/gnn-benchmarks/releases/tag/v2026.12.23) · Zenodo record 25580284 (https://zenodo.org/records/25580284).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies`

## Methods

- **Score reconstruction** — The checker recomputes each paired gain before rounding and tests whether records belong to the correct study, appear in the right order and retain the expected observations.
- **Report provenance** — Four readers use the same two reports but differ in how they model copying and whether they trust the label that marks a copy.
- **Sensitivity to omissions** — An exploratory analysis ranks contributions to a lead and finds how few selected pairs could erase it.

## Key Findings

- Of 20,480 paired comparisons, 7,918 had equal scores. Recorded outputs differed in 2,340 of those ties.
- When flag reliability changed, using the original calibration increased average log loss by 0.04717 nats per decision relative to ignoring the flag (standard error 0.01829).
- In the exploratory analysis, selected omissions could erase 47 of 50 strict leads while leaving at least one pair. In the other three comparisons every pair favored the same policy.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-benchmarks](https://github.com/ActiveInferenceInstitute/gnn-benchmarks)
- GitHub release: [v2026.12.23](https://github.com/ActiveInferenceInstitute/gnn-benchmarks/releases/tag/v2026.12.23)
- DOI: [10.5281/zenodo.25247819](https://doi.org/10.5281/zenodo.25247819)
- Artifact DOI: [10.5281/zenodo.25580284](https://doi.org/10.5281/zenodo.25580284)
- Zenodo record: [https://zenodo.org/records/25580284](https://zenodo.org/records/25580284)
- Verified local copy of the current edition: [gnn-benchmarks-2026.12.23.pdf](gnn-benchmarks-2026.12.23.pdf)
- Historical local PDF: [gnn-benchmarks.pdf](https://raw.githubusercontent.com/docxology/docxology/main/papers/2026_GNNBenchmarks/gnn-benchmarks.pdf)
- Current PDF (Zenodo, version 2026.12.23): [gnn-benchmarks.pdf](https://zenodo.org/api/records/25580284/files/gnn-benchmarks.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 80bd73dca9c99fc71ecdf8c269adb53dd5a36cef6ac072ad748a52abaa66c7f0

## Citation

> Daniel Ari Friedman (2026). *Independent checks for generative models under changing observation laws*. Zenodo (preprint). DOI: 10.5281/zenodo.25247819. URL: https://doi.org/10.5281/zenodo.25247819.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
