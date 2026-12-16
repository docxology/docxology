<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Transfer protection and headway regulation in stochastic transit networks

**Daniel Ari Friedman** (2026) · *Zenodo (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25247928-blue)](https://doi.org/10.5281/zenodo.25247928)

---

## Abstract

> The interchange model asks whether a forecast about the next bus helps a dispatcher decide when to wait for transferring riders. A second model compares holding buses to a timetable with keeping a regular gap between departures. Under stress the transfer forecast saved time on average despite frequent ties. More regular departures increased total passenger time on the simulated corridor.

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies`

## Methods

- **Transfer protection** — The dispatcher compares holding decisions based on a fixed gap to the next bus with decisions that update the expected gap from a noisy message.
- **Departure spacing** — One rule holds buses to the timetable. The other aims for a fixed interval after the previous departure, subject to the same limit on holding time.
- **Paired replication** — The preregistered replication tested each comparison on 512 new pairs of simulated worlds. A follow-up comparison restored one factor to its original value on those same pairs.

## Key Findings

- Under stress, forecast-based transfer protection saved 4.336 passenger-seconds per interchange (paired standard error 1.164). The policies tied in 493 of 512 pairs.
- Holding buses for regular spacing added an estimated 1,618 passenger-seconds per corridor episode under stress (paired standard error 225.1) even as departure gaps became more regular.
- The time penalty for holding buses to maintain regular gaps persisted when demand returned to its original level.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-transit](https://github.com/ActiveInferenceInstitute/gnn-domain-transit)
- DOI: [10.5281/zenodo.25247928](https://doi.org/10.5281/zenodo.25247928)
- Artifact DOI: [10.5281/zenodo.25247929](https://doi.org/10.5281/zenodo.25247929)
- Zenodo record: [https://zenodo.org/records/25247929](https://zenodo.org/records/25247929)
- Verified local copy of the current edition: [gnn-domain-transit.pdf](gnn-domain-transit.pdf)
- Current PDF (Zenodo, version 2026.12.16): [gnn-domain-transit.pdf](https://zenodo.org/api/records/25247929/files/gnn-domain-transit.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 0c6639e15cc427f49ff12e06ca6766b833a37abbcb1487245b62994745ac940a

## Citation

> Daniel Ari Friedman (2026). *Transfer protection and headway regulation in stochastic transit networks*. Zenodo (preprint). DOI: 10.5281/zenodo.25247928. URL: https://doi.org/10.5281/zenodo.25247928.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Generated from `metadata.json`; edit the metadata source, then run `regenerate_docs.py --apply`._
