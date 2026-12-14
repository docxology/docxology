---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "py-CIPro: Exact geometry of complete-intersection Calabi–Yau threefolds"
description: "py-CIPro provides Python bindings and exact native calculations for complete intersections in products of projective spaces. This release includes an interactive audit of the Riemann–Roch index fixed divisor on ambient CICY3 divisor lattices. The arc..."
tags: ["calabi\u2013yau-threefolds", "complete-intersections", "line-bundle-cohomology", "exact-computation", "reproducibility", "research-software"]
domain: "Computational"
citation: "Daniel Ari Friedman (2026). *py-CIPro: Exact geometry of complete-intersection Calabi–Yau threefolds*. Zenodo."
doi: "10.5281/zenodo.24352379"
artifact_doi: "10.5281/zenodo.24352380"
---

# py-CIPro: Exact geometry of complete-intersection Calabi–Yau threefolds

**Daniel Ari Friedman** (2026) · Computational

## Context

This work addresses topics in **Computational**: Calabi–Yau threefolds, complete intersections, line-bundle cohomology, exact computation.

## Methods

Primary methods and techniques applied in this work:

- **Finite-difference fixed divisor audit of the Riemann–Roch index** — Evaluates the greatest common divisor of the Riemann–Roch polynomial across the full ambient divisor lattice using finite differences to distinguish configurations with identical Hodge numbers and cubic/Chern signatures.
- **Exact Euler, second Chern, and rational multiplication-map cohomology checks** — Recomputes Euler characteristics and second Chern pairings for all 7,890 archived CICY3 presentations and computes exact line-bundle cohomology dimensions on a specified smooth bicubic.

## Key Findings

Core contributions and results:

- Finite-difference Riemann–Roch gcd invariants refine the 50 joint cubic/Chern signatures to 51 across 7,868 non-product CICY3 configurations, separating CIPro records 7626 (all even indices) and 7635 (index 5).
- Exhaustive integration reproduces the Euler characteristics and 51,606 second Chern pairings across all 7,890 pinned presentations; equal Hodge-pair weighting shifts median Euler characteristic from -40 to -62.
- Rational multiplication-map ranks on a specified smooth bicubic detect cohomology jumps away from the generic benchmark at 48 of 289 charges despite agreement on the index.

Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`).

## Related Works

See [BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md) for related publications.

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.24352379
- PDF SHA-256: Not recorded
- Pairing confidence: strong
- Last checked: 2026-12-07T22:00:00Z
- Artifact DOI: 10.5281/zenodo.24352380

## Prerequisites

- Familiarity with Calabi–Yau threefolds, complete intersections, line-bundle cohomology
- Background in Computational fundamentals
- Access to source repository: docxology/py-CIPro

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.24352379`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
