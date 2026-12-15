# Publication evidence reviewed on December 15, 2026

The [frozen scan](https://github.com/docxology/docxology/blob/a355f6d96894cad26d11137e1dc3526066ebb109/reports/paired_publications_2026-12-15.json) contains 544 GitHub releases, 238 Zenodo records and 1,202 candidate relationships. The [classified scan](paired_publications_2026-12-15.json) uses those same observations. The [Zenodo audit](zenodo_uncataloged_2026-12-15.json) retains the two documented version-specific citation exceptions.

## How the release decisions were made

The [decision ledger](../data/paired-publication-decisions.json) records each candidate, source blob, edition digest and rationale. A second Codex reviewer checked the proposed dispositions and the corrections to proposed folder names. The scope is public catalog curation. No scientific replication or personal endorsement is implied.

| Outcome for the 667 earlier ambiguous matches | Count | Evidence used |
| --- | ---: | --- |
| Reject a cross-project match or incidental reference | 400 | Compare the project identifier, creators, title and linked release. A citation to another Line project or a prefix shared with a template repository cannot establish a release. |
| Retain version history | 231 | The repository matches, but the selected deposit belongs to another release. |
| Accept a specific association | 27 | Match the PDF bytes, deposited source tree or archive tag and commit. A software ZIP alone establishes no manuscript edition. |
| Restore an existing decision | 9 | The R89 candidates and normalized records match the [original December 11 observation](https://github.com/docxology/docxology/blob/3a654f2fd06a3e6a9e9b851573a8b38e11e436e1/reports/paired_publications_2026-12-11.json). Keep its actor, date and rejection. |

Review covered 268 candidate releases, 46 PDF comparisons and 32 archive commit checks. Two Line records (24124417 and 24124419) use the public projection of related identifiers. The ledger preserves both digests and the file comparison for each. A file change requires another review.

Ten additional dispositions cover the earlier strong matches and the four metadata changes that affect older receipts. The 283 new decision groups cover 668 pairs in total. They include 92 explicit supersessions. Six earlier template matches are now rejected because the deposit identifies a separate project. The GNN v5.0.3 match now represents version history. All earlier apply receipts retain their original scope.

## Citations and selected editions

- [Active Inference Skills](https://doi.org/10.5281/zenodo.25216383) is entry 263. The [versioned deposit](https://zenodo.org/records/25216384) supplies the 0.4.0 article. Its [source revision](https://github.com/ActiveInferenceInstitute/aii-active-inference-skills/commit/472c77a40b751349e09583bae328e5879249ee55) and the earlier software release have separate identities.
- [Active Computeference](https://doi.org/10.5281/zenodo.25071358) pairs its [manuscript PDF](https://zenodo.org/records/25091625) with a separate [software archive](https://zenodo.org/records/25071355). The [OPH manuscript](https://zenodo.org/records/25090846) now uses the coauthored 100-page version 0.3.0.
- The Line Set and Violet Line use the registry titles while preserving their original citation keys. Earlier texts and figures remain in source custody. The selected Ento-Linguistics manuscript is the [1.3.1 PDF](https://zenodo.org/records/23287623).
- The CogSecSkills PDF is version 1.0.0. Version 1.8.0 identifies its software deposit. For Observers Are All You Need, the r2065 GitHub PDF remains available. The duplicate upload removed by Zenodo is recorded only as historical evidence.
- The DOI audit uses the first bibliography row for a shared folder. It distinguishes individual contributions from their containing publications. The revised bibliography, paper DOI fields and software links contain 400 distinct registered identifiers, checked through DataCite (364) and Crossref (36). Registration does not guarantee access to a publisher page.
- The [edition audit](../data/paper-editions.json) identifies 242 current local PDFs. Eight other entries have no verified open PDF and eight represent other formats or contributions without a standalone PDF. The [Springer chapter](https://link.springer.com/chapter/10.1007/978-3-032-16955-6_11) uses the publisher abstract for its method and simulation summary.

## Public observations

The [snapshot](public_source_snapshot_2026-12-15.json) and [source inventory](public_source_inventory_2026-12-15.json) are separate checks. All 21 snapshot probes succeeded. The inventory retains four unavailable or incomplete sources. The [review](public_source_review_2026-12-15.md) binds decisions to the original and current observations. The [Institute directory](https://activeinference.institute/structure/scientific-advisory-board/) listed 26 current entries. The separately announced 82 members refer to 2027.

The [link triage](external_links_triage_2026-12-15.md) distinguishes a verified DOI registration from a successful page request. Access blocks remain visible. Published titles, attributed decisions, archived text and evidence quotations retain their source spellings.

## Follow-up on three historical research questions

Keep the original identifiers and the limits on interpretation. The following public sources still leave gaps as of December 15.

- For #15, the [evaluation record](https://github.com/docxology/markdown_decision_process/blob/1011bf9ee9e80d35827faccaa13209c8c127ecf6/docs/manuscript/EVALUATION_EVIDENCE.md#L8-L39) lacks the original model checkpoint, splits, participant records and statistical analysis. Retain the [deposited version](https://zenodo.org/records/17244387) without reinstating the withdrawn claims.
- For #34, the [revision notes](https://github.com/docxology/ActiveACO/blob/0aedc3c5d7e21ad5e9e4d78ca5992e2b7d6109ae/PAPER_REVISION.md#L7-L16) leave the historical graph membership unresolved. Section 4.1 and Table 1 of the [paper](https://arxiv.org/abs/2408.09548) describe different sample counts. Later graph labels cannot establish the original denominator.
- For #179, the [run record](https://github.com/docxology/blake/blob/6641a88cd5af96f7943d34dcf0f1f9f8db92e89c/docs/run-membership-20261105.json#L81-L86) still cannot identify the six items behind the earlier 156 versus 162 counts. The [publication manifest](https://github.com/docxology/blake/blob/6641a88cd5af96f7943d34dcf0f1f9f8db92e89c/publication.json#L1-L22) confirms [paper 0.5.0](https://zenodo.org/records/23921364). The software follows its own version sequence.

## Supplementary profile links

The [PhilPeople publication list](https://philpeople.org/profiles/daniel-ari-friedman/publications) and [DBLP XML export](https://api.dblp.org/v1/pid/346/2173.xml) were available when the profile probes were incomplete. DBLP identifies the ORCID as inferred. The [Semantic Scholar author search](https://api.semanticscholar.org/graph/v1/author/search?query=Daniel%20Ari%20Friedman&fields=name,url,externalIds,paperCount&limit=10) returned three candidates. Keep the search link and avoid combining their counts. The [ResearchGate lab](https://www.researchgate.net/lab/Active-Inference-Institute-Daniel-Ari-Friedman) is a separate organizational page. These checks leave the original inventory results intact.

## Entries without a standalone DOI

A second title and identifier search across Crossref and DataCite found no standalone citation DOI for the 17 entries without one. The following sources clarify several close matches.

| Entry | Source | Decision |
| --- | --- | --- |
| #28 | [Book record](https://api.crossref.org/works/10.22350/9786552721280) | The ISBN identifies the edited volume. Retain the chapter's publisher link. |
| #44 | [TASCHEN edition](https://www.taschen.com/en/limited-editions/art/62141/on-nfts-the-hard-code-edition/) | ISBN 978-3-8365-9970-2 identifies the book containing the Curio Cards contribution. |
| #71, #79, #89 | [Narrative Information Ecosystems PDF](https://uploads-ssl.webflow.com/5fbe735a83a32b715dac6a28/61ba304e6e77f3eb38a816b4_NIE.pdf) | The reported size and ETag for #79 match the local file's size and MD5. The available publisher copies of #71 and #89 differ from the archived files. Preserve their local editions. |
| #93 | [Stanford permanent URL](https://purl.stanford.edu/pb813wm1484) | Retain the dissertation's own persistent identifier. |
| #155, #157 | [Science issue](https://www.jstor.org/stable/i24744260) and [later feature](https://www.science.org/doi/10.1126/science.abg0904) | The contributions appear within larger publications. Keep the individual titles and the issue or feature locator. |
| #230 | [PhilPapers MUEFOC](https://philpapers.org/rec/MUEFOC) and [supplement metadata](https://api.datacite.org/dois/10.5281/zenodo.23719196) | The related Observers Are All You Need deposit is a separate paper. |
| #261 | [Software deposit](https://api.datacite.org/dois/10.5281/zenodo.24636916) | Cite the manuscript using its GitHub release. The DOI identifies the software source. |

The two video series (#2 and #6), playbook (#78) and courses (#83 and #87) keep their existing web references. The two author-held contributions (#163 and #164) have no verified public landing page. The [publisher archive](https://cranialacademy.org/cranial-letter/) requires membership.
