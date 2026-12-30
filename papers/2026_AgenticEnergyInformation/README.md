<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 An Agentic Energy and Information Ledger

**Daniel Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25024885-blue)](https://doi.org/10.5281/zenodo.25024885)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026AgenticEnergyInformationLedger259.html) · [2026 Review · 04:22:01](https://www.youtube.com/watch?v=az3BW3_ymPo&t=15721s)

## Abstract

> A methods manuscript for recording tokens, joules and changes in measured uncertainty per step of an agentic project. The worked example records the creation of the ledger itself.

## Keywords

`agentic-research` · `energy-accounting` · `provenance` · `large language models` · `information gain` · `Landauer limit`

## Methods

- **Per-step ledger of provider-reported usage (uncached input, cache-write** — Per-step ledger of provider-reported usage (uncached input, cache-write, cache-read, output) deduplicated by message identifier, attributed only to half-open step windows from request timestamps, and stored as an append-only SHA-256 hash chain.
- **Energy model E = PUE x sum(n_c epsilon_(m,c))** — Energy model E = PUE x sum(n_c epsilon_(m,c)) using low/central/high joule-per-token bands, correlated log-uniform Monte Carlo (20,000 seeded draws) and interval totals, with local compute from CPU-time estimation.
- **Information accounting against a stated question** — Information accounting against a stated question: entropy reduction H(p0) - H(p) over four decade bins, a proper log-score gain where truth exists, and expected value of perfect information to rank coefficients.
- **Clock-time attribution from gaps between consecutive requests with** — Clock-time attribution from gaps between consecutive requests with a 120 s idle threshold (also 60 s and 300 s); implements a local-LLM calibration protocol (Ollama token counts, idle baseline, factorial design, OLS with bootstrap intervals) verified only against a loopback server.

## Key Findings

- The creation session made 213 requests on claude-sonnet-5-5 and used 49,626,564 tokens (48,920,486 cache-read, 485,125 cache-write, 220,517 output, 436 uncached input), costing 1,174,554 J (326 Wh) central with an interval of 131,924-11,374,169 J.
- The energy-decade belief falls from 2.00 to 0.86 bits (1.14 bits gained), giving 1,035,057 J per bit (116,804-10,017,954), about 3.61e26 times the 300 K Landauer floor.
- The session took 136.2 minutes wall-clock with 43.7 active minutes (32%) for a model-implied 448 W; manuscript-tagged steps took 106.3 minutes and 500 kJ (43% of energy), or 370 kJ and 42.9 minutes per thousand words project-wide.
- Four scored questions total a nominal 7.1 bits (4.0 measured, 3.1 assumption-conditional), an upper bound; learning the cache-read coefficient exactly adds 0.26 bits about the energy decade, output adds 0.14, and all others together 0.01.

## Artifacts

- GitHub repository: [docxology/agentic-energy-ledger](https://github.com/docxology/agentic-energy-ledger)
- GitHub release: [v0.1.0](https://github.com/docxology/agentic-energy-ledger/releases/tag/v0.1.0)
- DOI: [10.5281/zenodo.25024885](https://doi.org/10.5281/zenodo.25024885)
- Artifact DOI: [10.5281/zenodo.25024886](https://doi.org/10.5281/zenodo.25024886)
- Zenodo record: [https://zenodo.org/records/25024886](https://zenodo.org/records/25024886)
- Verified local copy of the current edition: [energy_ledger_combined.pdf](https://docxology.github.io/media/papers/2026_AgenticEnergyInformation/energy_ledger_combined.pdf)
- Current PDF (Zenodo, version 0.1.0): [energy_ledger_combined.pdf](https://zenodo.org/api/records/25024886/files/energy_ledger_combined.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: e3f11221a3406cd4f389e22a42c3ca80fb74c98dd73e80a362ad0d086c2edcf7

## Citation

> Daniel Friedman (2026). *An Agentic Energy and Information Ledger*. Zenodo. DOI: 10.5281/zenodo.25024885. URL: https://doi.org/10.5281/zenodo.25024885.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
