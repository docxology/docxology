<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 The city as coupled infrastructure: when should the bus fleet and the grid plan together?

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25579912-blue)](https://doi.org/10.5281/zenodo.25579912)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026CityAsCoupledInfrastructure282.html) · [2026 Review · 04:49:29](https://www.youtube.com/watch?v=az3BW3_ymPo&t=17369s)

## Abstract

> Context. Urban services increasingly couple across sectors: electric buses need charging power from a district grid, while grid operators need to know when charging demand will arrive. If each subsystem plans independently, service and peak demand may be worse than necessary; if they share information through delayed or absent links, coordination may redistribute benefits across routes and costs. A controlled co-simulation can test when joint planning helps and what it trades away.
>
> Approach. We couple an electric bus depot adapted from Study 09 transit (two routes, three buses per route, six 110 kWh buses, three 45 kW chargers) to the pinned Study 12 CityLearn two-building community-energy feeder and shared 220 kWh battery on a shared hourly clock, common weather/travel shocks and equal feasible bounds. Seven variants compare separate-no-links, routed-both-delay0/2/4, one-way link removals and centralized-full-info across three held-out weather years (365 service days per year, 1,095 days per variant, 7,665 day runs total).
>
> Findings. All 7,665 runs close energy balance (maximum residual 0.0), respect the three- charger cap and satisfy the message delay rule. Centralized scheduling cuts total missed trips from 3523 to 42 and mean peak demand from 228.2 to 220.2 kW versus separate control, while mean energy cost rises from 611.7 to 638.3 EUR/day. Routed delay-0 cuts missed trips to 514 and peak to 222.2 kW at 627.1 EUR/day. Delay is non-monotonic in this fixture: delay 2 hours performs better than delay 0 on missed trips (421 versus 514), while delay 4 hours degrades to 2141 missed trips. All missed trips occur on route B, the higher-energy 65 kWh route; route A has zero missed trips in every variant, and route B waiting falls from 23.846 to 0.275 min/passenger under centralization.
>
> Scope. One pinned CityLearn 2021 two-building scenario and a synthetic two-route electric bus adaptation; a deterministic three-year stress test, not a citywide, deployment or physical-district claim. Message delay is integer-hour staleness, not a network protocol simulation; central uses current coupled state without messages.
>
> Outlook. The coupled-city pilot provides a shared-clock, unit-checked contract for extending service and energy coupling to more routes, depots, chargers and district resources.
>
> Keywords: coupled infrastructure; electric bus depot; community energy; co-simulation; message delay; route equity; reproducibility
>
> This preprint reports controlled synthetic experiments. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source code and release: https://github.com/ActiveInferenceInstitute/gnn-domain-coupled-city · Release v2026.12.23.1 (https://github.com/ActiveInferenceInstitute/gnn-domain-coupled-city/releases/tag/v2026.12.23.1).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies` · `coupled infrastructure` · `transit` · `community energy` · `co-simulation` · `message delay` · `electric bus depot` · `message
delay` · `route equity`

## Methods

_No paper-specific methods have been summarized yet; see the abstract and the full text._

## Key Findings

_No paper-specific findings have been summarized yet; see the abstract and the full text._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-coupled-city](https://github.com/ActiveInferenceInstitute/gnn-domain-coupled-city)
- GitHub release: [v2026.12.23.1](https://github.com/ActiveInferenceInstitute/gnn-domain-coupled-city/releases/tag/v2026.12.23.1)
- DOI: [10.5281/zenodo.25579912](https://doi.org/10.5281/zenodo.25579912)
- Artifact DOI: [10.5281/zenodo.25579913](https://doi.org/10.5281/zenodo.25579913)
- Zenodo record: [https://zenodo.org/records/25579913](https://zenodo.org/records/25579913)
- Verified local copy of the current edition: [gnn-domain-coupled-city.pdf](gnn-domain-coupled-city.pdf)
- Current PDF (Zenodo, version 2026.12.23): [gnn-domain-coupled-city.pdf](https://zenodo.org/api/records/25579913/files/gnn-domain-coupled-city.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: ffc3e3b9dfd87b1b0463cacc5fb3e570a298d487a4848e606bc848162523147b

## Citation

> Daniel Ari Friedman (2026). *The city as coupled infrastructure: when should the bus fleet and the grid plan together?*. Zenodo. DOI: 10.5281/zenodo.25579912. URL: https://doi.org/10.5281/zenodo.25579912.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
