<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Portable Record References with CallSigner

**Daniel Ari Friedman** (2026) · *Zenodo (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24908939-blue)](https://doi.org/10.5281/zenodo.24908939)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026PortableRecordReferencesCallSigner248.html) · [2026 Review · 00:40:03](https://www.youtube.com/watch?v=az3BW3_ymPo&t=2403s)

## Abstract

> CallSigner is a Python package and command-line tool that derives scoped record codes from UUIDv7 identities and resolves them offline against pinned project snapshots. A code carries the scoped value and a public transcription checksum; decoding establishes canonical syntax and the public checksum only. A registry checked against an expected SHA-256 digest maps the value back to a UUID and callsign, and a matching project graph adds the typed record and its outgoing links. A portfolio compares one ordered envelope set across several selected file pairs at a single instant and writes a byte-verifiable JSON and PNG export; standalone example projects and their replays ship with the package and its supplements.
>
> The issuer uses a secret seed with HMAC-SHA-256 to derive a 128-bit value from a UUIDv7, namespace, and epoch.
>
> We give collision and guessing bounds, derive the smallest set of records needed to keep the links from selected tasks, and measure what lookup results disclose. With a fixed scope and uniformly distributed admitted values, the byte length of an Emoji16 code reveals about 2.43 bits. In the measured workloads, decoding and loading the files each took longer than an exact dictionary lookup of an already decoded value.

## Keywords

`identity codes` · `HMAC` · `registry integrity` · `canonical encoding` · `reference implementation`

## Methods

- **HMAC-SHA-256 scoped code derivation and reversible public surfaces** — Derives 128-bit scoped values from a 32-byte seed, namespace, epoch, and UUIDv7, encoding them into Proquints, z-base-32, and Emoji16 with transcription checksums.
- **SHA-256-pinned offline registry, typed graph lookup, and portfolio** — Resolves decoded envelopes offline against digest-pinned registries and closed record graphs, testing fast schema admission alongside full-validator equivalence.

## Key Findings

- Table-driven lookup and two-symbol checksum validation cut envelope decoding latency from 13.9 us to 5.0 us with identical outputs and error behavior.
- Compiled fast schema admission confirms clearly valid snapshots in 76.3 ms at capacity vs. 1.43 s for the full validator while preserving exact validator rejection behavior.
- Piecewise-linear, recursive, and spline rank models plus Bloom and learned filters failed to beat the exact integer-keyed dictionary across tested registry sizes.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [docxology/CallSigner](https://github.com/docxology/CallSigner)
- GitHub release: [v1.0.1](https://github.com/docxology/CallSigner/releases/tag/v1.0.1)
- DOI: [10.5281/zenodo.24908939](https://doi.org/10.5281/zenodo.24908939)
- Artifact DOI: [10.5281/zenodo.24955337](https://doi.org/10.5281/zenodo.24955337)
- Zenodo record: [https://zenodo.org/records/24955337](https://zenodo.org/records/24955337)
- Verified local copy of the current edition: [CallSigner-1.0.1.pdf](https://docxology.github.io/media/papers/2026_CallSigner/CallSigner-1.0.1.pdf)
- Current PDF (Zenodo, version 1.0.1): [CallSigner-1.0.1.pdf](https://zenodo.org/api/records/24955337/files/CallSigner-1.0.1.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 5dace149a297399e89e19bd1591746be3bd3db20c7cd757e39c9d2eef5451c6e

## Citation

> Daniel Ari Friedman (2026). *Portable Record References with CallSigner*. Zenodo (preprint). DOI: 10.5281/zenodo.24908939. URL: https://doi.org/10.5281/zenodo.24908939.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
