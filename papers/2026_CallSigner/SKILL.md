---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "Portable Record References with CallSigner"
description: "CallSigner is a Python package and command-line tool that derives scoped record codes from UUIDv7 identities and resolves them offline against pinned project snapshots. A code carries the scoped value and a public transcription checksum; decoding est..."
tags: ["identity-codes", "hmac", "registry-integrity", "canonical-encoding", "reference-implementation", "provenance", "reproducibility", "research-software"]
domain: "Computational"
citation: "Daniel Ari Friedman (2026). *Portable Record References with CallSigner*. Zenodo (preprint)."
doi: "10.5281/zenodo.24908939"
artifact_doi: "10.5281/zenodo.24955337"
---

# Portable Record References with CallSigner

**Daniel Ari Friedman** (2026) · Computational

## Context

This work addresses topics in **Computational**: identity codes, HMAC, registry integrity, canonical encoding.

## Methods

Primary methods and techniques applied in this work:

- **HMAC-SHA-256 scoped code derivation and reversible public surfaces** — Derives 128-bit scoped values from a 32-byte seed, namespace, epoch, and UUIDv7, encoding them into Proquints, z-base-32, and Emoji16 with transcription checksums.
- **SHA-256-pinned offline registry, typed graph lookup, and portfolio comparison** — Resolves decoded envelopes offline against digest-pinned registries and closed record graphs, testing fast schema admission alongside full-validator equivalence.

## Key Findings

Core contributions and results:

- Table-driven lookup and two-symbol checksum validation cut envelope decoding latency from 13.9 us to 5.0 us with identical outputs and error behavior.
- Compiled fast schema admission confirms clearly valid snapshots in 76.3 ms at capacity vs. 1.43 s for the full validator while preserving exact validator rejection behavior.
- Piecewise-linear, recursive, and spline rank models plus Bloom and learned filters failed to beat the exact integer-keyed dictionary across tested registry sizes.

Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`).

## Related Works

See [BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md) for related publications.

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.24908939
- PDF SHA-256: 5dace149a297399e89e19bd1591746be3bd3db20c7cd757e39c9d2eef5451c6e
- Pairing confidence: strong
- Last checked: 2026-12-08T16:45:00Z
- Artifact DOI: 10.5281/zenodo.24955337

## Prerequisites

- Familiarity with identity codes, HMAC, registry integrity
- Background in Computational fundamentals
- Access to source repository: docxology/CallSigner

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.24908939`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
