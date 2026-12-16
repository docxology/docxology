# GNN source review for December 16, 2026

The release review started with 56 open items. The [frozen matching report](https://github.com/docxology/docxology/blob/5d019cc337c48ecbff746a63f940f2b09d0d4274/reports/paired_publications_2026-12-16.json) records the editions under review. The [pairing ledger](../data/paired-publication-decisions.json) retains the evidence and decision for each tag.

| Items | Count | Outcome |
|---|---:|---|
| Repository classifications | 12 | The owner approved each repository for the [software catalog](../pages/SOFTWARE.md). |
| Preprint matches | 12 | Each versioned PDF matches its deposited file and tagged source. Each work has its own citation DOI. |
| Earlier core GNN tags | 27 | Keep as version history under work 168. The new edition supersedes these matches. |
| Current core GNN software | 1 | The [software deposit](https://zenodo.org/records/25306355) contains a 50-page manuscript. Preserve both editions under the existing work. |
| Source observations | 4 | Review the Institute account, both Zenodo searches and the Europe PMC outage individually. |

## Preprint records

| Work | Repository | Citation DOI | PDF edition | Pages |
|---:|---|---|---|---:|
| [266](../papers/2026_GNNResearch/) | [gnn-research](https://github.com/ActiveInferenceInstitute/gnn-research) | [10.5281/zenodo.25247793](https://doi.org/10.5281/zenodo.25247793) | [10.5281/zenodo.25247794](https://doi.org/10.5281/zenodo.25247794) | 21 |
| [267](../papers/2026_GNNBenchmarks/) | [gnn-benchmarks](https://github.com/ActiveInferenceInstitute/gnn-benchmarks) | [10.5281/zenodo.25247819](https://doi.org/10.5281/zenodo.25247819) | [10.5281/zenodo.25247820](https://doi.org/10.5281/zenodo.25247820) | 22 |
| [268](../papers/2026_GNNDomainAnts/) | [gnn-domain-ants](https://github.com/ActiveInferenceInstitute/gnn-domain-ants) | [10.5281/zenodo.25247914](https://doi.org/10.5281/zenodo.25247914) | [10.5281/zenodo.25247915](https://doi.org/10.5281/zenodo.25247915) | 22 |
| [269](../papers/2026_GNNDomainAstronomy/) | [gnn-domain-astronomy](https://github.com/ActiveInferenceInstitute/gnn-domain-astronomy) | [10.5281/zenodo.25247907](https://doi.org/10.5281/zenodo.25247907) | [10.5281/zenodo.25247908](https://doi.org/10.5281/zenodo.25247908) | 22 |
| [270](../papers/2026_GNNDomainBees/) | [gnn-domain-bees](https://github.com/ActiveInferenceInstitute/gnn-domain-bees) | [10.5281/zenodo.25247831](https://doi.org/10.5281/zenodo.25247831) | [10.5281/zenodo.25247832](https://doi.org/10.5281/zenodo.25247832) | 27 |
| [271](../papers/2026_GNNDomainCaseLaw/) | [gnn-domain-case-law](https://github.com/ActiveInferenceInstitute/gnn-domain-case-law) | [10.5281/zenodo.25247935](https://doi.org/10.5281/zenodo.25247935) | [10.5281/zenodo.25247936](https://doi.org/10.5281/zenodo.25247936) | 27 |
| [272](../papers/2026_GNNDomainCausalDiscovery/) | [gnn-domain-causal-discovery](https://github.com/ActiveInferenceInstitute/gnn-domain-causal-discovery) | [10.5281/zenodo.25247922](https://doi.org/10.5281/zenodo.25247922) | [10.5281/zenodo.25247923](https://doi.org/10.5281/zenodo.25247923) | 22 |
| [273](../papers/2026_GNNDomainMusic/) | [gnn-domain-music](https://github.com/ActiveInferenceInstitute/gnn-domain-music) | [10.5281/zenodo.25247866](https://doi.org/10.5281/zenodo.25247866) | [10.5281/zenodo.25247867](https://doi.org/10.5281/zenodo.25247867) | 27 |
| [274](../papers/2026_GNNDomainProofRepair/) | [gnn-domain-proof-repair](https://github.com/ActiveInferenceInstitute/gnn-domain-proof-repair) | [10.5281/zenodo.25247850](https://doi.org/10.5281/zenodo.25247850) | [10.5281/zenodo.25247851](https://doi.org/10.5281/zenodo.25247851) | 26 |
| [275](../papers/2026_GNNDomainReplicationDesign/) | [gnn-domain-replication-design](https://github.com/ActiveInferenceInstitute/gnn-domain-replication-design) | [10.5281/zenodo.25247846](https://doi.org/10.5281/zenodo.25247846) | [10.5281/zenodo.25247847](https://doi.org/10.5281/zenodo.25247847) | 27 |
| [276](../papers/2026_GNNDomainSupplyChains/) | [gnn-domain-supply-chains](https://github.com/ActiveInferenceInstitute/gnn-domain-supply-chains) | [10.5281/zenodo.25247895](https://doi.org/10.5281/zenodo.25247895) | [10.5281/zenodo.25247896](https://doi.org/10.5281/zenodo.25247896) | 22 |
| [277](../papers/2026_GNNDomainTransit/) | [gnn-domain-transit](https://github.com/ActiveInferenceInstitute/gnn-domain-transit) | [10.5281/zenodo.25247928](https://doi.org/10.5281/zenodo.25247928) | [10.5281/zenodo.25247929](https://doi.org/10.5281/zenodo.25247929) | 28 |

## Source observations

The Institute account still lists 78 public repositories. Its update timestamp changed. The two Zenodo queries originally returned 157 exact-name and 247 ORCID-linked records. The [refreshed inventory](public_source_inventory_2026-12-16.json) includes one more record in each search. [Categorical GNN](https://zenodo.org/records/25308160) is software and has its own repository entry.

The [earlier successful Europe PMC inventory](https://github.com/docxology/docxology/blob/fded1dd445e8ea6541719276506d5f4f3f319084/reports/public_source_inventory_2026-12-16.json) recorded ten results. The later [live search](public_source_snapshot_2026-12-16.json) failed. The site identifies the last verified observation, and the failed check stays visible to the release verifier.

The [observation ledger](../data/public-source-observation-decisions.json) binds the review to the previous and current facts. The [current review](public_source_review_2026-12-16.md) reports the final dispositions.
