<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 A Local-First Visual Archive of Pen-and-Ink Science Art: Metadata, High-Resolution Renditions, and On-Device Embedding Analysis

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25024929-blue)](https://doi.org/10.5281/zenodo.25024929)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026LocalFirstVisualArchive254.html) · [2026 Review · 02:27:17](https://www.youtube.com/watch?v=az3BW3_ymPo&t=8837s)

## Abstract

> docxology-art is a public, local-first archive of 943 pen-and-ink artworks by Daniel Ari Friedman (2009-2026). It combines enriched Flickr metadata, six curated collections, 2,090 tags, high-resolution image renditions, local thumbnails, and a dependency-free HTML/CSS/JavaScript gallery, embedding map, and analysis dashboard. The accompanying data descriptor documents the archive and an optional on-device visual-analysis layer built from Apple Vision FeaturePrint revision 2 vectors: 768-dimensional unit embeddings, PCA and t-SNE projections, 12 k-means clusters, cosine nearest neighbours, and image metrics. This Zenodo record provides the data descriptor and a reproducible release bundle; the public GitHub repository carries the full image payload, code, and documentation. Images remain CC BY-NC (942 works CC BY-NC 2.0 and one work CC BY-NC 4.0) with the exact per-work license recorded in the metadata; repository code, metadata, and documentation are CC BY-NC 4.0. Concept DOI: 10.5281/zenodo.25024929. Version DOI for this v1.0.0 deposit: 10.5281/zenodo.25024930.

## Keywords

`pen-and-ink art` · `science art` · `visual archive` · `data descriptor` · `Apple Vision FeaturePrint` · `image embeddings` · `t-SNE` · `k-means clustering` · `reproducible research` · `digital humanities` · `FAIR data` · `active inference`

## Methods

- **Dependency-free, resumable local-first archive pipeline** — Metadata sync, link resolution, rendition fetching, image probing, manifest hashing, statistics and site generation run as deterministic, resumable Python-standard-library stages with atomic JSON writes.
- **Rendition policy capped at 4096 pixels on the long edge** — Selects the largest Flickr-generated rendition up to 4096 px (X-Large 4K down to Medium 640), never upscales, and records the tier actually served with probed dimensions and SHA-256 in the image manifest.
- **On-device Apple Vision FeaturePrint embeddings** — Decodes each high-resolution JPEG to a 1024-px working copy and embeds it with Vision FeaturePrint revision 2 into a 768-dimensional unit vector, with no downloaded model, API key or network request.
- **PCA, t-SNE and k-means over the normalized embedding matrix** — Centers and SVD-decomposes the matrix, keeps 128 PCA components, builds 2D/3D PCA and t-SNE views (first 50 PCA scores, perplexity 30, seed 42), and fits 12 k-means clusters on 64 PCA scores.

## Key Findings

- The version 1.0.0 manifest is complete: 943 high-resolution images, 943 thumbnails and no failures, with the high-resolution tree at 3.04 GB and thumbnails at 103 MB.
- Rendition quality follows what Flickr served: 867 works (91.9%) at X-Large 4K, 920 (97.6%) at least 2048 pixels on the long edge and 940 (99.7%) at least 1024 pixels, with only three 640-pixel fallbacks.
- The 943 works form 12 k-means clusters of 53 to 141 works; nine labels begin with a dominant curated collection, and cluster overlap is expected because the partition lives in a 64-dimensional PCA space while the displayed map is a nonlinear 2D view.
- The average-hash duplicate audit isolates one near-duplicate pair (49465092626 and 55349041831) at Hamming distance 0 and cosine similarity 0.9998, retained as review evidence rather than deleted.

## Artifacts

- GitHub repository: [docxology/docxology-art](https://github.com/docxology/docxology-art)
- GitHub release: [v1.0.0](https://github.com/docxology/docxology-art/releases/tag/v1.0.0)
- DOI: [10.5281/zenodo.25024929](https://doi.org/10.5281/zenodo.25024929)
- Zenodo record: [https://zenodo.org/records/25024929](https://zenodo.org/records/25024929)
- PDF: [docxology-art_combined.pdf](https://docxology.github.io/media/papers/2026_LocalFirstVisual/docxology-art_combined.pdf)
- PDF SHA-256: [See Zenodo record](https://zenodo.org/records/25024929)

## Citation

> Daniel Ari Friedman (2026). *A Local-First Visual Archive of Pen-and-Ink Science Art: Metadata, High-Resolution Renditions, and On-Device Embedding Analysis*. Zenodo. DOI: 10.5281/zenodo.25024929. URL: https://doi.org/10.5281/zenodo.25024929.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
