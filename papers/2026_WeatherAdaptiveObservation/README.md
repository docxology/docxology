<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Weather and adaptive observation: where would one more measurement help most?

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25579884-blue)](https://doi.org/10.5281/zenodo.25579884)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026WeatherAdaptiveObservationWhere291.html) · [2026 Review · 02:06:56](https://www.youtube.com/watch?v=az3BW3_ymPo&t=7616s)

## Abstract

> Context. Weather and adaptive observation: where would one more measurement help most? This study addresses Where would one more measurement help most? within the Active Inference Institute GNN program, field: Earth systems.
>
> Approach. - Synthetic 6×6 reanalysis-like field over three years (2019 development; 2020–2021 held out), 365 days/year, seeded AR/advection evolution with deterministic storm-day noise. - Persistence prior with dynamic per-cell volatility scale and Gaussian spatial covariance kernel; observations reveal 4 cells/day and update the full grid by exact Gaussian conditioning. - Policies under identical 4-cell budget: uniform, max_variance (largest error scale), ensemble_sensitivity (largest integrated covariance row sum), plus 0-observation persistence baseline. Score: mean cell log score and MSE, with a rare-regime top-decile subset.
>
> Findings. - 4,380 daily rows; dev/eval years disjoint; all three observation policies use exactly 4 cells/day; persistence baseline has 0 obs; forecasts finite; rare held-out days present. - Held-out means (lower log score/MSE better): uniform 0.65174 / 0.22924; max-variance 0.57733 / 0.19677; ensemble-sensitivity 0.63882 / 0.21220; persistence 0.68055 / 0.18739. - Max-variance beats uniform log score by −0.0744 (lower on 506/730 days) and in rare regime by −0.1013. Ensemble sensitivity beats uniform only slightly overall (−0.0129) and is worse in the rare regime (+0.0258). - Nuance: persistence has lower MSE than the observation policies even though its log score is worse overall; in the rare regime persistence has the best log score (1.040 vs 1.191 max-variance). The result demonstrates the score/regime dependence rather than uniform superiority. - Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
>
> Scope. Synthetic spatial field and Gaussian forecast model; WeatherBench 2 and physical station data were not downloaded. Rare regime is a synthetic top-decile change set. No sensor deployment or physical weather claim follows. See docs/review.md (docs/review.md).
>
> Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated gate and release boundary. See [@fig:design], [@fig:results], [@fig:sensitivity] and [@fig:checks].
>
> Keywords: earth systems; paired simulation; evidence registry; reproducibility
>
> This preprint reports controlled synthetic experiments. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source code and release: https://github.com/ActiveInferenceInstitute/gnn-domain-weather · Release v2026.12.23 (https://github.com/ActiveInferenceInstitute/gnn-domain-weather/releases/tag/v2026.12.23).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies` · `earth systems` · `paired simulation` · `evidence registry`

## Methods

_No paper-specific methods have been summarized yet; see the abstract and the full text._

## Key Findings

_No paper-specific findings have been summarized yet; see the abstract and the full text._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-weather](https://github.com/ActiveInferenceInstitute/gnn-domain-weather)
- GitHub release: [v2026.12.23](https://github.com/ActiveInferenceInstitute/gnn-domain-weather/releases/tag/v2026.12.23)
- DOI: [10.5281/zenodo.25579884](https://doi.org/10.5281/zenodo.25579884)
- Artifact DOI: [10.5281/zenodo.25579885](https://doi.org/10.5281/zenodo.25579885)
- Zenodo record: [https://zenodo.org/records/25579885](https://zenodo.org/records/25579885)
- Verified local copy of the current edition: [gnn-domain-weather.pdf](gnn-domain-weather.pdf)
- Current PDF (Zenodo, version 2026.12.23): [gnn-domain-weather.pdf](https://zenodo.org/api/records/25579885/files/gnn-domain-weather.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 6f0ca2944a13cd816a2634d3e1fd6766ae4c71c7549c18f13a7435d6df79417c

## Citation

> Daniel Ari Friedman (2026). *Weather and adaptive observation: where would one more measurement help most?*. Zenodo. DOI: 10.5281/zenodo.25579884. URL: https://doi.org/10.5281/zenodo.25579884.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
