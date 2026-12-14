---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "An Agentic Energy and Information Ledger"
description: "A methods manuscript for recording tokens, joules and changes in measured uncertainty per step of an agentic project. The worked example records the creation of the ledger itself."
tags: ["agentic-research", "energy-accounting", "provenance", "large-language-models", "information-gain", "landauer-limit"]
domain: "Computational"
citation: "Daniel Friedman (2026). *An Agentic Energy and Information Ledger*. Zenodo."
doi: "10.5281/zenodo.25024885"
artifact_doi: "10.5281/zenodo.25024886"
---

# An Agentic Energy and Information Ledger

**Daniel Friedman** (2026) · Computational

## Context

This work addresses topics in **Computational**: agentic-research, energy-accounting, provenance, large language models.

## Methods

Primary methods and techniques applied in this work:

- **Per-step ledger of provider-reported usage (uncached input, cache-write** — Per-step ledger of provider-reported usage (uncached input, cache-write, cache-read, output) deduplicated by message identifier, attributed only to half-open step windows from request timestamps, and stored as an append-only SHA-256 hash chain.
- **Energy model E = PUE x sum(n_c epsilon_(m,c))** — Energy model E = PUE x sum(n_c epsilon_(m,c)) using low/central/high joule-per-token bands, correlated log-uniform Monte Carlo (20,000 seeded draws) and interval totals, with local compute from CPU-time estimation.
- **Information accounting against a stated question** — Information accounting against a stated question: entropy reduction H(p0) - H(p) over four decade bins, a proper log-score gain where truth exists, and expected value of perfect information to rank coefficients.
- **Clock-time attribution from gaps between consecutive requests with** — Clock-time attribution from gaps between consecutive requests with a 120 s idle threshold (also 60 s and 300 s); implements a local-LLM calibration protocol (Ollama token counts, idle baseline, factorial design, OLS with bootstrap intervals) verified only against a loopback server.

## Key Findings

Core contributions and results:

- The creation session made 213 requests on claude-sonnet-5-5 and used 49,626,564 tokens (48,920,486 cache-read, 485,125 cache-write, 220,517 output, 436 uncached input), costing 1,174,554 J (326 Wh) central with an interval of 131,924-11,374,169 J.
- The energy-decade belief falls from 2.00 to 0.86 bits (1.14 bits gained), giving 1,035,057 J per bit (116,804-10,017,954), about 3.61e26 times the 300 K Landauer floor.
- The session took 136.2 minutes wall-clock with 43.7 active minutes (32%) for a model-implied 448 W; manuscript-tagged steps took 106.3 minutes and 500 kJ (43% of energy), or 370 kJ and 42.9 minutes per thousand words project-wide.
- Four scored questions total a nominal 7.1 bits (4.0 measured, 3.1 assumption-conditional), an upper bound; learning the cache-read coefficient exactly adds 0.26 bits about the energy decade, output adds 0.14, and all others together 0.01.

## Related Works

See [BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md) for related publications.

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.25024885
- PDF SHA-256: e3f11221a3406cd4f389e22a42c3ca80fb74c98dd73e80a362ad0d086c2edcf7
- Pairing confidence: unknown
- Last checked: 2026-12-14T00:00:00Z
- Artifact DOI: 10.5281/zenodo.25024886

## Prerequisites

- Familiarity with agentic-research, energy-accounting, provenance
- Background in Computational fundamentals
- Access to source repository: docxology/agentic-energy-ledger

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.25024885`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
