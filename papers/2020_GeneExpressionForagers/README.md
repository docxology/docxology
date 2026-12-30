<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🐜 Gene expression variation in the brains of harvester ant foragers is associated with collective behavior

**Daniel Ari Friedman, Ryan Alexander York, Austin Travis Hilliard, Deborah M. Gordon** (2020) · *Communications Biology*

[![DOI](https://img.shields.io/badge/DOI-10.1038%2Fs42003-020-0813-8-blue)](https://doi.org/10.1038/s42003-020-0813-8)

---

[Publication page](https://danielarifriedman.com/works/Friedman2020GeneExpressionVariationBrains086.html)

## Abstract

> Natural selection on collective behavior acts on variation among colonies in behavior that is associated with reproductive success. In the red harvester ant (Pogonomyrmex barbatus), variation among colonies in the collective regulation of foraging in response to humidity is associated with colony reproductive success. We used RNA-seq to examine gene expression in the brains of foragers in a natural setting. We find that colonies differ in the expression of neurophysiologically-relevant genes in forager brains, and a fraction of these gene expression differences are associated with two colony traits: sensitivity of foraging activity to humidity, and forager brain dopamine to serotonin ratio. Loci that were correlated with colony behavioral differences were enriched in neurotransmitter receptor signaling &amp; metabolic functions, tended to be more central to coexpression networks, and are evolving under higher protein-coding sequence constraint. Natural selection may shape colony foraging behavior through variation in gene expression.

## Keywords

`gene expression` · `foragers` · `RNA-Seq` · `division of labor` · `transcriptomics` · `harvester ants` · `behavioral castes` · `Pogonomyrmex barbatus`

## Methods

- **Single-forager brain RNA-seq from nine field colonies of P. barbatus** — Foragers collected on one morning near Rodeo, New Mexico had single brains sequenced on Illumina HiSeq 4000, yielding 85 transcriptomes from 9 colonies.
- **Expression-trait correlations with humidity sensitivity and brain DA:5HT** — Gene expression was correlated with colony sensitivity of foraging to humidity and forager brain dopamine-to-serotonin ratio, at colony-mean and per-sample levels.
- **PCA and linear discriminant analysis of transcriptomes by colony** — PCA on TPM expression, with 30 components retained for LDA stratified by colony, tested whether forager transcriptomes carry a colony signature.
- **WGCNA signed coexpression network with iterative module-density** — Coexpression modules were built in the R WGCNA library and iteratively filtered to retain densely interconnected modules, leaving 7085 genes.
- **dN/dS against honey bee and five ant species, modeled with a GLM** — Coding-sequence constraint was estimated with orthologr and related to coexpression centrality and trait correlation in a generalized linear model.

## Key Findings

- Forager brain gene expression patterns were more similar among nestmates than non-nestmates, with substantial variability within colonies as well.
- A fraction of colony expression differences were associated with humidity sensitivity of foraging and forager brain DA:5HT ratio.
- Neurotransmitter receptors as a category were significantly correlated in expression with colony sensitivity of foraging activity to humidity.
- Gene coexpression analysis identified 11 modules of loci with coordinated expression patterns across colonies.
- Genes more central to coexpression modules tended to be more correlated with colony traits and to be evolving under increased coding-sequence constraint.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- DOI: [10.1038/s42003-020-0813-8](https://doi.org/10.1038/s42003-020-0813-8)
- PDF: [2020_GeneExpressionForagers.pdf](https://docxology.github.io/media/papers/2020_GeneExpressionForagers/2020_GeneExpressionForagers.pdf)
- PDF SHA-256: Not recorded

## Citation

> Daniel Ari Friedman, Ryan Alexander York, Austin Travis Hilliard, Deborah M. Gordon (2020). *Gene expression variation in the brains of harvester ant foragers is associated with collective behavior*. Communications Biology. DOI: 10.1038/s42003-020-0813-8. URL: https://doi.org/10.1038/s42003-020-0813-8.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
