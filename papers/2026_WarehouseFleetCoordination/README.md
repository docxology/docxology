<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Warehouse fleet coordination: which local signal prevents congestion?

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25580578-blue)](https://doi.org/10.5281/zenodo.25580578)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026WarehouseFleetCoordinationWhich298.html) · [2026 Review · 04:56:27](https://www.youtube.com/watch?v=az3BW3_ymPo&t=17787s)

## Abstract

> Context. Warehouse fleet coordination: which local signal prevents congestion? This study addresses Which local signal prevents congestion? within the Active Inference Institute GNN program, field: Embodied logistics.
>
> Approach. - Seven main aisle cells (0–6) with one off-aisle passing bay (cell 7) adjacent to main cell 3. Two robots start at left/right ends and alternate endpoint deliveries (goal flips after each delivery) over a 120-tick horizon. - 48 seeded episodes × 3 policies = 144 episode rows. Same planner budget (2 joint evaluations/tick, 1-step lookahead) across policies: - reactive_no_intent: local occupancy only, moves one cell toward goal if free, never enters the bay; conflict → stay. - intent_sharing: broadcasts both goals, collision-free joint one-step planner; on head-on conflict the robot closer to the bay yields into it so the other passes. - central_reservation: identical full-information collision-free joint planner and reservation constraints as intent sharing. - Independent transition checker rejects same-cell and edge-swap transitions. - 7 tests, 5 evidence files (protocol, episode results, analysis, known-trial checks, report), deterministic replay manifest.
>
> Findings. - Gate passes: all 144 episodes collision-free; planner evaluations equal (2/tick); known smallest-aisle trial (start 0/6) intent collision-free with no deadlock/starvation; central reservation matches intent sharing on all episodes; reactive deadlock observed on the known trial. - Policy comparison (mean over 48 episodes): reactive_no_intent 0.00 deliveries, deadlock rate 1.000, 69.17 blocked moves/tick-starts (see report), tail delay 120. intent_sharing and central_reservation both deliver 33.75 (28.12 per 100 ticks), tail delay 8.00, mean cycle 7.04, deadlock 0.000, starvation 0.000, blocked moves 0.00, collisions 0. - Known trial (start 0/6): reactive 0 deliveries / deadlock 1 / tail 120; intent and central each 33 deliveries / deadlock 0 / starvation 0 / tail 8 / collisions 0. - Full tables: evidence/report.md (evidence/report.md), analysis.json (evidence/analysis.json).
>
> Scope. Synthetic one-aisle/two-robot geometry with endpoint deliveries; not a full warehouse MAPF benchmark. Intent sharing and central reservation use identical full information and deterministic one-step joint planning, so their equality means no extra central-reservation gain was found in this fixture (the gains over reactive local control persist). No deployment or calibrated movement/service claim follows. See docs/review.md (docs/review.md).
>
> Outlook. The verified pilot and manuscript provide a reproducible baseline for follow-up analyses under the stated gate and release boundary. See [@fig:design], [@fig:results], [@fig:sensitivity] and [@fig:checks].
>
> Keywords: embodied logistics; paired simulation; evidence registry; reproducibility
>
> This preprint reports controlled synthetic experiments. The source archive includes the public revision history, tests, study evidence and instructions for reproducing the results.
>
> Source code and release: https://github.com/ActiveInferenceInstitute/gnn-domain-warehouse · Release v2026.12.23 (https://github.com/ActiveInferenceInstitute/gnn-domain-warehouse/releases/tag/v2026.12.23).

## Keywords

`Generalized Notation Notation` · `active inference` · `reproducibility` · `simulation studies` · `embodied logistics` · `paired simulation` · `evidence registry`

## Methods

_No paper-specific methods have been summarized yet; see the abstract and the full text._

## Key Findings

_No paper-specific findings have been summarized yet; see the abstract and the full text._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/gnn-domain-warehouse](https://github.com/ActiveInferenceInstitute/gnn-domain-warehouse)
- GitHub release: [v2026.12.23](https://github.com/ActiveInferenceInstitute/gnn-domain-warehouse/releases/tag/v2026.12.23)
- DOI: [10.5281/zenodo.25580578](https://doi.org/10.5281/zenodo.25580578)
- Artifact DOI: [10.5281/zenodo.25580579](https://doi.org/10.5281/zenodo.25580579)
- Zenodo record: [https://zenodo.org/records/25580579](https://zenodo.org/records/25580579)
- Verified local copy of the current edition: [gnn-domain-warehouse.pdf](gnn-domain-warehouse.pdf)
- Current PDF (Zenodo, version 2026.12.23): [gnn-domain-warehouse.pdf](https://zenodo.org/api/records/25580579/files/gnn-domain-warehouse.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: 777ac5c7dac351336eb8fe1e2ce3003c8ff86d5764cc085499724f984123ff71

## Citation

> Daniel Ari Friedman (2026). *Warehouse fleet coordination: which local signal prevents congestion?*. Zenodo. DOI: 10.5281/zenodo.25580578. URL: https://doi.org/10.5281/zenodo.25580578.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
