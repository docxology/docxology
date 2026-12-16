<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Stale diagnostics and dependency-aware maintenance of Lean proofs

**Daniel Ari Friedman** (2026) · *Zenodo (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25247850-blue)](https://doi.org/10.5281/zenodo.25247850)

---

## Abstract

> One model replays missing-name diagnostics from Lean and asks whether a cached message applies to the current goal. A separate model compares checking immediate and indirect dependents after an edit. Scope checks improved repair scores under a limited budget. Following indirect dependencies reduced the combined cost of rechecking proofs and keeping invalid results.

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
- DOI: [10.5281/zenodo.25247850](https://doi.org/10.5281/zenodo.25247850)
- Artifact DOI: [10.5281/zenodo.25247851](https://doi.org/10.5281/zenodo.25247851)
- Zenodo record: [https://zenodo.org/records/25247851](https://zenodo.org/records/25247851)
- Verified local copy of the current edition: [gnn-domain-proof-repair.pdf](gnn-domain-proof-repair.pdf)
- Current PDF (Zenodo, version 2026.12.16): [gnn-domain-proof-repair.pdf](https://zenodo.org/api/records/25247851/files/gnn-domain-proof-repair.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 256f59bd4395ce20a86959dc1d27323878f40e55832d6b78e379b6ab3be20b7d

## Citation

> Daniel Ari Friedman (2026). *Stale diagnostics and dependency-aware maintenance of Lean proofs*. Zenodo (preprint). DOI: 10.5281/zenodo.25247850. URL: https://doi.org/10.5281/zenodo.25247850.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Generated from `metadata.json`; edit the metadata source, then run `regenerate_docs.py --apply`._
