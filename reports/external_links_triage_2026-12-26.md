# External Link Triage

Scoped network-link triage for public-facing repository hubs.

- Source report: `reports/external_links_2026-12-26.json`
- Checked URLs: 1532
- OK: 876
- Warnings: 656
- Same record, work or query: 23
- Related context only: 4
- Without a checked alternative: 629

External alternatives require a successful GET in this scan. The site-hosted PhilPeople snapshot is checked against its reviewed content hash. The original warnings remain visible. See the [access directory](../discovery.html#access-alternatives) for limits and full texts.

## Categories

| Category | Count | Meaning |
| --- | ---: | --- |
| `bot-protected-or-rate-limited` | 396 | Likely blocks automated checks; verify manually before replacing. |
| `ok` | 876 | Returned a 2xx/3xx response. |
| `timeout` | 3 | Timed out under the bounded checker timeout. |
| `upstream-transient` | 6 | Server-side outage or temporary upstream failure. |
| `verified-via-doi-registry` | 251 | DOI landing page returned 403/429, but the doi.org handle registry confirms the DOI is registered; the page itself is unverified. |

## bot-protected-or-rate-limited

| Status | URL | Alternative | Sources |
| ---: | --- | --- | --- |
| 202 | <https://dblp.org/pid/346/2173.html> | Review required | discovery.html, pages/DISCOVERY.md, pages/LINKS.md |
| 403 | <https://europepmc.org/search?query=AUTH:%22Daniel%20Ari%20Friedman%22> | [Live exact author results (JSON)](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=AUTH%3A%22Daniel%20Ari%20Friedman%22&format=json&pageSize=10) (record) · [Source notes](../discovery.html#access-a9979980a080) | discovery.html, pages/DISCOVERY.md, pages/LINKS.md |
| 429 | <https://github.com/docxology/bond-quantum_of_solace> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/bond-quantum_of_solace#software> | Review required | software.html |
| 429 | <https://github.com/docxology/bond-skyfall> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/bond-skyfall#software> | Review required | software.html |
| 429 | <https://github.com/docxology/bond-spectre> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/bond-spectre#software> | Review required | software.html |
| 429 | <https://github.com/docxology/bond-the_living_daylights> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/bond-the_living_daylights#software> | Review required | software.html |
| 429 | <https://github.com/docxology/bond-the_man_with_the_golden_gun> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/bond-the_man_with_the_golden_gun#software> | Review required | software.html |
| 429 | <https://github.com/docxology/bond-the_spy_who_loved_me> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/bond-the_spy_who_loved_me#software> | Review required | software.html |
| 429 | <https://github.com/docxology/bond-the_world_is_not_enough> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/bond-the_world_is_not_enough#software> | Review required | software.html |
| 429 | <https://github.com/docxology/bond-thunderball> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/bond-thunderball#software> | Review required | software.html |
| 429 | <https://github.com/docxology/bond-tomorrow_never_dies> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/bond-tomorrow_never_dies#software> | Review required | software.html |
| 429 | <https://github.com/docxology/bond-utilities> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/bond-utilities#software> | Review required | software.html |
| 429 | <https://github.com/docxology/bond-you_only_live_twice> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/bond-you_only_live_twice#software> | Review required | software.html |
| 429 | <https://github.com/docxology/bond/releases/tag/v1.0.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/cascadia> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/cascadia#software> | Review required | software.html |
| 429 | <https://github.com/docxology/coasys> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/coasys#software> | Review required | software.html |
| 429 | <https://github.com/docxology/codomyrmex> | Review required | domain-computational.html, pages/DOMAINS.md, pages/SOFTWARE.md |
| 429 | <https://github.com/docxology/codomyrmex#software> | Review required | software.html |
| 429 | <https://github.com/docxology/codomyrmex/releases/tag/v1.3.1> | Review required | domain-computational.html, pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/cognitive-engine> | Review required | domain-cognitive-security.html, pages/DOMAINS.md, pages/SOFTWARE.md |
| 429 | <https://github.com/docxology/cognitive-engine#software> | Review required | software.html |
| 429 | <https://github.com/docxology/cognitive_case_diagrams> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/cognitive_case_diagrams#software> | Review required | software.html |
| 429 | <https://github.com/docxology/cognitive_case_diagrams/releases/tag/v2.7.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/cognitive_integrity> | Review required | cognitive-security.html, pages/SOFTWARE.md, questions.html |
| 429 | <https://github.com/docxology/cognitive_integrity#software> | Review required | software.html |
| 429 | <https://github.com/docxology/cohereants> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/cohereants#software> | Review required | software.html |
| 429 | <https://github.com/docxology/cohereants/releases/tag/v1.0.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/coherence-lattice> | Review required | repositories-forks.html |
| 429 | <https://github.com/docxology/continuable-intelligence-mathematical-results> | Review required | repositories-forks.html |
| 429 | <https://github.com/docxology/copper_line> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/copper_line#software> | Review required | software.html |
| 429 | <https://github.com/docxology/copper_line/releases/tag/v0.3.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/course> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/course#software> | Review required | software.html |
| 429 | <https://github.com/docxology/covid19-forecast-hub> | Review required | repositories-forks.html |
| 429 | <https://github.com/docxology/crescent-city> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/crescent-city#software> | Review required | software.html |
| 429 | <https://github.com/docxology/crescent-city-intel> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/crescent-city-intel#software> | Review required | software.html |
| 429 | <https://github.com/docxology/crescent-city-intel/releases/tag/v3.3.1> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/crescent-city/releases/tag/v0.2.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/crescent_city> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/crescent_city#software> | Review required | software.html |
| 429 | <https://github.com/docxology/crescent_city/releases/tag/v1.0.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/csa-site> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/csa-site#software> | Review required | software.html |
| 429 | <https://github.com/docxology/curriculum> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/curriculum#software> | Review required | software.html |
| 429 | <https://github.com/docxology/curriculum/releases/tag/0.1> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/daf-jev> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/daf-jev#software> | Review required | software.html |
| 429 | <https://github.com/docxology/daf-jev/releases/tag/release-2026-11-04> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/daf-jev/releases/tag/v0.7.2> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/daf-okn> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/daf-okn#software> | Review required | software.html |
| 429 | <https://github.com/docxology/daf-okn/releases/tag/release-2026-11-04> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/davis-ca-intel> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/davis-ca-intel#software> | Review required | software.html |
| 429 | <https://github.com/docxology/democreate> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/democreate#software> | Review required | software.html |
| 429 | <https://github.com/docxology/democreate/releases/tag/v0.6.2> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/dicklesworthstone_meta_operator> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/dicklesworthstone_meta_operator#software> | Review required | software.html |
| 429 | <https://github.com/docxology/dicklesworthstone_meta_operator/releases/tag/v0.2.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/docxology> | Review required | CITATION.cff, cite-verify.html, codemeta.json |
| 429 | <https://github.com/docxology/docxology#software> | Review required | software.html |
| 429 | <https://github.com/docxology/docxology-art> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/docxology-art#software> | Review required | software.html |
| 429 | <https://github.com/docxology/docxology/blob/aa9414a6a8d29f024c68b79d5f9a4edae5168375/papers/2026_FourCast/full_text.md> | Review required | updates.html |
| 429 | <https://github.com/docxology/docxology/blob/d16205bec8d0907cfc429c9c8bb6ef7c4e12c4ad/reports/paired_publications_2026-08-07.json> | Review required | updates.html |
| 429 | <https://github.com/docxology/docxology/blob/d16205bec8d0907cfc429c9c8bb6ef7c4e12c4ad/reports/paired_publications_2026-09-07.json> | Review required | updates.html |
| 429 | <https://github.com/docxology/docxology/issues> | Review required | codemeta.json |
| 429 | <https://github.com/docxology/docxology/releases/tag/v2026.12.09.6> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers> | Review required | llms.txt |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2023_AIAccountability> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2023_AccountActiveInference> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2023_CognitiveSovereignty> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2023_GuidedTourMinds> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2023_HoneyBeeGeneExpression> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2023_SinglePheromone> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2023_VariationalSynthesis> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2024_AII_v2> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2024_BlattodeaDiversity> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2024_CurioCards> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2024_DigitalTwins> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2024_FarmWorks> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2024_FederatedInference> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2024_ImageMemeResearch> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2024_InfiniteImaginarium> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2024_MathArtBlake> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2024_OntologySUMO> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2024_PaleolithicRockstars> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2024_PopulationSearch> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2024_QuantumDreams> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2024_SensemakingFederation> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2024_SharedProtentions> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2025_5thSymposium> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2025_AII_v3> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2025_AccessibilityActiveInference> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2025_AgentAndNiche> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2025_AntStack> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2025_AntStackComplexity> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2025_AuBI> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2025_CEREBRUM> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2025_CognitiveArtScience> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2025_ConsciousnessAnts> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2025_DiscoveryEngine> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2025_EvoJump> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2025_MDKV> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2025_MarkdownDecisionProcess> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2025_OnTime> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2025_QuadMath> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2025_ResNei> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2025_Symergetics> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2025_SystemsProcesses> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2025_TemporalDepth> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2025_Thoughtseeds> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2026_ActiveInferenceJournal> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2026_BeforePragmatism> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2026_Bimetalism> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2026_CognitiveIntegrity> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2026_DoorsOfPerception> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2026_PersonalYouTube> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxology/tree/main/papers/2026_ReproducibleResearch> | Review required | publications.html |
| 429 | <https://github.com/docxology/docxplus> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/docxplus#software> | Review required | software.html |
| 429 | <https://github.com/docxology/docxplus/releases/tag/v2.3.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/enactive_inference_model> | Review required | pages/SOFTWARE.md, repositories-forks.html, software.html |
| 429 | <https://github.com/docxology/enactive_inference_model#software> | Review required | software.html |
| 429 | <https://github.com/docxology/ento_linguistics> | Review required | computational-entomology.html, domain-entomology.html, pages/DOMAINS.md |
| 429 | <https://github.com/docxology/ento_linguistics#software> | Review required | software.html |
| 429 | <https://github.com/docxology/ento_linguistics/releases/tag/v1.3.1> | Review required | domain-entomology.html, pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/entofile> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/entofile#software> | Review required | software.html |
| 429 | <https://github.com/docxology/entofile/releases/tag/v0.4> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/flick> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/flick#software> | Review required | software.html |
| 429 | <https://github.com/docxology/fourcast> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/fourcast#software> | Review required | software.html |
| 429 | <https://github.com/docxology/fourcast/tree/f48a5cc9f0d8d917702d94f74bb8838343ba3a49> | Review required | updates.html |
| 429 | <https://github.com/docxology/godel_ivm> | Review required | domain-art-synergetics.html, pages/DOMAINS.md, pages/SOFTWARE.md |
| 429 | <https://github.com/docxology/godel_ivm#software> | Review required | software.html |
| 429 | <https://github.com/docxology/goference> | Review required | domain-active-inference.html, pages/DOMAINS.md, pages/SOFTWARE.md |
| 429 | <https://github.com/docxology/goference#software> | Review required | software.html |
| 429 | <https://github.com/docxology/golden_line> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/golden_line#software> | Review required | software.html |
| 429 | <https://github.com/docxology/golden_line/releases/tag/v0.7.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/grateful_data> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/grateful_data#software> | Review required | software.html |
| 429 | <https://github.com/docxology/grateful_data/releases/tag/v1.0.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/green_line> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/green_line#software> | Review required | software.html |
| 429 | <https://github.com/docxology/green_line/releases/tag/v0.5.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/h3-dymaxion> | Review required | domain-computational.html, pages/SOFTWARE.md, repositories.html |
| 429 | <https://github.com/docxology/h3-dymaxion#software> | Review required | software.html |
| 429 | <https://github.com/docxology/h3-dymaxion/releases/tag/manuscript-v1> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/hhs-opendata> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/hhs-opendata#software> | Review required | software.html |
| 429 | <https://github.com/docxology/inference-coop-study> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/inference-coop-study#software> | Review required | software.html |
| 429 | <https://github.com/docxology/inference-coop-study/releases/tag/v2026.12.14> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/infra-calc> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/infra-calc#software> | Review required | software.html |
| 429 | <https://github.com/docxology/iron_line> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/iron_line#software> | Review required | software.html |
| 429 | <https://github.com/docxology/iron_line/releases/tag/v0.2.1> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/iron_line/releases/tag/v0.2.2> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/itrace> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/itrace#software> | Review required | software.html |
| 429 | <https://github.com/docxology/itrace/releases/tag/v0.5.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/ivm-xyz> | Review required | domain-art-synergetics.html, pages/DOMAINS.md, pages/SOFTWARE.md |
| 429 | <https://github.com/docxology/ivm-xyz#software> | Review required | software.html |
| 429 | <https://github.com/docxology/lean_niche> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/lean_niche#software> | Review required | software.html |
| 429 | <https://github.com/docxology/line_set> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/line_set#software> | Review required | software.html |
| 429 | <https://github.com/docxology/line_set/releases/tag/v0.9.1> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/links> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/links#software> | Review required | software.html |
| 429 | <https://github.com/docxology/literature> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/literature#software> | Review required | software.html |
| 429 | <https://github.com/docxology/literature/releases/tag/0.3> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/markdown_decision_process> | Review required | domain-computational.html, pages/DOMAINS.md, pages/SOFTWARE.md |
| 429 | <https://github.com/docxology/markdown_decision_process#software> | Review required | software.html |
| 429 | <https://github.com/docxology/math-and-science> | Review required | repositories-forks.html |
| 429 | <https://github.com/docxology/math4wisdom-superhuman-docs-archive> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/math4wisdom-superhuman-docs-archive#software> | Review required | software.html |
| 429 | <https://github.com/docxology/mdkv> | Review required | domain-computational.html, pages/DOMAINS.md, pages/SOFTWARE.md |
| 429 | <https://github.com/docxology/mdkv#software> | Review required | software.html |
| 429 | <https://github.com/docxology/mdkv/releases/tag/v0.10.0> | Review required | domain-computational.html, pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/media> | Review required | repositories.html |
| 429 | <https://github.com/docxology/mhh> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/mhh#software> | Review required | software.html |
| 429 | <https://github.com/docxology/millennium_audit> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/millennium_audit#software> | Review required | software.html |
| 429 | <https://github.com/docxology/multi-time> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/multi-time#software> | Review required | software.html |
| 429 | <https://github.com/docxology/nockchain-migration> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/nockchain-migration#software> | Review required | software.html |
| 429 | <https://github.com/docxology/ntqr_allotment> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/ntqr_allotment#software> | Review required | software.html |
| 429 | <https://github.com/docxology/ntqr_allotment/releases/tag/v0.1.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/ntqr_llm> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/ntqr_llm#software> | Review required | software.html |
| 429 | <https://github.com/docxology/ntqr_llm/releases/tag/v1.0.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/ntqr_llm_personas> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/ntqr_llm_personas#software> | Review required | software.html |
| 429 | <https://github.com/docxology/obsidian-construction-from-text> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/obsidian-construction-from-text#software> | Review required | software.html |
| 429 | <https://github.com/docxology/oh-my-pi> | Review required | repositories-forks.html |
| 429 | <https://github.com/docxology/opentir> | Review required | domain-cognitive-security.html, pages/DOMAINS.md, pages/SOFTWARE.md |
| 429 | <https://github.com/docxology/opentir#software> | Review required | software.html |
| 429 | <https://github.com/docxology/opentir/releases/tag/v1.1.0> | Review required | domain-cognitive-security.html, pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/p3if> | Review required | domain-cognitive-security.html, pages/DOMAINS.md, pages/SOFTWARE.md |
| 429 | <https://github.com/docxology/p3if#software> | Review required | software.html |
| 429 | <https://github.com/docxology/p3if/releases/tag/v2.5.0> | Review required | domain-cognitive-security.html, pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/platonic-manifolds> | Review required | repositories-forks.html |
| 429 | <https://github.com/docxology/pragmatism_blake> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/pragmatism_blake#software> | Review required | software.html |
| 429 | <https://github.com/docxology/prior_cognitive_art> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/prior_cognitive_art#software> | Review required | software.html |
| 429 | <https://github.com/docxology/prior_cognitive_art/releases/tag/v0.1.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/py-CIPro> | Review required | README.md, domain-computational.html, pages/SOFTWARE.md |
| 429 | <https://github.com/docxology/py-CIPro#software> | Review required | software.html |
| 429 | <https://github.com/docxology/py-CIPro/releases/tag/v0.9.3> | Review required | domain-computational.html, pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/qr_live_protocol> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/qr_live_protocol#software> | Review required | software.html |
| 429 | <https://github.com/docxology/qr_live_protocol/releases/tag/v1.5.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/realizing_emptiness> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/realizing_emptiness#software> | Review required | software.html |
| 429 | <https://github.com/docxology/realizing_emptiness/releases/tag/v3.0.1> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/reason> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/reason#software> | Review required | software.html |
| 429 | <https://github.com/docxology/red_line> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/red_line#software> | Review required | software.html |
| 429 | <https://github.com/docxology/red_line/releases/tag/v0.5.2> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/region-intel> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/region-intel#software> | Review required | software.html |
| 429 | <https://github.com/docxology/reno-nv-intel> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/reno-nv-intel#software> | Review required | software.html |
| 429 | <https://github.com/docxology/rikishi> | Review required | README.md, pages/SOFTWARE.md, repositories.html |
| 429 | <https://github.com/docxology/rikishi#software> | Review required | software.html |
| 429 | <https://github.com/docxology/rikishi/releases/tag/v1.1.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/rsv-forecast-hub> | Review required | repositories-forks.html |
| 429 | <https://github.com/docxology/service> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/service#software> | Review required | software.html |
| 429 | <https://github.com/docxology/silver_line> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/silver_line#software> | Review required | software.html |
| 429 | <https://github.com/docxology/silver_line/releases/tag/v0.5.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/snake> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/snake#software> | Review required | software.html |
| 429 | <https://github.com/docxology/steganographer> | Review required | domain-computational.html, pages/DOMAINS.md, pages/SOFTWARE.md |
| 429 | <https://github.com/docxology/steganographer#software> | Review required | software.html |
| 429 | <https://github.com/docxology/steganographer/releases/tag/v0.9.1> | Review required | domain-computational.html, pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/sunspot> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/sunspot#software> | Review required | software.html |
| 429 | <https://github.com/docxology/symergetics> | Review required | domain-art-synergetics.html, pages/DOMAINS.md, pages/SOFTWARE.md |
| 429 | <https://github.com/docxology/symergetics#software> | Review required | software.html |
| 429 | <https://github.com/docxology/symergetics/releases/tag/1.4.0> | Review required | domain-art-synergetics.html, pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template> | Review required | domain-computational.html, pages/DOMAINS.md, pages/SOFTWARE.md |
| 429 | <https://github.com/docxology/template#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template-pitch-deck> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template-pitch-deck#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template-pitch-deck/releases/tag/v1.0.2> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template-release-smoke> | Review required | repositories.html |
| 429 | <https://github.com/docxology/template/releases/tag/v5.3.0> | Review required | domain-computational.html, pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_active_inference> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_active_inference#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_active_inference/releases/tag/v0.3.2> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_advanced_literature_review> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_advanced_literature_review#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_advanced_literature_review/releases/tag/v0.1.0> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://github.com/docxology/template_autopoiesis> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_autopoiesis#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_autopoiesis/releases/tag/v1.0.1> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_autoresearch_project> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_autoresearch_project#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_autoresearch_project/releases/tag/v0.3.2> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_autoscientists> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_autoscientists#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_autoscientists/releases/tag/v1.0.2> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_bioinformatics_project> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_bioinformatics_project#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_bioinformatics_project/releases/tag/v0.1.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_code_project> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_code_project#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_code_project/releases/tag/v3.0.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_data_descriptor> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_data_descriptor#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_data_descriptor/releases/tag/v0.1.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_docxology_public> | Review required | repositories.html |
| 429 | <https://github.com/docxology/template_eda_notebook> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_eda_notebook#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_eda_notebook/releases/tag/v1.0.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_experiment_tree> | Review required | repositories.html |
| 429 | <https://github.com/docxology/template_formal> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_formal#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_formal/releases/tag/v0.1.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_gold_refinement> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_gold_refinement#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_gold_refinement/releases/tag/v0.1.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_literature_meta_analysis> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_literature_meta_analysis#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_literature_meta_analysis/releases/tag/v0.1.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_madlib> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_madlib#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_madlib/releases/tag/v0.1.1> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_methods_paper> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_methods_paper#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_methods_paper/releases/tag/v2.0.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_newspaper> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_newspaper#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_newspaper/releases/tag/v1.0.3> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_organetic_yuce> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_organetic_yuce#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_pools_rules_tools> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_pools_rules_tools#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_pools_rules_tools/releases/tag/v1.0.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_prose_project> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_prose_project#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_prose_project/releases/tag/v0.4.2> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_redacted_report> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_redacted_report#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_redacted_report/releases/tag/v0.1.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_registered_report> | Review required | pages/SOFTWARE.md, questions.html, repositories.html |
| 429 | <https://github.com/docxology/template_registered_report#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_registered_report/releases/tag/v0.1.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_search_project> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_search_project#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_search_project/releases/tag/v0.1> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_sia> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_sia#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_sia/releases/tag/v0.1.2> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_storybook> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_storybook#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_storybook/releases/tag/v0.1.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_template> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_template#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_template/releases/tag/v2.0.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_textbook> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_textbook#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_textbook/releases/tag/v0.1.2> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/thalia> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/thalia#software> | Review required | software.html |
| 429 | <https://github.com/docxology/thalia/releases/tag/v0.4.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/thanks_for_nothing> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/thanks_for_nothing#software> | Review required | software.html |
| 429 | <https://github.com/docxology/thanks_for_nothing/releases/tag/v0.11.1> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/timeline_generator> | Review required | domain-computational.html, pages/DOMAINS.md, pages/SOFTWARE.md |
| 429 | <https://github.com/docxology/timeline_generator#software> | Review required | software.html |
| 429 | <https://github.com/docxology/timeline_generator/releases/tag/v0.1.0> | Review required | domain-computational.html, pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/transformer> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/transformer#software> | Review required | software.html |
| 429 | <https://github.com/docxology/ultralink-docx> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/ultralink-docx#software> | Review required | software.html |
| 429 | <https://github.com/docxology/violet_line> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/violet_line#software> | Review required | software.html |
| 429 | <https://github.com/docxology/violet_line/releases/tag/v0.5.0> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/white_line> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/white_line#software> | Review required | software.html |
| 429 | <https://github.com/docxology/white_line/releases/tag/v0.9.2> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/witness_register> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/witness_register#software> | Review required | software.html |
| 429 | <https://github.com/docxology/witness_register/releases/tag/v0.6.1> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology?tab=repositories> | Review required | pages/DISCOVERY.md |
| 429 | <https://github.com/infer-actively/pymdp> | Review required | active-inference.html |
| 200 | <https://linkedin.com/in/danielarifriedman> | [Public LinkedIn post](https://www.linkedin.com/posts/danielarifriedman_before-pragmatism-had-a-name-blakes-america-activity-7435455783934357504-tP9F) (context) · [Source notes](../discovery.html#access-67b57012ebf6) | 404.html, active-inference.html, art.html |
| 403 | <https://medium.com/@curiocards/daniel-friedman-decentralized-beauty-nft-art-and-ants-7dc664b72534> | [Full interview from Curio DAO](https://paragraph.com/@curio-dao/jfCSK9ivdbXSw3jqaQqW) (record) · [Source notes](../discovery.html#access-ba005e88bde0) | discovery.html, index.html, media.html |
| 403 | <https://mitpress.mit.edu/9780262045353/active-inference/> | [Archived edition](https://web.archive.org/web/20261205081503/https://mitpress.mit.edu/9780262045353/active-inference/) (record) · [Source notes](../discovery.html#access-2230f9da8e68) | active-inference.html, discovery.html, pages/LINKS.md |
| 403 | <https://mitpress.mit.edu/9780262050951/fundamentals-of-active-inference/> | [Distributor’s hardcover listing](https://www.penguinrandomhouse.com/books/814344/fundamentals-of-active-inference-by-sanjeev-v-namjoshi/9780262050951/) (record) · [Source notes](../discovery.html#access-ade7d2daa041) | README.md, active-inference.html, discovery.html |
| 403 | <https://philpapers.org/rec/MUEFOC> | [Authors’ release](https://github.com/FloatingPragma/observer-patch-holography/releases/tag/r2061) (record) · [Source notes](../discovery.html#access-341798178b77) | discovery.html, pages/BIBLIOGRAPHY.md, pages/LINKS.md |
| 403 | <https://philpeople.org/profiles/daniel-ari-friedman> | [Archived profile](https://web.archive.org/web/20250913014817/https://philpeople.org/profiles/daniel-ari-friedman) (record) · [Source notes](../discovery.html#access-38c2da231e1a) | discovery.html, pages/LINKS.md |
| 403 | <https://philpeople.org/profiles/daniel-ari-friedman/publications> | [Dated five-entry PhilPeople list](https://danielarifriedman.com/pages/philpeople-publications-2026-12-20.html) (record) · [Source notes](../discovery.html#access-ea6a9b9de82d) | discovery.html, pages/LINKS.md |
| 403 | <https://projects.propublica.org/nonprofits/organizations/882985125> | [ProPublica record (JSON)](https://projects.propublica.org/nonprofits/api/v2/organizations/882985125.json) (record) · [Source notes](../discovery.html#access-4d9f37d41850) | discovery.html, domain-aii-ecosystem.html, pages/EVIDENCE.md |
| 403 | <https://scholargps.com/scholars/96885945987887/daniel-ari-friedman> | [ORCID public record (XML)](https://pub.orcid.org/v3.0/0000-0001-6232-9096) (context) · [Source notes](../discovery.html#access-3676f1f54700) | discovery.html, pages/LINKS.md |
| 429 | <https://sciprofiles.com/profile/447575> | Review required | pages/LINKS.md |
| 403 | <https://troncale.sched.com/> | [Archived Sched print program](https://web.archive.org/web/20251007094325/https://troncale.sched.com/print) (record) · [Source notes](../discovery.html#access-604130e65f17) | discovery.html, domain-presentations-media.html, pages/LINKS.md |
| 999 | <https://www.linkedin.com/in/danielarifriedman> | [Public LinkedIn post](https://www.linkedin.com/posts/danielarifriedman_before-pragmatism-had-a-name-blakes-america-activity-7435455783934357504-tP9F) (context) · [Source notes](../discovery.html#access-67b57012ebf6) | discovery.html, pages/LINKS.md |
| 403 | <https://www.researchgate.net/profile/Daniel-Friedman-2> | [Archived profile](https://web.archive.org/web/20260918021442/https://www.researchgate.net/profile/Daniel-Friedman-2) (record) · [Source notes](../discovery.html#access-025655bebb6d) | discovery.html, index.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://www.science.org/doi/10.1126/science.abg0904> | [Crossref (JSON)](https://api.crossref.org/works/10.1126/science.abg0904) (record) · [Source notes](../discovery.html#access-594edfa994f7) | discovery.html, pages/BIBLIOGRAPHY.md, pages/LINKS.md |
| 202 | <https://www.semanticscholar.org/search?q=%22Daniel%20Ari%20Friedman%22&sort=relevance> | [Author candidates (JSON)](https://api.semanticscholar.org/graph/v1/author/search?query=Daniel%20Ari%20Friedman&limit=10&fields=name,externalIds,url) (context) · [Source notes](../discovery.html#access-d384f215c221) | discovery.html, pages/DISCOVERY.md, pages/LINKS.md |

## timeout

| Status | URL | Alternative | Sources |
| ---: | --- | --- | --- |
| 0 | <https://api.dblp.org/v1/pid/346/2173.xml> | Review required | discovery.html, pages/DISCOVERY.md, pages/LINKS.md |
| 0 | <https://www.christies.com/en/lot/lot-6337619> | [Archived lot](https://web.archive.org/web/20261023173148/https://www.christies.com/en/lot/lot-6337619) (record) · [Source notes](../discovery.html#access-01a543da0e07) | art.html, discovery.html, media.html |
| 0 | <https://www.christies.com/en/stories/a-to-z-nft-collecting-guide-b9f875b864c7488eb094595ced7d60cd> | [Archived guide](https://web.archive.org/web/20251013022111/https://www.christies.com/en/stories/a-to-z-nft-collecting-guide-b9f875b864c7488eb094595ced7d60cd) (record) · [Source notes](../discovery.html#access-b2bc8452c0a6) | discovery.html, pages/EVIDENCE.md, pages/LINKS.md |

## upstream-transient

| Status | URL | Alternative | Sources |
| ---: | --- | --- | --- |
| 503 | <https://doi.org/10.1007/978-3-031-28719-0_10> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 503 | <https://doi.org/10.1007/978-3-032-16955-6_11> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 503 | <https://doi.org/10.1007/s00216-019-02355-3> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 503 | <https://doi.org/10.1007/s11229-019-02130-y> | Review required | domain-entomology.html, pages/BIBLIOGRAPHY.md, publications.html |
| 503 | <https://doi.org/10.1038/s41598-019-41586-3> | Review required | computational-entomology.html, domain-entomology.html, pages/BIBLIOGRAPHY.md |
| 503 | <https://doi.org/10.1038/s42003-020-0813-8> | Review required | computational-entomology.html, domain-entomology.html, insect-cognition.html |

## verified-via-doi-registry

| Status | URL | Alternative | Sources |
| ---: | --- | --- | --- |
| 403 | <https://doi.org/10.1002/asi.24900> | [Crossref (JSON)](https://api.crossref.org/works/10.1002/asi.24900) (record) · [Source notes](../discovery.html#access-ac3aafd8ca6f) | cognitive-security.html, discovery.html, domain-cognitive-security.html |
| 403 | <https://doi.org/10.1002/ece3.70063> | [Crossref (JSON)](https://api.crossref.org/works/10.1002/ece3.70063) (record) · [Source notes](../discovery.html#access-100e2bcdc419) | discovery.html, domain-entomology.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.1093/molbev/msu292> | [Crossref (JSON)](https://api.crossref.org/works/10.1093/molbev/msu292) (record) · [Source notes](../discovery.html#access-9fac117e84c1) | discovery.html, domain-biomedicine.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.1098/rspb.2016.0841> | [Crossref (JSON)](https://api.crossref.org/works/10.1098/rspb.2016.0841) (record) · [Source notes](../discovery.html#access-38e0014a001a) | discovery.html, insect-cognition.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.1111/mec.13964> | [Crossref (JSON)](https://api.crossref.org/works/10.1111/mec.13964) (record) · [Source notes](../discovery.html#access-f5c442b1b116) | discovery.html, pages/BIBLIOGRAPHY.md, pages/LINKS.md |
| 403 | <https://doi.org/10.1126/science.aag1520> | [Crossref (JSON)](https://api.crossref.org/works/10.1126/science.aag1520) (record) · [Source notes](../discovery.html#access-44ecaccb02d0) | discovery.html, domain-aii-ecosystem.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.1126/science.abg0904> | [Crossref (JSON)](https://api.crossref.org/works/10.1126/science.abg0904) (record) · [Source notes](../discovery.html#access-a93cb35f6310) | discovery.html, pages/BIBLIOGRAPHY.md, pages/LINKS.md |
| 403 | <https://doi.org/10.1146/annurev-neuro-070815-013927> | [Crossref (JSON)](https://api.crossref.org/works/10.1146/annurev-neuro-070815-013927) (record) · [Source notes](../discovery.html#access-5d1c7870816d) | discovery.html, domain-entomology.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.3109/09553002.2016.1144941> | [Crossref (JSON)](https://api.crossref.org/works/10.3109/09553002.2016.1144941) (record) · [Source notes](../discovery.html#access-9769cae5911c) | discovery.html, domain-biomedicine.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.20419007> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20450880> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20450970> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.20453879> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20469500> | Review required | discovery.html, updates.html |
| 429 | <https://doi.org/10.5281/zenodo.20482025> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20482026> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.20498699> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20533125> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20533669> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20533675> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20584820> | Review required | pages/DISCOVERY.md, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.20614908> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20693216> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20705350> | Review required | computational-entomology.html, neurosymbolic-ai.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.20705351> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.20732274> | Review required | neurosymbolic-ai.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.20747834> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20749817> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.20786638> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20789899> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20804585> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.20834846> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20931955> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20931964> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20976824> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21047573> | Review required | blake-pathway.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.21074926> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21083779> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21086292> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21086548> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21137276> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21176000> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21227869> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21281509> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21298883> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21298885> | Review required | domain-entomology.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.21298888> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21298890> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21298892> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21298894> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21316510> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21330636> | Review required | domain-cognitive-security.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.21388456> | Review required | blake-pathway.html, domain-art-synergetics.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.21418687> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21418782> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21419693> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21513254> | Review required | domain-computational.html, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21513316> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21513385> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21513392> | Review required | domain-cognitive-security.html, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21513412> | Review required | domain-computational.html, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21695160> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21750800> | Review required | domain-computational.html, pages/BIBLIOGRAPHY.md, pages/DOMAINS.md |
| 429 | <https://doi.org/10.5281/zenodo.21754235> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21754237> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21754239> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21754241> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21754243> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21754244> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21754245> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21763244> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21815704> | Review required | domain-cognitive-security.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.21843592> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21864003> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21865643> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21983948> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.22134545> | Review required | domain-cognitive-security.html, pages/BIBLIOGRAPHY.md, pages/DOMAINS.md |
| 429 | <https://doi.org/10.5281/zenodo.22134547> | Review required | domain-cognitive-security.html, pages/BIBLIOGRAPHY.md, pages/DOMAINS.md |
| 429 | <https://doi.org/10.5281/zenodo.22243472> | Review required | domain-cognitive-security.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.22409418> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.22663906> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.22663907> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.22664675> | Review required | domain-biomedicine.html, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.22712650> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.22754351> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.22816187> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.22833485> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.22833486> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.22833487> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.22833489> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.22833491> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.22833507> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23066903> | Review required | domain-aii-ecosystem.html, pages/BIBLIOGRAPHY.md, pages/DOMAINS.md |
| 429 | <https://doi.org/10.5281/zenodo.23066904> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23196891> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23270982> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23287623> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23306200> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.23321280> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.23372602> | Review required | domain-cognitive-security.html, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23380253> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23397452> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.23402516> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.23404028> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23484107> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.23670187> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.23676081> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23900582> | Review required | blake-pathway.html, domain-entomology.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.23900616> | Review required | README.md, blake-pathway.html, domain-art-synergetics.html |
| 429 | <https://doi.org/10.5281/zenodo.23922457> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23986504> | Review required | domain-presentations-media.html, pages/BIBLIOGRAPHY.md, pages/DOMAINS.md |
| 429 | <https://doi.org/10.5281/zenodo.23987622> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23987670> | Review required | README.md, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.24034464> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24061758> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24062584> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24069255> | Review required | cognitive-security.html, domain-cognitive-security.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.24069414> | Review required | domain-cognitive-security.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.24069423> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.24069433> | Review required | cognitive-security.html, neurosymbolic-ai.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.24069438> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.24069450> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.24069456> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.24069474> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.24069487> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.24297223> | Review required | domain-computational.html, pages/BIBLIOGRAPHY.md, pages/DOMAINS.md |
| 429 | <https://doi.org/10.5281/zenodo.24297224> | Review required | README.md |
| 429 | <https://doi.org/10.5281/zenodo.24352379> | Review required | domain-computational.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.24352380> | Review required | README.md |
| 429 | <https://doi.org/10.5281/zenodo.24508082> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.24522521> | Review required | domain-active-inference.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.24522522> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24629216> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24636411> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24636830> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24636888> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24636911> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24637098> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24637122> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24638641> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24639642> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24664984> | Review required | domain-active-inference.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.24664985> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24665675> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24688362> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.24690125> | Review required | domain-computational.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.24690126> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24690127> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.24690128> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24796566> | Review required | domain-computational.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.24796567> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24803914> | Review required | domain-computational.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.24803915> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24837981> | Review required | domain-active-inference.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.24837982> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24837995> | Review required | domain-active-inference.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.24837996> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24878254> | Review required | domain-computational.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.24878255> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24908939> | Review required | domain-computational.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.24910333> | Review required | domain-computational.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.24910334> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24948910> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24955337> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24987624> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24987645> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24987655> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24987669> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24987671> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24987713> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25069476> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25072948> | Review required | domain-active-inference.html, domain-art-synergetics.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.25091625> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25130682> | Review required | domain-entomology.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.25168404> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25168405> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25216383> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25219739> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25247793> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25580572> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25580573> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25580694> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25580919> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25581001> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25581002> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25581070> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25581147> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25581338> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25581505> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25581516> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25581604> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25581605> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25581625> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25581784> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25581855> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25615069> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25615072> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25643073> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25644608> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25644621> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25644635> | Review required | domain-computational.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.25644651> | Review required | domain-computational.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.25644665> | Review required | domain-computational.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.25644676> | Review required | domain-computational.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.25644692> | Review required | domain-computational.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.3986084> | Review required | cognitive-security.html, domain-cognitive-security.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.4021162> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.4062540> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.4170025> | Review required | cognitive-security.html, pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.4383229> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.4579413> | Review required | cognitive-security.html, domain-presentations-media.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.4624298> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.5034808> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.5565577> | Review required | cognitive-security.html, domain-cognitive-security.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.5573946> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.5750934> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.5797040> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.6320574> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.6904426> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.7093836> | Review required | domain-cognitive-security.html, pages/BIBLIOGRAPHY.md, pages/PROFILE.md |
| 429 | <https://doi.org/10.5281/zenodo.7259006> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.7299755> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.7377255> | Review required | domain-art-synergetics.html, pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.7394900> | Review required | domain-biomedicine.html, pages/BIBLIOGRAPHY.md, pages/DOMAINS.md |
| 429 | <https://doi.org/10.5281/zenodo.7394901> | Review required | index.html, media.html |
| 429 | <https://doi.org/10.5281/zenodo.7400525> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.7400708> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.7400785> | Review required | active-inference.html, domain-active-inference.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.7401874> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.7443847> | Review required | domain-aii-ecosystem.html, pages/BIBLIOGRAPHY.md, pages/DOMAINS.md |
| 429 | <https://doi.org/10.5281/zenodo.7449027> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.7449367> | Review required | domain-active-inference.html, pages/BIBLIOGRAPHY.md, pages/DOMAINS.md |
| 429 | <https://doi.org/10.5281/zenodo.7484994> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.7514367> | Review required | blake-pathway.html, domain-art-synergetics.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.7626768> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.7752714> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.7803313> | Review required | domain-active-inference.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.7803327> | Review required | active-inference.html, domain-active-inference.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.7838652> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.7855581> | Review required | domain-presentations-media.html, pages/BIBLIOGRAPHY.md, pages/DOMAINS.md |
| 429 | <https://doi.org/10.5281/zenodo.7855582> | Review required | media.html |
| 429 | <https://doi.org/10.5281/zenodo.7972289> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.8025956> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.8118155> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.8164666> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.8228934> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.8266280> | Review required | domain-aii-ecosystem.html, pages/BIBLIOGRAPHY.md, pages/DOMAINS.md |
| 429 | <https://doi.org/10.5281/zenodo.8377987> | Review required | domain-presentations-media.html, pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.8377988> | Review required | media.html |
| 429 | <https://doi.org/10.5281/zenodo.8415312> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 403 | <https://doi.org/10.7551/mitpress/12441.001.0001> | [Crossref (JSON)](https://api.crossref.org/works/10.7551/mitpress/12441.001.0001) (record) · [Source notes](../discovery.html#access-1c049a6ee4bc) | README.md, discovery.html, index.html |
