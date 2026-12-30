<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Fisheries and changing ecosystems: when should a manager buy a better survey?

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25579918-blue)](https://doi.org/10.5281/zenodo.25579918)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026FisheriesChangingEcosystemsWhen285.html) · [2026 Review · 02:03:32](https://www.youtube.com/watch?v=az3BW3_ymPo&t=7412s)

## Abstract

> Context. Fisheries and changing ecosystems: when should a manager buy a better survey? This study addresses When should a manager buy a better survey? within the Active Inference Institute GNN program, field: Ecological governance.
>
> Approach. - 40-year synthetic stock with logistic growth (initial biomass 80, carrying capacity 100, intrinsic growth 0.45, reference point 40). Survey index is q_t · B · survey_noise; CPUE proxy is B · cpue_noise (idealized unbiased proxy; sd 0.08 and 0.10). - Three deterministic catchability regimes: stable (q=1), rising (q_t = 1 + 0.025·year, e.g. technology/catchability increase), and falling (q_t = max(0.35, 1 − 0.020·year)). - 16 seeds × 3 regimes × 3 policies = 144 trajectories: fixed survey threshold (assumes q=1), precautionary survey threshold (q=1, conservative harvest rule), and joint monitoring (compares survey with CPUE; uses CPUE proxy when |log(q_hat)| &gt; 0.12; 2× monitoring cost). - 7 tests, 5 evidence files, deterministic replay manifest.
>
> Findings. - Gate passes: known fixed-survey trajectory reproduced (max error 0.0); catchability diagnostic holds true biomass fixed at 100 while survey index moves (147.5 rising / 62.0 falling) and joint monitoring recovers q exactly noise-free; all trajectory values finite. - Rising catchability (mean 16 seeds): fixed survey policy spends 0.06 mean years below the reference point and ends at 41.1 biomass vs 0.00 years and 56.3–57.8 final biomass under precautionary/joint policies; fixed policy reports the highest total yield (478.3) because it harvests harder on the inflated survey index. Joint monitoring matches fixed yield with 2× monitoring cost; precautionary policy trades yield (435.1) for lower biomass risk. - Falling catchability: fixed survey ends at 83.2 biomass (357.3 yield), precautionary at 93.2 (228.9 yield), joint at 57.8 (456.0 yield, 2× cost). - Stable: all policies have 0 years below reference; fixed and joint ~456 total yield, precautionary 368.0 with higher final biomass (72.2). - Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
>
> Scope. Synthetic stock dynamics, deterministic catchability regimes and an idealized CPUE proxy; openMSE and real licensed surveys were not downloaded. The diagnostic shows an easier observation can look like biomass growth when catchability is assumed fixed; no real stock-management or fisheries claim follows. See docs/review.md (docs/review.md).
>
> Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated gate and release boundary. See [@fig:design], [@fig:results], [@fig:sensitivity] and [@fig:checks].
>
> Keywords: ecological governance; paired simulation; evidence registry; reproducibility
>
> This preprint reports controlled synthetic experiments. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source code and release: https://github.com/ActiveInferenceInstitute/gnn-domain-fisheries · Release v2026.12.23.1 (https://github.com/ActiveInferenceInstitute/gnn-domain-fisheries/releases/tag/v2026.12.23.1).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies` · `ecological governance` · `paired simulation` · `evidence registry`

## Methods

_No paper-specific methods have been summarized yet; see the abstract and the full text._

## Key Findings

_No paper-specific findings have been summarized yet; see the abstract and the full text._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-fisheries](https://github.com/ActiveInferenceInstitute/gnn-domain-fisheries)
- GitHub release: [v2026.12.23.1](https://github.com/ActiveInferenceInstitute/gnn-domain-fisheries/releases/tag/v2026.12.23.1)
- DOI: [10.5281/zenodo.25579918](https://doi.org/10.5281/zenodo.25579918)
- Artifact DOI: [10.5281/zenodo.25581605](https://doi.org/10.5281/zenodo.25581605)
- Zenodo record: [https://zenodo.org/records/25581605](https://zenodo.org/records/25581605)
- Verified local copy of the current edition: [gnn-domain-fisheries.pdf](gnn-domain-fisheries.pdf)
- Current PDF (Zenodo, version 2026.12.23): [gnn-domain-fisheries.pdf](https://zenodo.org/api/records/25581605/files/gnn-domain-fisheries.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: ad8e00f9251b2b2966ff1c2cb4600730beb86042bd1ee4afa89b10181d21022f

## Citation

> Daniel Ari Friedman (2026). *Fisheries and changing ecosystems: when should a manager buy a better survey?*. Zenodo. DOI: 10.5281/zenodo.25579918. URL: https://doi.org/10.5281/zenodo.25579918.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
