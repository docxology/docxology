<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🐜 Contact reliability and adaptive allocation in simulated ant colonies

**Daniel Ari Friedman** (2026) · *Zenodo (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25247914-blue)](https://doi.org/10.5281/zenodo.25247914)

---

## Abstract

> The author compares how workers allocate effort after removals and how they choose routes after an obstruction. In a replication with 512 new pairs of worlds per study, reliability weighting reduced allocation costs and route inspection reduced resource losses under stress. The value of inspection fell when old trails faded sooner.

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies`

## Methods

- **Worker allocation** — The model assigns contact marks to strong and weak channels. Workers can weight those marks equally or use the reliability of each channel.
- **Route inspection** — One policy follows the strongest trail. The other also uses noisy observations of current route conditions.
- **Paired replication** — The preregistered replication tested each comparison on 512 new pairs of simulated worlds. A follow-up comparison restored one factor to its original value on those same pairs.

## Key Findings

- Under stress, weighting contact marks by reliability saved 0.06072 task and movement cost units on average (paired standard error 0.00752).
- Inspection saved 0.5837 resource units per tick under stress (paired standard error 0.00095).
- Faster trail decay narrowed the advantage of inspection because obsolete information disappeared sooner.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-ants](https://github.com/ActiveInferenceInstitute/gnn-domain-ants)
- DOI: [10.5281/zenodo.25247914](https://doi.org/10.5281/zenodo.25247914)
- Artifact DOI: [10.5281/zenodo.25247915](https://doi.org/10.5281/zenodo.25247915)
- Zenodo record: [https://zenodo.org/records/25247915](https://zenodo.org/records/25247915)
- Verified local copy of the current edition: [gnn-domain-ants.pdf](gnn-domain-ants.pdf)
- Current PDF (Zenodo, version 2026.12.16): [gnn-domain-ants.pdf](https://zenodo.org/api/records/25247915/files/gnn-domain-ants.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: f8af887765fc54c76425c4db642835227ca6158252b6f23212dbdd2871bdce37

## Citation

> Daniel Ari Friedman (2026). *Contact reliability and adaptive allocation in simulated ant colonies*. Zenodo (preprint). DOI: 10.5281/zenodo.25247914. URL: https://doi.org/10.5281/zenodo.25247914.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Generated from `metadata.json`; edit the metadata source, then run `regenerate_docs.py --apply`._
