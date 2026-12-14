---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "FractiSkills: One Portable Agent Skill per Page"
description: "FractiSkills treats an entire website as a corpus of agent skills: every reachable page is normalized into a SKILL.md-style artifact so that a whole site — not a single document — becomes loadable context for an agent. The work is organized around a ..."
tags: ["agent-skills", "skill.md", "web-scraping", "skillarum", "reproducible-research", "digital-art-documentation", "provenance"]
domain: "Computational"
citation: "Daniel Ari Friedman (2026). *FractiSkills: One Portable Agent Skill per Page*. Zenodo."
doi: "10.5281/zenodo.22712650"
---

# FractiSkills: One Portable Agent Skill per Page

**Daniel Ari Friedman** (2026) · Computational

## Context

This work addresses topics in **Computational**: agent skills, SKILL.md, web scraping, Skillarum.

## Methods

Primary methods and techniques applied in this work:

- **Four-stage discover-render-publish-research pipeline built on Skillarum v0.2.0** — Normalizes every reachable page of a website into one SKILL.md-style skill, with each stage a separately testable module.
- **Sitemap-union-crawl discovery with canonical alias resolution** — Unions the declared sitemap with a bounded, robots-respecting BFS crawl, deduplicating URLs by canonical or final post-redirect identity.
- **Declared same-origin JSON augmentation for client-rendered pages** — An AugmentedGenerator retrieves documents behind client-rendered shells from reviewed endpoints and stamps per-fetch receipts.
- **Case study: crawl of the SS Vibelandia Omniversal Canvas website** — Applies the pipeline to the SS Vibelandia site, which mixes static pages, client-rendered readers, JSON catalogs and redirect stubs.
- **Token-bound manuscript statistics with per-page fetch receipts** — Every reported statistic resolves against a generated data contract; each page carries URL, timestamp and SHA-256 hash.

## Key Findings

Core contributions and results:

- The run produced a corpus of 405 pages from 53 sitemap URLs, in 12 sections and 405 skills totaling 497896 words.
- Sitemap-only ingestion would have missed 88.9% of the corpus: 360 of 405 pages were found only by the crawl, including all Ship-Blog and Voyage content.
- Augmentation succeeded in 169 of 173 attempts, with the 4 failures recorded as receipts rather than dropped.
- Augmented skills had a median of 1824 words versus 486 for static pages, a 3.8x ratio.
- The modal BFS depth was 4, holding 53% of pages, with the deepest page at depth 5.

Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`).

## Related Works

See [BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md) for related publications.

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.22712650
- PDF SHA-256: af96db3ef73bb648ddbfed92c2c4f9dff099e772ca9e9ff0041101eeb6135b4b
- Pairing confidence: strong
- Last checked: 2026-09-24T18:29:58Z

## Prerequisites

- Familiarity with agent skills, SKILL.md, web scraping
- Background in Computational fundamentals
- Access to source repository: docxology/FractiSkills

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.22712650`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
