<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🐜 Social evidence in honeybee nest choice and adaptive foraging

**Daniel Ari Friedman** (2026) · *Zenodo (preprint)*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25247831-blue)](https://doi.org/10.5281/zenodo.25247831)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026GNNDomainBees270.html) · [2026 Review · 01:58:15](https://www.youtube.com/watch?v=az3BW3_ymPo&t=7095s)

## Abstract

> Honeybee colonies must combine social reports with noisy personal experience, and the same report can carry new information or merely repeat an older measurement. We ask two separate questions in paired synthetic worlds: does counting each founding inspection once improve timely physical quorum at a superior nest site when routes are unequal, and does discounting older nectar returns improve allocation after the rewarding patch changes? The first study compares a provenance-aware rule with a packet-averaging rule under correlated scout assessments, uneven route durations and physical quorum thresholds. The second compares discounted sentinel returns (retention 0.73) with cumulative returns while a hidden reward reversal changes which patch is rich. In a preregistered replication of 512 fresh paired worlds per study, counting distinct inspections under stress increased the fraction of swarms with timely quorum at the superior site by 0.02563 (paired SE 0.00703; 65 wins, 419 ties, 28 losses), and faster departures restored this gain to 0.03271 (SE 0.008698; restoration minus stress 0.00708, SE 0.002885). Discounting older returns under stress saved 0.4573 nectar units foregone per interval (paired SE 0.01499; 455 wins, 10 ties, 47 losses), and more frequent sampling increased the saving to 0.4869 (SE 0.01401; restoration minus stress 0.02953, SE 0.01182). An independent validation sample of 512 fresh worlds per study, reused across settings, reproduced positive stress gains in both studies, whereas most quorum comparisons tied and an earlier held-out closed-loop comparison was near zero (+0.00781, paired SE 0.01752). These simulations isolate two information problems—dependence among copied reports and obsolescence of past returns—rather than field performance. Provenance tags are observable in only one arm, lineage is fixed, and sentinel sampling omits depletion and communication feedback. Field experiments that mark founding visitors and independently time route changes or reward reversals are needed to test whether real colonies approximate either rule.
>
> This preprint reports controlled synthetic experiments. The supplementary sensitivity analyses reuse existing labels and are exploratory. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source repository: https://github.com/ActiveInferenceInstitute/gnn-domain-bees · Release v2026.12.23 (https://github.com/ActiveInferenceInstitute/gnn-domain-bees/releases/tag/v2026.12.23) · Zenodo record 25581147 (https://zenodo.org/records/25581147).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies`

## Methods

- **Nest inspection counts** — One rule averages every report. The other groups reports by the inspection that produced them before estimating site quality.
- **Foraging memory** — The model compares cumulative returns with a rule that discounts older returns. The outcome is nectar forgone per interval.
- **Paired replication** — The preregistered replication tested each comparison on 512 new pairs of simulated worlds. A follow-up comparison restored one factor to its original value on those same pairs.

## Key Findings

- Under stress, counting distinct inspections increased the fraction of timely quorums at the better site by 0.02563 (paired standard error 0.00703).
- Giving recent foraging returns greater weight saved 0.4573 nectar units per interval under stress (paired standard error 0.01499).
- More frequent sampling partly restored the benefit of discounting older returns.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-bees](https://github.com/ActiveInferenceInstitute/gnn-domain-bees)
- GitHub release: [v2026.12.23](https://github.com/ActiveInferenceInstitute/gnn-domain-bees/releases/tag/v2026.12.23)
- DOI: [10.5281/zenodo.25247831](https://doi.org/10.5281/zenodo.25247831)
- Artifact DOI: [10.5281/zenodo.25581147](https://doi.org/10.5281/zenodo.25581147)
- Zenodo record: [https://zenodo.org/records/25581147](https://zenodo.org/records/25581147)
- Verified local copy of the current edition: [gnn-domain-bees-2026.12.23.pdf](gnn-domain-bees-2026.12.23.pdf)
- Historical local PDF: [gnn-domain-bees.pdf](https://raw.githubusercontent.com/docxology/docxology/main/papers/2026_GNNDomainBees/gnn-domain-bees.pdf)
- Current PDF (Zenodo, version 2026.12.23): [gnn-domain-bees.pdf](https://zenodo.org/api/records/25581147/files/gnn-domain-bees.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 42155003c904f9bd48a6052ed9cb143d1c091e6576799ac5f505f056f32c652c

## Citation

> Daniel Ari Friedman (2026). *Social evidence in honeybee nest choice and adaptive foraging*. Zenodo (preprint). DOI: 10.5281/zenodo.25247831. URL: https://doi.org/10.5281/zenodo.25247831.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
