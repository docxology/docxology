---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "Active Inference Skills"
description: "How can someone tell whether a model was parsed correctly, whether two inference engines agree, or whether a result can be reproduced? The paper organizes these questions into reusable skills with declared prerequisites. It shows how a reader can sel..."
tags: ["active-inference", "agent-skills", "scientific-reproducibility", "model-audit"]
domain: "Active Inference"
citation: "Daniel Ari Friedman (2026). *Active Inference Skills*. Zenodo."
doi: "10.5281/zenodo.25216383"
artifact_doi: "10.5281/zenodo.25216384"
---

# Active Inference Skills

**Daniel Ari Friedman** (2026) · Active Inference

## Context

This work addresses topics in **Active Inference**: active inference, agent skills, scientific reproducibility, model audit.

## Methods

Primary methods and techniques applied in this work:

- **Skill selection and prerequisites** — The finder ranks task descriptions and aliases against a query. Exporting a skill also includes its prerequisites, such as validating a model before comparing inference engines.
- **Replaying a recorded check** — A reviewer recovers a specific input and source revision, checks the input digest, and compares the output and a control against the original criterion.
- **Comparing success rates** — A worked example compares equal weights per maze with equal weights per trial, then repeats the calculation with equal trial counts.

## Key Findings

Core contributions and results:

- The four packs contain 43 skills and 56 reference modules.
- The author reports that all 38 retained checks passed their stated criteria. Those checks covered 31 of the 43 skills.
- In the maze example, averaging by maze gives a success rate of 65%. Pooling the individual trials gives 75% because some mazes contributed more trials.

Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`).

## Related Works

See [BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md) for related publications.

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.25216383
- PDF SHA-256: ff5a0977349537a26e6d11d3b97605b1b4b1171d96c5196250cbe8bc3fed8600
- Pairing confidence: unknown
- Last checked: 2026-12-15T22:12:57Z
- Artifact DOI: 10.5281/zenodo.25216384

## Prerequisites

- Familiarity with active inference, agent skills, scientific reproducibility
- Background in Active Inference fundamentals
- Access to source repository: ActiveInferenceInstitute/aii-active-inference-skills

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.25216383`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
