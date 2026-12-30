<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Con-cat-enate: emulation of Cat Hippocampus

**Andrew Djuwidja, Daniel Friedman** (2025) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.13626536-blue)](https://doi.org/10.5281/zenodo.13626536)

---

[Publication page](https://danielarifriedman.com/works/Friedman2025ConCatEnateEmulation129.html)

## Abstract

> Updated added a number of pages at the start (from page 2) that describes the entire system and whats missing apologies for not giving this overview of what would happen given those missing parts and the purpose of demo0.01 which substitute those parts to see whether the break down of the 10 miliscond to (longer period) with each handwritten sim, does stack chems as mentioned; and thus imply correct behavior some of the documents mentioning demo 0.01 and its motivation wasnt included (mentioned in the catpilot) therefore might cause confusion (ontop of also not really mentioning what would each of the missing part cause,) much apologies part 1 and part 2 updated of the emulated cat goes along with these documents: pilot: https://zenodo.org/records/14737043 beacons: https://zenodo.org/records/14737060 bevcyc …

## Keywords

`cat hippocampus emulation` · `behavioral CYC drivers` · `chem pool` · `process reward model` · `simulation tables` · `cognitive architecture`

## Methods

- **Independent vision-processing modules (Scanning Trio, Track Trio)** — Proposes organ-like modules (modScan/modLoc/modNav for maps, points, routes; modWatch/modLook/modTude for shading, attention, tests) that process vision input and publish triggers.
- **Chempool emulation of accumulated chemicals/hormones** — Uses chempool nodes attached to modules to tally stacked chemical notations (e.g. STRESS^, #ERROR) that time and combine trigger initiation.
- **CYC drivers decomposed into |n| slots by a CYC modulator** — Epigenetic-emulation CYC drivers (e.g. WAKE-HAPPY-WAKE) are split into six-slot blocks force-filled from priority tables set by the CYC modulator, then resolved.
- **modStream trigger grading into themes, latches and simulations** — Triggers from the vision trios (and CYCs) are graded by modStream into themes and latches (simulations), which modLatch resolves into updates.
- **Planned DEMO 0.01 with hardcoded CYCs and simulations** — Proposes a demo that handwrites 11 CYCs and a simple map simulation, 'cheats' the PRM step, and shows chem accumulation and trigger selection without learning.

## Key Findings

- The authors state the document's purpose is only to justify the proposed flow, which is a posit testable only once its components exist.
- They list missing components, including sim, CYC and chem tables, the CYC modulator (a process reward model), a trigger table and a sim resolver.
- The authors argue a process reward model is critical: without it, it would be impossible to check which route or CYC completion was better.
- The authors flag as untested whether the proposed decreasing-slot protocol for breaking down CYCs is valid or runs smoothly.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- DOI: [10.5281/zenodo.13626536](https://doi.org/10.5281/zenodo.13626536)
- Artifact DOI: [10.5281/zenodo.14738798](https://doi.org/10.5281/zenodo.14738798)
- Zenodo record: [https://zenodo.org/records/14738798](https://zenodo.org/records/14738798)
- PDF: [0125cat.pdf](https://docxology.github.io/media/papers/2025_ConCatEnate/0125cat.pdf)
- PDF SHA-256: [See Zenodo record](https://zenodo.org/records/14738798)

## Citation

> Andrew Djuwidja, Daniel Friedman (2025). *Con-cat-enate: emulation of Cat Hippocampus*. Zenodo. DOI: 10.5281/zenodo.13626536. URL: https://doi.org/10.5281/zenodo.13626536.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
