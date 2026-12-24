---
# docxology:generated-document SKILL.md; ownership=explicit-manifest
name: "A Local-First Visual Archive of Pen-and-Ink Science Art: Metadata, High-Resolution Renditions, and On-Device Embedding Analysis"
description: "docxology-art is a public, local-first archive of 943 pen-and-ink artworks by Daniel Ari Friedman (2009-2026). It combines enriched Flickr metadata, six curated collections, 2,090 tags, high-resolution image renditions, local thumbnails, and a depend..."
tags: ["pen-and-ink-art", "science-art", "visual-archive", "data-descriptor", "apple-vision-featureprint", "image-embeddings", "t-sne", "k-means-clustering", "reproducible-research", "digital-humanities"]
domain: "Computational"
citation: "Daniel Ari Friedman (2026). *A Local-First Visual Archive of Pen-and-Ink Science Art: Metadata, High-Resolution Renditions, and On-Device Embedding Analysis*. Zenodo."
doi: "10.5281/zenodo.25024929"
---

# A Local-First Visual Archive of Pen-and-Ink Science Art: Metadata, High-Resolution Renditions, and On-Device Embedding Analysis

**Daniel Ari Friedman** (2026) · Computational

## Context

This work addresses topics in **Computational**: pen-and-ink art, science art, visual archive, data descriptor.

## Methods

Primary methods and techniques applied in this work:

- **Dependency-free, resumable local-first archive pipeline** — Metadata sync, link resolution, rendition fetching, image probing, manifest hashing, statistics and site generation run as deterministic, resumable Python-standard-library stages with atomic JSON writes.
- **Rendition policy capped at 4096 pixels on the long edge** — Selects the largest Flickr-generated rendition up to 4096 px (X-Large 4K down to Medium 640), never upscales, and records the tier actually served with probed dimensions and SHA-256 in the image manifest.
- **On-device Apple Vision FeaturePrint embeddings** — Decodes each high-resolution JPEG to a 1024-px working copy and embeds it with Vision FeaturePrint revision 2 into a 768-dimensional unit vector, with no downloaded model, API key or network request.
- **PCA, t-SNE and k-means over the normalized embedding matrix** — Centers and SVD-decomposes the matrix, keeps 128 PCA components, builds 2D/3D PCA and t-SNE views (first 50 PCA scores, perplexity 30, seed 42), and fits 12 k-means clusters on 64 PCA scores.

## Key Findings

Core contributions and results:

- The version 1.0.0 manifest is complete: 943 high-resolution images, 943 thumbnails and no failures, with the high-resolution tree at 3.04 GB and thumbnails at 103 MB.
- Rendition quality follows what Flickr served: 867 works (91.9%) at X-Large 4K, 920 (97.6%) at least 2048 pixels on the long edge and 940 (99.7%) at least 1024 pixels, with only three 640-pixel fallbacks.
- The 943 works form 12 k-means clusters of 53 to 141 works; nine labels begin with a dominant curated collection, and cluster overlap is expected because the partition lives in a 64-dimensional PCA space while the displayed map is a nonlinear 2D view.
- The average-hash duplicate audit isolates one near-duplicate pair (49465092626 and 55349041831) at Hamming distance 0 and cosine similarity 0.9998, retained as review evidence rather than deleted.

## Related Works

See [BIBLIOGRAPHY.md](../../pages/BIBLIOGRAPHY.md) for related publications.

## Validation

Verification points for this work:

- Canonical DOI: 10.5281/zenodo.25024929
- PDF SHA-256: Not recorded
- Pairing confidence: strong
- Last checked: 2026-12-23T22:43:27Z

## Prerequisites

- Familiarity with pen-and-ink art, science art, visual archive
- Background in Computational fundamentals
- Access to source repository: docxology/docxology-art

## Instructions

When working with this paper:

1. Reference the DOI for citation: `10.5281/zenodo.25024929`
2. Apply methods listed in the Methods section for related analysis.
3. Check reported findings against the published source and metadata.
