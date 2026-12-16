<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Timing and tonal inference in changing musical ensembles

**Daniel Ari Friedman** (2026) · *Zenodo (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25247866-blue)](https://doi.org/10.5281/zenodo.25247866)

---

## Abstract

> The first model compares beat forecasts that measure the age of a report from when it was sent or when it arrived. The second compares long and short memories for pitches after an unannounced key change. Accounting for transmission delay reduced timing error, and discounting older pitch evidence improved key identification, especially with cleaner notes.

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies`

## Methods

- **Cue timing** — Both forecasts use only delivered reports. They differ in whether the age of a cue is measured in beats since emission or since delivery.
- **Key identification** — The author compares cumulative pitch evidence with a rule that discounts earlier chords when estimating the current major key.
- **Paired replication** — The preregistered replication tested each comparison on 512 new pairs of simulated worlds. A follow-up comparison restored one factor to its original value on those same pairs.

## Key Findings

- Under stress, measuring cue age from emission reduced beat period error by 0.7376 milliseconds (paired standard error 0.02539).
- Discounting older pitch evidence reduced the fraction of incorrect key assignments by 0.1003 under stress (paired standard error 0.008685).
- Cleaner pitch observations nearly doubled the advantage of discounting older evidence.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-music](https://github.com/ActiveInferenceInstitute/gnn-domain-music)
- DOI: [10.5281/zenodo.25247866](https://doi.org/10.5281/zenodo.25247866)
- Artifact DOI: [10.5281/zenodo.25247867](https://doi.org/10.5281/zenodo.25247867)
- Zenodo record: [https://zenodo.org/records/25247867](https://zenodo.org/records/25247867)
- Verified local copy of the current edition: [gnn-domain-music.pdf](gnn-domain-music.pdf)
- Current PDF (Zenodo, version 2026.12.16): [gnn-domain-music.pdf](https://zenodo.org/api/records/25247867/files/gnn-domain-music.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 4821b7720c2c4c06060951c33a78966d24757e3416df9c3c7a9b3d12dccd4487

## Citation

> Daniel Ari Friedman (2026). *Timing and tonal inference in changing musical ensembles*. Zenodo (preprint). DOI: 10.5281/zenodo.25247866. URL: https://doi.org/10.5281/zenodo.25247866.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Generated from `metadata.json`; edit the metadata source, then run `regenerate_docs.py --apply`._
