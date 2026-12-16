<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 FourCast — Recovering from an uncertain cut in OBS Studio

**Daniel Ari Friedman** (2026) · *Zenodo (working paper)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25259002-blue)](https://doi.org/10.5281/zenodo.25259002)

---

## Abstract

> The author tested three recovery policies with a simulated video switcher. A request could return HTTP 503 before or after a cut. In six recovery trials, a client that checked both scenes reached the intended scene with one transition under either fault. A competing cue could change the next scene, so the decision also depended on preserving the original goal. Across nine example schedules, 108 of 126 paper starts reused the preceding scene role. Confirming the scene alone could therefore miss a change in the document on screen. The paper proposes a separate study of human operators.

## Keywords

`OBS Studio` · `live production` · `human-computer interaction` · `video switching` · `fault injection` · `interruption recovery`

## Methods

- **Simulated switching** — Three deterministic experiments exercised the HTTP bridge against a simulated video switcher.
- **Paired fault and recovery tests** — Each trial injected a fault during the first action and requested state after removing it.
- **Recovery criteria** — A successful recovery required both the intended final scene and a single transition.
- **Competing cues** — A second simulated operator changed Preview immediately before or after the recovery read.

## Key Findings

- HTTP 503 occurred after a failed dispatch with zero cuts and after a failed refresh with one completed cut.
- In the paired recovery trials, checking both scenes first reached the target with one transition under either fault.
- When a competing cue preceded the read, checking Program alone allowed the wrong scene to go live in the simulation. The additional Preview check prevented that cut and left the goal unresolved.
- Across nine example schedules, 108 of 126 paper starts reused the previous scene role.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [docxology/fourcast](https://github.com/docxology/fourcast)
- DOI: [10.5281/zenodo.25259002](https://doi.org/10.5281/zenodo.25259002)
- Artifact DOI: [10.5281/zenodo.25259003](https://doi.org/10.5281/zenodo.25259003)
- Zenodo record: [https://zenodo.org/records/25259003](https://zenodo.org/records/25259003)
- Historical local PDF: [FourCast.pdf](https://docxology.github.io/media/papers/2026_FourCast/FourCast.pdf)
- Current PDF (Zenodo, version 0.6.0): [FourCast.pdf](https://zenodo.org/api/records/25259003/files/FourCast.pdf/content)
- Local PDFs remain preserved historical archives.
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 3d224b46b95b024c7306eecbaf6dae4c750626bce9b37206c5895604918c4d2c

## Citation

> Daniel Ari Friedman (2026). *FourCast — Recovering from an uncertain cut in OBS Studio*. Zenodo (working paper). DOI: 10.5281/zenodo.25259002. URL: https://doi.org/10.5281/zenodo.25259002.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Generated from `metadata.json`; edit the metadata source, then run `regenerate_docs.py --apply`._
