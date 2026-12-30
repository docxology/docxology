<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Transfer protection and headway regulation in stochastic transit networks

**Daniel Ari Friedman** (2026) · *Zenodo (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25247928-blue)](https://doi.org/10.5281/zenodo.25247928)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026GNNDomainTransit277.html) · [2026 Review · 04:44:09](https://www.youtube.com/watch?v=az3BW3_ymPo&t=17049s)

## Abstract

> Context. Holding a transit vehicle to protect a connecting transfer saves waiting time for arriving riders but delays everyone already aboard, while headway regulation can regularize service spacing at the cost of additional onboard time. We ask when a noisy successor forecast improves transfer-protection holds under capacity limits, whether headway holding offsets demand-induced bunching after a running-time shock, and how ledger boundaries change these answers.
>
> Approach. Two linked paired synthetic studies reuse common passenger and travel draws across policies within each matched world. In a capacity-constrained interchange, a transfer-aware rule that updates successor timing from a delayed message is compared with a nominal-headway rule; in a corridor with load-dependent dwell, headway holding is compared with timetable holding. The prospective protocol uses 512 paired labels per study under mechanism and stress settings, with a single-factor restoration diagnostic, alongside earlier development, held-out, independent-validation and exact-grid controls. Scores are passenger-seconds per interchange episode or corridor, with paired Monte Carlo standard errors computed from within-world differences.
>
> Findings. Under stress, transfer protection saved an estimated 4.336 passenger-seconds per interchange (paired standard error 1.164; n=512n = 512 pairs), winning 18 pairs, tying 493 and losing 1; restoring successor capacity increased the gain by 7.041 passenger-seconds (SE 2.040). On the corridor, the estimated gain from headway control under stress was −1,618 passenger-seconds per corridor (SE 225.1; 170 wins, 342 losses), indicating longer passenger journeys even though the proposed-minus-comparator change in mean absolute gap error was −84.47 seconds (SE 1.34). Restoring demand alone left the penalty in place (−1,477 passenger-seconds; SE 165.8). In ten development worlds, the mean ranking between transfer-aware and headway dispatch reversed at an unresolved-rider penalty of 823.1 seconds (7408/97408/9), with leave-one-out break-even estimates ranging from 249.5 to 3,391.3 seconds.
>
> Scope and limitations. All results come from controlled simulators with fixed walking time, synthetic forecast errors, no downstream vehicle response, and pairing-based uncertainty that quantifies Monte Carlo variation under the stated generators rather than field uncertainty. Exploratory sensitivity analyses were chosen after examining registered outcomes and reuse the same labels.
>
> Outlook. Next tests should calibrate successor forecasts and dwell responses on held-out service days and account for capacity, recovery service and passenger-group incidence before any deployment claim.
>
> This preprint reports controlled synthetic experiments. The supplementary sensitivity analyses reuse existing labels and are exploratory. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source repository: https://github.com/ActiveInferenceInstitute/gnn-domain-transit · Release v2026.12.23 (https://github.com/ActiveInferenceInstitute/gnn-domain-transit/releases/tag/v2026.12.23) · Zenodo record 25581855 (https://zenodo.org/records/25581855).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies`

## Methods

- **Transfer protection** — The dispatcher compares holding decisions based on a fixed gap to the next bus with decisions that update the expected gap from a noisy message.
- **Departure spacing** — One rule holds buses to the timetable. The other aims for a fixed interval after the previous departure, subject to the same limit on holding time.
- **Paired replication** — The preregistered replication tested each comparison on 512 new pairs of simulated worlds. A follow-up comparison restored one factor to its original value on those same pairs.

## Key Findings

- Under stress, forecast-based transfer protection saved 4.336 passenger-seconds per interchange (paired standard error 1.164). The policies tied in 493 of 512 pairs.
- Holding buses for regular spacing added an estimated 1,618 passenger-seconds per corridor episode under stress (paired standard error 225.1) even as departure gaps became more regular.
- The time penalty for holding buses to maintain regular gaps persisted when demand returned to its original level.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-transit](https://github.com/ActiveInferenceInstitute/gnn-domain-transit)
- GitHub release: [v2026.12.23](https://github.com/ActiveInferenceInstitute/gnn-domain-transit/releases/tag/v2026.12.23)
- DOI: [10.5281/zenodo.25247928](https://doi.org/10.5281/zenodo.25247928)
- Artifact DOI: [10.5281/zenodo.25581855](https://doi.org/10.5281/zenodo.25581855)
- Zenodo record: [https://zenodo.org/records/25581855](https://zenodo.org/records/25581855)
- Verified local copy of the current edition: [gnn-domain-transit-2026.12.23.pdf](gnn-domain-transit-2026.12.23.pdf)
- Historical local PDF: [gnn-domain-transit.pdf](https://raw.githubusercontent.com/docxology/docxology/main/papers/2026_GNNDomainTransit/gnn-domain-transit.pdf)
- Current PDF (Zenodo, version 2026.12.23): [gnn-domain-transit.pdf](https://zenodo.org/api/records/25581855/files/gnn-domain-transit.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: f2803c57fe099b17d840ddf5bcfc7b54393a211e26ed69637c78722b64762f1f

## Citation

> Daniel Ari Friedman (2026). *Transfer protection and headway regulation in stochastic transit networks*. Zenodo (preprint). DOI: 10.5281/zenodo.25247928. URL: https://doi.org/10.5281/zenodo.25247928.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
