<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Golden Line: Toward What Matters

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24069423-blue)](https://doi.org/10.5281/zenodo.24069423)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026GoldenLineTowardWhat204.html) · [2026 Review · 03:12:47](https://www.youtube.com/watch?v=az3BW3_ymPo&t=11567s)

## Abstract

> Golden Line describes an aspirational thread and a versioned nine-entry registry evaluated against recorded markers, counter-signals and review dates. Its directional readings are explicitly not compliance scores or certifications that work is good, safe, lawful or complete. The retained methods and findings are statements in the selected manuscript and source-bound synthetic examples; this catalog refresh checks their quoted text but does not rerun the evaluator or verify observers' declarations.

## Keywords

`aspiration` · `long-horizon work` · `directional assessment` · `values in practice` · `research ethics` · `open science` · `non-compensatory reading`

## Methods

- **Python package with a versioned nine-entry aspiration registry** — Each aspiration pairs a thread and horizon with lists of Markers (signs of movement toward) and Counter-signals (signs of movement away).
- **Staged progress_report evaluator (intake, matching, decision)** — Horizon entries are screened and normalized, matched against declared markers/counter-signals, and mapped to TOWARD, INQUIRY, DRIFTING, or NOT_OBSERVED without numeric scores.
- **Formal definitions and propositions bound to named tests** — The evaluator's decision rule is restated as definitions and propositions matching the code, each tied to a test, plus seven structural invariants with planted-bad detection tests.
- **Descriptive analysis helpers and code-derived figures** — Pure read-only helpers (signal_inventory, horizon_distribution, temporal_currentness_sweep, report_overview) generate figures, several replaying the evaluator on synthetic entries.
- **Scholarship lineage for the founding aspirations** — Situates the four founding aspirations in a lineage from practical wisdom and practice-internal goods through capabilities, repair, commons governance, and metric hazards.

## Key Findings

- Counter-signal precedence: any recorded declared counter-signal yields DRIFTING regardless of how many markers were observed or staleness.
- TOWARD requires every declared marker and no counter-signal; there is no partial credit, so all-but-one marker reads the same as none.
- Stale or date-unauditable fully-marked observations yield INQUIRY rather than DRIFTING; the currentness sweep shows an exclusive boundary (current at 90, stale at 91 days).
- The shipped registry declares 18 markers and 9 counter-signals, all distinct; the paper stresses this counts vocabulary, not fulfilment.
- The author acknowledges the instrument does not handle the adversarial case: an observer can file the tokens that produce a TOWARD.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- DOI: [10.5281/zenodo.24069423](https://doi.org/10.5281/zenodo.24069423)
- Artifact DOI: [10.5281/zenodo.22833506](https://doi.org/10.5281/zenodo.22833506)
- Zenodo record: [https://zenodo.org/records/22833506](https://zenodo.org/records/22833506)
- Verified local copy of the current edition: [golden_line_combined.pdf](https://docxology.github.io/media/papers/2026_GoldenLine/golden_line_combined.pdf)
- Current PDF (Zenodo, version 0.4.1): [golden_line_combined.pdf](https://zenodo.org/api/records/22833506/files/golden_line_combined.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: be801cc282ada39af586c46b32e978231b922a4f95000c0c53866bbb8c1afab7

## Citation

> Daniel Ari Friedman (2026). *Golden Line: Toward What Matters*. Zenodo. DOI: 10.5281/zenodo.24069423. URL: https://doi.org/10.5281/zenodo.24069423.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
