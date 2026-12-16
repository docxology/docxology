---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "FourCast — Recovering from an uncertain cut in OBS Studio"
description: "The author tested three recovery policies with a simulated video switcher. A request could return HTTP 503 before or after a cut. In six recovery trials, a client that checked both scenes reached the intended scene with one transition under either fa..."
tags: ["obs-studio", "live-production", "human-computer-interaction", "video-switching", "fault-injection", "interruption-recovery"]
domain: "Computational"
citation: "Daniel Ari Friedman (2026). *FourCast — Recovering from an uncertain cut in OBS Studio*. Zenodo (working paper)."
doi: "10.5281/zenodo.25259002"
artifact_doi: "10.5281/zenodo.25259003"
---

# FourCast — Recovering from an uncertain cut in OBS Studio

**Daniel Ari Friedman** (2026) · Computational

## Context

This work addresses topics in **Computational**: OBS Studio, live production, human-computer interaction, video switching.

## Methods

Primary methods and techniques applied in this work:

- **Simulated switching** — Three deterministic experiments exercised the HTTP bridge against a simulated video switcher.
- **Paired fault and recovery tests** — Each trial injected a fault during the first action and requested state after removing it.
- **Recovery criteria** — A successful recovery required both the intended final scene and a single transition.
- **Competing cues** — A second simulated operator changed Preview immediately before or after the recovery read.

## Key Findings

Core contributions and results:

- HTTP 503 occurred after a failed dispatch with zero cuts and after a failed refresh with one completed cut.
- In the paired recovery trials, checking both scenes first reached the target with one transition under either fault.
- When a competing cue preceded the read, checking Program alone allowed the wrong scene to go live in the simulation. The additional Preview check prevented that cut and left the goal unresolved.
- Across nine example schedules, 108 of 126 paper starts reused the previous scene role.

Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`).

## Related Works

See [BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md) for related publications.

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.25259002
- PDF SHA-256: 3d224b46b95b024c7306eecbaf6dae4c750626bce9b37206c5895604918c4d2c
- Pairing confidence: manually_reviewed
- Last checked: 2026-12-15T23:54:09Z
- Artifact DOI: 10.5281/zenodo.25259003

## Prerequisites

- Familiarity with OBS Studio, live production, human-computer interaction
- Background in Computational fundamentals
- Access to source repository: docxology/fourcast

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.25259002`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
