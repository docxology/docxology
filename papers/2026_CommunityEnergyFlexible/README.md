<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Community energy and flexible demand: when do cooperating buildings create a new peak?

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25579646-blue)](https://doi.org/10.5281/zenodo.25579646)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026CommunityEnergyFlexibleDemand280.html) · [2026 Review · 04:45:51](https://www.youtube.com/watch?v=az3BW3_ymPo&t=17151s)

## Abstract

> Context. Rooftop solar, batteries and flexible cooling loads make buildings individually responsive, yet a shared feeder couples their decisions. When buildings coordinate through a common forecast, they may lower a coincident peak or, if the shared signal is stale or wrong, amplify it. Distinguishing these cases matters for whether coordination deserves trust under real communication limits.
>
> Approach. We build a deterministic paired stress test on two buildings from the pinned CityLearn v3.8.4 citylearn_challenge_2021 scenario, split into four chronological 8,760-hour weather-year blocks with Year 0 for development and Years 1-3 held out. A local controller, a threshold rule and a central model-predictive controller (MPC) receive identical battery, cooling-service and feeder bounds. Coordinating controllers share a 24-hour forecast perturbed by scaled raw CityLearn temperature-prediction error and by message delay that holds a stale anchor-hour forecast. Nine scenarios crossed with four years and three policies yield 108 runs.
>
> Findings. In the primary setting (raw error, no delay), MPC lowers mean annual peak demand to 180.9 kW from 193.6 kW for local control and 227.4 kW for the rule, and lowers mean energy cost to 76,878 EUR from 79,116 EUR, while curtailing 0.32% of annual cooling thermal demand on average. The ranking reverses under stress: with error scale 1.0 and 6 h delay, MPC peak is +14.0 kW above local in all three held-out years; with error scale 2.0 and zero delay it is +16.6 kW above local. All 108 runs satisfy hourly energy balance (maximum residual 2.84e-14), with zero comfort-bound violations and zero clipped actions.
>
> Scope. This is one two-building CityLearn scenario with a fixed synthetic tariff, discrete battery levels and a cooling-service bound (at least 95% of baseline hourly cooling thermal demand served), not an indoor-temperature model. The three held-out years are deterministic weather blocks, not a population sample. Forecast error and delay are explicit stress mechanics, not empirical forecast performance. No district, deployment or real smart-meter claim is made.
>
> Outlook. The result motivates forecast-reliability and staleness gates for coordinated demand response, paired field tests with independently metered feeders, and multi-building extensions that separate shared-signal error from physical coupling.
>
> Keywords: community energy; demand response; battery storage; model predictive control; forecast error; paired simulation; reproducibility
>
> This preprint reports controlled synthetic experiments. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source code and release: https://github.com/ActiveInferenceInstitute/gnn-domain-community-energy · Release v2026.12.23.2 (https://github.com/ActiveInferenceInstitute/gnn-domain-community-energy/releases/tag/v2026.12.23.2).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies` · `community energy` · `demand response` · `model predictive control` · `battery storage` · `forecast error` · `paired simulation`

## Methods

_No paper-specific methods have been summarized yet; see the abstract and the full text._

## Key Findings

_No paper-specific findings have been summarized yet; see the abstract and the full text._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-community-energy](https://github.com/ActiveInferenceInstitute/gnn-domain-community-energy)
- GitHub release: [v2026.12.23.2](https://github.com/ActiveInferenceInstitute/gnn-domain-community-energy/releases/tag/v2026.12.23.2)
- DOI: [10.5281/zenodo.25579646](https://doi.org/10.5281/zenodo.25579646)
- Artifact DOI: [10.5281/zenodo.25580517](https://doi.org/10.5281/zenodo.25580517)
- Zenodo record: [https://zenodo.org/records/25580517](https://zenodo.org/records/25580517)
- Verified local copy of the current edition: [gnn-domain-community-energy.pdf](gnn-domain-community-energy.pdf)
- Current PDF (Zenodo, version 2026.12.23): [gnn-domain-community-energy.pdf](https://zenodo.org/api/records/25580517/files/gnn-domain-community-energy.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 74124c48eb81171c838f368746a11f00deea6af4fee2962136fcce5fcae7b0d9

## Citation

> Daniel Ari Friedman (2026). *Community energy and flexible demand: when do cooperating buildings create a new peak?*. Zenodo. DOI: 10.5281/zenodo.25579646. URL: https://doi.org/10.5281/zenodo.25579646.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
