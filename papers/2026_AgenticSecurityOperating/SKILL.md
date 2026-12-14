---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "Agentic Security and Operating Systems: A Deep Review and Prospectus of OpSec, Cognitive Security, and Agentic Cyber Security"
description: "AI agents now hold genuine system authority: they execute code, touch credentials, open network egress, parse hostile documents, and in many deployments initiate or approve changes to the very infrastructure they run on. This review, dated 2026-09-10..."
tags: ["agentic-security", "operating-systems", "compartmentalization", "capability-mediation", "qubes-os", "nixos", "cognitive-security", "operational-security", "agent-orchestration", "offensive-ai"]
domain: "Computational"
citation: "Daniel Ari Friedman (2026). *Agentic Security and Operating Systems: A Deep Review and Prospectus of OpSec, Cognitive Security, and Agentic Cyber Security*. Zenodo."
doi: "10.5281/zenodo.22754351"
---

# Agentic Security and Operating Systems: A Deep Review and Prospectus of OpSec, Cognitive Security, and Agentic Cyber Security

**Daniel Ari Friedman** (2026) · Computational

## Context

This work addresses topics in **Computational**: agentic security, operating systems, compartmentalization, capability mediation.

## Methods

Primary methods and techniques applied in this work:

- **Evaluation of 24 OS candidates against 9 security properties** — Qubes, NixOS, hardened desktops, server platforms, privacy systems, non-Linux comparators and offensive distros are each judged on nine properties.
- **Document-based analysis with no penetration testing and no numeric scores** — Judgments draw on documented designs, advisories, and primary incident reports; the review explicitly avoids testing and composite scores.
- **Deterministic candidate-property and defensive-stack matrices from pinned data** — A companion codebase encodes the 24x9 stance matrix (strong/partial/weak/n_a) and a 24-candidate x 8-mitigation-class matrix, regenerated reproducibly.
- **Two-path threat model: exploitation versus authorized misuse** — Frames threats by the authority a component already holds, grounded in a 2024-2026 incident record (NCSC, Anthropic, AISI, OpenAI, DARPA AIxCC).
- **Harness-neutral skill library with conformance tests** — Review concepts (stance evaluation, authority ladder, delegation bound, invariants, incident taxonomy) ship as SKILL.md files indexed by a registry.

## Key Findings

Core contributions and results:

- The review argues that delegated legitimate authority, not exploit difficulty, should be the primary evaluation axis for agent-bearing systems.
- Across the documented agentic incidents reviewed, damage was bounded by a boundary or human gate rather than by model restraint.
- Qubes is judged to supply the strongest deployable compartmentalization, while NixOS supplies reproducible, auditable operations that are not by themselves confinement.
- The author notes that three coding-agent vendors independently converged on OS-primitive sandboxing, proxy-mediated egress, and classifier-gated escalation.
- The prospectus recommends capability mediation layers that make every agent tool call a checked decision made outside the agent.

Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`).

## Related Works

See [BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md) for related publications.

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.22754351
- PDF SHA-256: Not recorded
- Pairing confidence: unknown
- Last checked: 2026-09-14T21:09:28Z

## Prerequisites

- Familiarity with agentic security, operating systems, compartmentalization
- Background in Computational fundamentals
- Access to source repository: docxology/agentic_os_security

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.22754351`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
