<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Stale diagnostics and dependency-aware maintenance of Lean proofs

**Daniel Ari Friedman** (2026) · *Zenodo (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25247850-blue)](https://doi.org/10.5281/zenodo.25247850)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026GNNDomainProofRepair274.html) · [2026 Review · 04:36:15](https://www.youtube.com/watch?v=az3BW3_ymPo&t=16575s)

## Abstract

> Context and question. A Lean proof maintainer can waste effort either by trying a repair suggested for a different goal environment or by rechecking declarations that an edit cannot affect. We ask whether diagnostic provenance and declared dependency structure can reduce that waste without weakening kernel verification.
>
> Approach and design. We study two separate synthetic decisions on a frozen packet of authored Lean 4 proof repairs. Study I compares cache-directed dispatch with scope-aware exclusion, bounded existence probing, and abstention under a fixed work budget; Study II compares direct with transitive invalidation in a synthetic acyclic dependency graph after revisions. Both studies pair policies on the same worlds, report Monte Carlo standard errors from within-label paired differences, and were evaluated through a preregistered replication with 512 fresh synthetic pairs per study, an independent 512-pair validation, and exploratory two-factor sensitivity grids.
>
> Findings. Under the stress setting, scoped diagnostic probes gained 0.3668 net audited repair units per task over cache-directed dispatch (paired SE 0.01143; 490 of 512 pairs favored the proposal). Transitive invalidation lowered recheck charge plus invalidity penalty by 0.163 per proof (paired SE 0.01075; 260 pairs favored the proposal, 231 tied, and 21 favored the comparator). Independent validation gave stress gains of 0.4178 (SE 0.01362) and 0.1959 (SE 0.01154). In the six-target fixture audit, the diagnostic policy repaired all 6/6 targets with 10 checks versus 14 for retrieval. Increasing the attempt budget narrowed the probe advantage, and restoring omitted dependency links reduced the transitive-invalidation advantage.
>
> Scope and outlook. Costs, interruptions, and revision breakage are modeled; the Lean packet is authored and the dependency graph is synthetic. These gains depend on the assigned costs of postponed work and invalid reuse, and they do not establish safe reuse on an existing library. A decisive next test is to replay real revision pairs against clean builds under matched toolchains and query budgets.
>
> This preprint reports controlled synthetic experiments. The supplementary sensitivity analyses reuse existing labels and are exploratory. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source repository: https://github.com/ActiveInferenceInstitute/gnn-domain-proof-repair · Release v2026.12.23 (https://github.com/ActiveInferenceInstitute/gnn-domain-proof-repair/releases/tag/v2026.12.23) · Zenodo record 25580379 (https://zenodo.org/records/25580379).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies`

## Methods

- **Diagnostic replay** — Two recorded name failures supply the candidate validity and historical diagnostics. The simulation varies checking costs, available repairs and the work budget.
- **Dependency tracking** — The simulated proof graph links each proof to earlier proofs. The study compares rechecking immediate dependents with following the dependencies through the graph.
- **Paired replication** — The preregistered replication tested each comparison on 512 new pairs of simulated worlds. A follow-up comparison restored one factor to its original value on those same pairs.

## Key Findings

- Under stress, checking diagnostic scope gained 0.3668 audited repair units per task (paired standard error 0.01143).
- Following indirect dependencies saved 0.163 penalized cost units per proof under stress (paired standard error 0.01075).
- Restoring missing dependency links narrowed the advantage of checking indirect dependents.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-proof-repair](https://github.com/ActiveInferenceInstitute/gnn-domain-proof-repair)
- GitHub release: [v2026.12.23](https://github.com/ActiveInferenceInstitute/gnn-domain-proof-repair/releases/tag/v2026.12.23)
- DOI: [10.5281/zenodo.25247850](https://doi.org/10.5281/zenodo.25247850)
- Artifact DOI: [10.5281/zenodo.25580379](https://doi.org/10.5281/zenodo.25580379)
- Zenodo record: [https://zenodo.org/records/25580379](https://zenodo.org/records/25580379)
- Verified local copy of the current edition: [gnn-domain-proof-repair-2026.12.23.pdf](gnn-domain-proof-repair-2026.12.23.pdf)
- Historical local PDF: [gnn-domain-proof-repair.pdf](https://raw.githubusercontent.com/docxology/docxology/main/papers/2026_GNNDomainProofRepair/gnn-domain-proof-repair.pdf)
- Current PDF (Zenodo, version 2026.12.23): [gnn-domain-proof-repair.pdf](https://zenodo.org/api/records/25580379/files/gnn-domain-proof-repair.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 735ece5fc0c974d8370434f5dd11d4169977d17bf27e182581bd323753936531

## Citation

> Daniel Ari Friedman (2026). *Stale diagnostics and dependency-aware maintenance of Lean proofs*. Zenodo (preprint). DOI: 10.5281/zenodo.25247850. URL: https://doi.org/10.5281/zenodo.25247850.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
