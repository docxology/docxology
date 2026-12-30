<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Green Line: a capacity-under-development instrument

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24069456-blue)](https://doi.org/10.5281/zenodo.24069456)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026GreenLineCapacityUnder220.html) · [2026 Review · 03:16:16](https://www.youtube.com/watch?v=az3BW3_ymPo&t=11776s)

## Abstract

> A capacity-under-development instrument: the green line of the docxology line-set. It records what is deliberately still being learned — apprenticeships, skills not yet mastered — with marker/counter-signal staging, and reads declared growth records against a versioned registry. Observations phrased as certification or credential language are staged aside with a note, never scored. It measures what is still growing — never competence, mastery, or virtue. Code and prose are Apache-2.0 licensed. See LICENSE in the repository.

## Keywords

`active inference` · `governance` · `apprenticeship` · `growth records` · `capacity under development` · `open science`

## Methods

- **Three-stage read: intake, tag-intersection matching, status projection** — Self-declared observations are normalized fail-closed, matched to growth records whose tags intersect the attempt's tags, then projected into present/missing/stale marker surfaces.
- **Formal definitions of growth records, freshness windows and** — Defines growth records, cultivation attempts, freshness relative to a review date and window, a finding rule, and an aggregation rule over four statuses.
- **Lexical counter-signal staging of certification/credential language** — Observations labeled with certification, credential or resume language are set aside with a note and not counted toward any marker surface.
- **Canonical serialization pinned by SHA-256 digests (pure stdlib** — Each read is a pure function of attempt, registry and review config, serialized canonically and pinned by a SHA-256 digest of reading and registry.

## Key Findings

- A read returns one of four staged statuses describing marker coverage at a review date, explicitly not competence, mastery or permission.
- In the worked example, one applied record reads STAGED and the rest NEEDS_MARKER, so the overall status is NEEDS_MARKER.
- Adding a 'certified as expert' observation leaves the read unchanged because certification language is staged aside rather than scored.
- The author states the limit that a read describes marker declarations, not verified practice or skill growth.
- The author notes counter-signal detection is lexical, so an innocently phrased resume-shaped record passes intake.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- DOI: [10.5281/zenodo.24069456](https://doi.org/10.5281/zenodo.24069456)
- Zenodo record: [https://zenodo.org/records/22833491](https://zenodo.org/records/22833491)
- PDF: [green_line_combined.pdf](https://docxology.github.io/media/papers/2026_GreenLine/green_line_combined.pdf)
- PDF SHA-256: [See Zenodo record](https://zenodo.org/records/22833491)

## Citation

> Daniel Ari Friedman (2026). *Green Line: a capacity-under-development instrument*. Zenodo. DOI: 10.5281/zenodo.24069456. URL: https://doi.org/10.5281/zenodo.24069456.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
