<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Persistence-linkage model: code and results

**Sheila L. Macrine, Daniel A. Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24688362-blue)](https://doi.org/10.5281/zenodo.24688362)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026PersistenceLinkageModel253.html) · [2026 Review · 04:39:48](https://www.youtube.com/watch?v=az3BW3_ymPo&t=16788s)

## Abstract

> Code and results for a minimal discrete Active Inference model comparing specified, learned, and persistence-linked preferences. Accompanies a manuscript in preparation by S. L. Macrine and D. A. Friedman. The README explains each file and how to rerun every result. Version 1.1 corrects and extends version 1.0 after an independent audit of the code. Integrity zero is now absorbing in the agent's learned model. The block test counts only agents alive at the block, and ties in choosing the blocked site are settled reproducibly. All senses are uninformative at integrity zero. Matched control experiments have been added for the block and relink tests. Expected free energy is checked against pymdp 1.0.5, and the package includes 12 regression tests. Version 1.0 is kept for reference.

## Keywords

`Active Inference` · `Free Energy` · `Artificial Life` · `Agency` · `Prior Preferences` · `Simulation` · `persistence linkage`

## Methods

- **Minimal discrete Active Inference model implemented in NumPy** — Minimal discrete Active Inference model implemented in NumPy, with expected free energy independently cross-checked against inferactively-pymdp 1.0.5.
- **Three-site world (nest, neutral site, and repair site)** — Three-site world (nest, neutral site, and repair site) in which agents select policies over a fixed horizon; preferences are specified, computed from a six-step integrity forecast, learned from observations, or flat.
- **Controlled simulation grids** — Controlled simulation grids: a 99-cell main grid, a 63-cell relink grid, and a 140-cell robustness grid, with 500 lifetimes per base cell and 300 per robustness or extension cell; block and relink interventions occur at step 21.
- **Validation and reproducibility** — Validation and reproducibility: 12 regression tests, paired matched-control experiments, seeded tie-breaking, and a manifest recording environment, package versions, and SHA-256 digests.

## Key Findings

- In the deposited main grid, persistence-linked preferences at kappa 1.0 with placement=boundary reached a mean lifetime of 96.982 steps (95.0% of runs reaching the 100-step horizon, n=500), versus 81.232 for specified and 71.614 for flat preferences.
- At the same kappa with placement=none, persistence-linked preferences reached a mean lifetime of 85.704 steps (76.8% full runs), versus 57.654 for specified preferences.
- The learned_int and learned_ext preference variants reached 92.942 and 87.620 mean steps in the boundary/full cell, between persistence-linked and specified performance.
- Version 1.1 makes integrity zero absorbing and uninformative to both senses, counts only agents alive at the block, and resolves blocked-site ties with a dedicated seeded stream; expected free energy is cross-checked against pymdp 1.0.5.

## Artifacts

- DOI: [10.5281/zenodo.24688362](https://doi.org/10.5281/zenodo.24688362)
- Artifact DOI: [10.5281/zenodo.24804450](https://doi.org/10.5281/zenodo.24804450)
- Zenodo record: [https://zenodo.org/records/24804450](https://zenodo.org/records/24804450)
- PDF SHA-256: [See Zenodo record](https://zenodo.org/records/24804450)

## Citation

> Sheila L. Macrine, Daniel A. Friedman (2026). *Persistence-linkage model: code and results*. Zenodo. DOI: 10.5281/zenodo.24688362. URL: https://doi.org/10.5281/zenodo.24688362.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
