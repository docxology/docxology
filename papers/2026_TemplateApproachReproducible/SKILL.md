---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "A template/ approach to Reproducible Generative Research"
description: "The reproducibility problem in computational research is partly structural: research artifacts are often distributed across editors, notebooks, scripts, and manual publication steps without a shared mechanism that keeps code, data, and manuscript syn..."
tags: ["reproducible-research", "infrastructure-as-code", "steganography", "cryptographic-provenance", "latex-rendering", "modular-infrastructure", "publication-integrity", "zero-mock-testing", "thin-orchestrator", "two-layer-architecture"]
domain: "Computational"
citation: "Daniel Ari Friedman (2026). *A template/ approach to Reproducible Generative Research*. Zenodo."
doi: "10.5281/zenodo.20419007"
artifact_doi: "10.5281/zenodo.24987671"
---

# A template/ approach to Reproducible Generative Research

**Daniel Ari Friedman** (2026) · Computational

## Context

This work addresses topics in **Computational**: reproducible research, infrastructure-as-code, steganography, cryptographic provenance.

## Methods

Primary methods and techniques applied in this work:

- **Two-Layer Architecture separating shared infrastructure from project** — Describes a repository design where N independent research projects share infrastructure packages without coupling to each other.
- **Build graph with 17 stages** — The YAML configuration selects ten stages for default runs and eight for core runs.
- **Coverage thresholds and checks for mocks** — The pipeline sets a 90% project coverage floor and a 60% infrastructure floor. It checks imports for prohibited mocking frameworks.
- **Feature comparison against nine peer tools across fourteen dimensions** — Compares template/ with workflow managers, literate-programming systems, DVC, Overleaf and OpenAI Prism on enforcement features.
- **Comparison of the project configurations** — Inspects the repository for stage and test counts and records the declared coverage floor for each example.

## Key Findings

Core contributions and results:

- The comparison table reports project structure. Measuring completion and elapsed time requires a fresh run on the target system.
- The manuscript was itself produced by the pipeline it describes, with metrics injected from repository introspection.
- The comparison identifies eleven capabilities in the template across fourteen surveyed dimensions.
- States that the provenance layer offers SHA-256 tamper detection but not cryptographic non-repudiation, since it lacks private-key signatures.
- Acknowledges the pipeline is single-machine, without native distributed execution, where Snakemake, Nextflow and CWL are superior.

Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`).

## Related Works

- [2023_NSFReporting](../2023_NSFReporting/)
- [2023_NaturalAIBased](../2023_NaturalAIBased/)
- [2025_AuBI](../2025_AuBI/)

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.20419007
- PDF SHA-256: ca30ec301ff7026bde57f88b384f7483774520e092039cf83208b360113eebe0
- Pairing confidence: strong
- Last checked: 2026-12-15T13:39:36Z
- Artifact DOI: 10.5281/zenodo.24987671

## Prerequisites

- Familiarity with reproducible research, infrastructure-as-code, steganography
- Background in Computational fundamentals
- Access to source repository: docxology/template_template

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.20419007`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
