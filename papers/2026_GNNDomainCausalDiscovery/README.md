<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Experimental identification under incomplete compliance and confounding

**Daniel Ari Friedman** (2026) · *Zenodo (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25247922-blue)](https://doi.org/10.5281/zenodo.25247922)

---

## Abstract

> The first study asks whether a noisy audit helps distinguish a chain from a fork in a causal graph. The estimated effect changed direction as the audit became more accurate. The second study uses randomized encouragement to estimate the effect of receiving treatment. Under weak encouragement the advantage over a direct comparison by treatment receipt depended on confounding.

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies`

## Methods

- **Compliance audit** — The model compares graph selection from intervention responses alone with selection that uses audit information to estimate whether each intervention was completed.
- **Randomized encouragement** — The author compares outcomes by treatment receipt with a ratio of assignment effects on outcomes and receipt. A cutoff governs how the ratio is handled when assignment barely changes receipt.
- **Paired replication** — The preregistered replication tested each comparison on 512 new pairs of simulated worlds. A follow-up comparison restored one factor to its original value on those same pairs.

## Key Findings

- Under stress the audit increased estimated graph classification loss by 0.01758 (paired standard error 0.01691). A more accurate audit reversed the estimated direction.
- With weak encouragement and confounding, using assignment reduced squared effect error by 0.2514 (paired standard error 0.00306).
- The direct comparison by receipt performed better after outcome confounding was removed while encouragement stayed weak.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-causal-discovery](https://github.com/ActiveInferenceInstitute/gnn-domain-causal-discovery)
- DOI: [10.5281/zenodo.25247922](https://doi.org/10.5281/zenodo.25247922)
- Artifact DOI: [10.5281/zenodo.25247923](https://doi.org/10.5281/zenodo.25247923)
- Zenodo record: [https://zenodo.org/records/25247923](https://zenodo.org/records/25247923)
- Verified local copy of the current edition: [gnn-domain-causal-discovery.pdf](gnn-domain-causal-discovery.pdf)
- Current PDF (Zenodo, version 2026.12.16): [gnn-domain-causal-discovery.pdf](https://zenodo.org/api/records/25247923/files/gnn-domain-causal-discovery.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: c0767b4f9baa2b052904e3a3ec0c8151b79fdff059e6168a232e7b3b7dae88a7

## Citation

> Daniel Ari Friedman (2026). *Experimental identification under incomplete compliance and confounding*. Zenodo (preprint). DOI: 10.5281/zenodo.25247922. URL: https://doi.org/10.5281/zenodo.25247922.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Generated from `metadata.json`; edit the metadata source, then run `regenerate_docs.py --apply`._
