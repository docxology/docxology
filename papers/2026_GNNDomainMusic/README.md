<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Timing and tonal inference in changing musical ensembles

**Daniel Ari Friedman** (2026) · *Zenodo (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25247866-blue)](https://doi.org/10.5281/zenodo.25247866)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026GNNDomainMusic273.html) · [2026 Review · 02:35:05](https://www.youtube.com/watch?v=az3BW3_ymPo&t=9305s)

## Abstract

> Musical ensembles must infer a shared beat and tonal center from observations that arrive late, drop out, or become obsolete after an abrupt change. We asked whether dating a cue by its emission beat rather than its arrival beat improves next-beat tempo forecasts under delay, cue loss, and tempo shock, and whether discounting older pitch-class evidence improves tonal-center inference after an unannounced modulation. An earlier closed-loop control asked when role cues improve leadership estimates without improving timing forecasts.
>
> All analyses use seeded synthetic worlds; no human performance data are analyzed. In the original development control with ten seeds per ensemble size, a switching filter assigned higher probability to the simulated leader when cues were visible (0.772 versus 0.536 in duets; 0.702 versus 0.364 in quartets) but did not reliably reduce next-onset error. In two preregistered studies with 512 fresh paired worlds each, the primary stress estimates favored emission-dated cue weighting for tempo forecasting (mean gain 0.7376 ms of next-beat period error, paired SE 0.02539; 470 wins, 42 losses, 0 ties) and leaky tonal evidence for harmonic inference (gain 0.1003 of chord events, paired SE 0.008685; 351 wins, 19 ties, 142 losses). Independent validation on another 512 fresh labels per study reproduced the directions (stress gains 0.6524 ms, SE 0.02364; and 0.09489, SE 0.009469). In a 128-world held-out closed-loop comparison, emission-dated control changed mean spread by only −0.01579 ms (paired SE 0.01222; 65 favorable, 49 adverse, 14 ties) and did not shorten recovery.
>
> The evidence is limited to the specified simulators, metrics, and parameter ranges. The advantages are conditional; role probabilities are not causal leadership estimates, and neither study tests human performers. A performance experiment that varies emission and receipt timing independently, and a listening study that separates true modulations from brief chromatic excursions, would provide the needed tests.
>
> This preprint reports controlled synthetic experiments. The supplementary sensitivity analyses reuse existing labels and are exploratory. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source repository: https://github.com/ActiveInferenceInstitute/gnn-domain-music · Release v2026.12.23.1 (https://github.com/ActiveInferenceInstitute/gnn-domain-music/releases/tag/v2026.12.23.1) · Zenodo record 25580694 (https://zenodo.org/records/25580694).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies`

## Methods

- **Cue timing** — Both forecasts use only delivered reports. They differ in whether the age of a cue is measured in beats since emission or since delivery.
- **Key identification** — The author compares cumulative pitch evidence with a rule that discounts earlier chords when estimating the current major key.
- **Paired replication** — The preregistered replication tested each comparison on 512 new pairs of simulated worlds. A follow-up comparison restored one factor to its original value on those same pairs.

## Key Findings

- Under stress, measuring cue age from emission reduced beat period error by 0.7376 milliseconds (paired standard error 0.02539).
- Discounting older pitch evidence reduced the fraction of incorrect key assignments by 0.1003 under stress (paired standard error 0.008685).
- Cleaner pitch observations nearly doubled the advantage of discounting older evidence.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-music](https://github.com/ActiveInferenceInstitute/gnn-domain-music)
- GitHub release: [v2026.12.23.1](https://github.com/ActiveInferenceInstitute/gnn-domain-music/releases/tag/v2026.12.23.1)
- DOI: [10.5281/zenodo.25247866](https://doi.org/10.5281/zenodo.25247866)
- Artifact DOI: [10.5281/zenodo.25580694](https://doi.org/10.5281/zenodo.25580694)
- Zenodo record: [https://zenodo.org/records/25580694](https://zenodo.org/records/25580694)
- Verified local copy of the current edition: [gnn-domain-music-2026.12.23.1.pdf](gnn-domain-music-2026.12.23.1.pdf)
- Historical local PDF: [gnn-domain-music.pdf](https://raw.githubusercontent.com/docxology/docxology/main/papers/2026_GNNDomainMusic/gnn-domain-music.pdf)
- Current PDF (Zenodo, version 2026.12.23.1): [gnn-domain-music.pdf](https://zenodo.org/api/records/25580694/files/gnn-domain-music.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 6cdcf70be9f2c39491d40810ba964a9b13b1258af084afdfc1224b5f36e7bede

## Citation

> Daniel Ari Friedman (2026). *Timing and tonal inference in changing musical ensembles*. Zenodo (preprint). DOI: 10.5281/zenodo.25247866. URL: https://doi.org/10.5281/zenodo.25247866.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
