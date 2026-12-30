<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 The Blue Line: A Stewardship Instrument for Maintained Commitments

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24069450-blue)](https://doi.org/10.5281/zenodo.24069450)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026BlueLineStewardshipInstrument221.html) · [2026 Review · 03:17:57](https://www.youtube.com/watch?v=az3BW3_ymPo&t=11877s)

## Abstract

> A stewardship instrument for maintained commitments: systems, obligations, and relationships to past work. It reads a declared file of commitments against a versioned registry and returns a fail-closed declaration-coverage verdict (MAINTAINED, NEEDS_ATTENTION, STALE, OUTSIDE_SCOPE) over the care signals each commitment requires. It measures whether the care a steward declared was fresh at the review date — never whether the care happened; a MAINTAINED verdict is not a warranty, SLA, availability guarantee, or proof of maintenance, and it never authorizes an action. License: Apache-2.0. See LICENSE in the repository.

## Keywords

`stewardship` · `maintenance` · `line set` · `accountability`

## Methods

- **Versioned registry of twelve commitments with SHA-256 digest pinning** — Commitments are frozen records (id, title, wire, tags, required care signals, kind) whose sorted canonical form is hashed and pinned in every reading.
- **Staged, fail-closed intake normalization of declared files** — Declared files are normalized; malformed tags or undated signals are set aside as intake notes rather than causing crashes or invented values.
- **Freshness-window evaluation into MAINTAINED / NEEDS_ATTENTION / STALE** — Required signals of tag-matched commitments are compared with signals declared within a freshness window (180 days by default) to assign a verdict.
- **Formal definition of readings, commitments and fresh sets** — A reading is formalized as a tuple and properties (fail-closed, staleness monotonicity, digest pinning) are stated.
- **Worked examples: maintained quarter, stale repository, unmatched scan** — Three illustrative declared files show the verdicts the instrument returns; these are examples, not an empirical evaluation.

## Key Findings

- An empty scan set (no matching commitment or unreadable file) returns OUTSIDE_SCOPE with notes and never yields MAINTAINED.
- The stated staleness-monotonicity property holds that the stale set is always a subset of the missing set.
- The verdict is a declaration-coverage statement, explicitly not a warranty, SLA, availability guarantee or proof of maintenance.
- The author notes the instrument only reads declarations and does not inspect repositories, run checks or contact anyone; the freshness window is a policy constant, not empirical.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- DOI: [10.5281/zenodo.24069450](https://doi.org/10.5281/zenodo.24069450)
- Zenodo record: [https://zenodo.org/records/22833489](https://zenodo.org/records/22833489)
- PDF: [blue_line_combined.pdf](https://docxology.github.io/media/papers/2026_BlueLine/blue_line_combined.pdf)
- PDF SHA-256: [See Zenodo record](https://zenodo.org/records/22833489)

## Citation

> Daniel Ari Friedman (2026). *The Blue Line: A Stewardship Instrument for Maintained Commitments*. Zenodo. DOI: 10.5281/zenodo.24069450. URL: https://doi.org/10.5281/zenodo.24069450.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
