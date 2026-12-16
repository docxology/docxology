<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 What a reproducible experiment can establish about independent evidence

**Daniel Ari Friedman** (2026) · *Zenodo (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25247793-blue)](https://doi.org/10.5281/zenodo.25247793)

---

## Abstract

> The author models research histories in which two calculations can share an undisclosed input. Tracing recorded dependencies caught more errors than checking the final records alone, but concealed links still escaped detection. Across twenty studies in ten domains, the author also compared policies in matched simulations and found that equal scores often hid different recorded outputs.

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies`

## Methods

- **Research histories** — The simulator creates both independent calculations and cases where a calculation reuses an input or answer. The audit sees only the links that appear in the record.
- **Dependency audit** — The study compares checking agreement alone, verifying final records and tracing both calculations back to their inputs.
- **Registered replication** — Each study uses 512 new labels. Each label links two simulation settings and a diagnostic that restores one parameter under stress.

## Key Findings

- Tracing dependencies corrected 17 decisions compared with checking final records. A hidden dependency was involved in all 65 remaining errors.
- Six of forty simulation settings produced only ties. Recorded outputs differed in 2,340 of the 7,918 pairs with equal scores.
- Restoring one parameter changed the sign of the estimated advantage in four studies.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-research](https://github.com/ActiveInferenceInstitute/gnn-research)
- DOI: [10.5281/zenodo.25247793](https://doi.org/10.5281/zenodo.25247793)
- Artifact DOI: [10.5281/zenodo.25247794](https://doi.org/10.5281/zenodo.25247794)
- Zenodo record: [https://zenodo.org/records/25247794](https://zenodo.org/records/25247794)
- Verified local copy of the current edition: [gnn-research.pdf](gnn-research.pdf)
- Current PDF (Zenodo, version 2026.12.16): [gnn-research.pdf](https://zenodo.org/api/records/25247794/files/gnn-research.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: bc8c4245d51b24c1f331a2d90d6c27d42731fc3535caeec0362bb7e5eee5f63b

## Citation

> Daniel Ari Friedman (2026). *What a reproducible experiment can establish about independent evidence*. Zenodo (preprint). DOI: 10.5281/zenodo.25247793. URL: https://doi.org/10.5281/zenodo.25247793.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Generated from `metadata.json`; edit the metadata source, then run `regenerate_docs.py --apply`._
