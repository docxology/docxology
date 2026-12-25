# External Link Triage

Scoped network-link triage for public-facing repository hubs.

- Source report: `reports/external_links_2026-12-25.json`
- Checked URLs: 1509
- OK: 1179
- Warnings: 330
- Same record, work or query: 20
- Related context only: 4
- Without a checked alternative: 306

External alternatives require a successful GET in this scan. The site-hosted PhilPeople snapshot is checked against its reviewed content hash. The original warnings remain visible. See the [access directory](../discovery.html#access-alternatives) for limits and full texts.

## Categories

| Category | Count | Meaning |
| --- | ---: | --- |
| `bot-protected-or-rate-limited` | 95 | Likely blocks automated checks; verify manually before replacing. |
| `ok` | 1179 | Returned a 2xx/3xx response. |
| `timeout` | 3 | Timed out under the bounded checker timeout. |
| `upstream-transient` | 7 | Server-side outage or temporary upstream failure. |
| `verified-via-doi-registry` | 225 | DOI landing page returned 403/429, but the doi.org handle registry confirms the DOI is registered; the page itself is unverified. |

## bot-protected-or-rate-limited

| Status | URL | Alternative | Sources |
| ---: | --- | --- | --- |
| 429 | <https://api.crossref.org/works/10.1002/ece3.70063> | Review required | discovery.html, pages/LINKS.md |
| 429 | <https://api.crossref.org/works/10.1098/rspb.2016.0841> | Review required | discovery.html, pages/LINKS.md |
| 429 | <https://api.crossref.org/works/10.7551/mitpress/12441.001.0001> | Review required | discovery.html, pages/LINKS.md |
| 202 | <https://dblp.org/pid/346/2173.html> | Review required | discovery.html, pages/DISCOVERY.md, pages/LINKS.md |
| 403 | <https://europepmc.org/search?query=AUTH:%22Daniel%20Ari%20Friedman%22> | [Live exact author results (JSON)](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=AUTH%3A%22Daniel%20Ari%20Friedman%22&format=json&pageSize=10) (record) · [Source notes](../discovery.html#access-a9979980a080) | discovery.html, pages/DISCOVERY.md, pages/LINKS.md |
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
| 429 | <https://github.com/docxology/mhh#software> | Review required | software.html |
| 429 | <https://github.com/docxology/multi-time> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/steganographer#software> | Review required | software.html |
| 429 | <https://github.com/docxology/sunspot#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_newspaper> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_newspaper#software> | Review required | software.html |
| 429 | <https://github.com/docxology/template_pools_rules_tools#software> | Review required | software.html |
| 429 | <https://github.com/docxology?tab=repositories> | Review required | pages/DISCOVERY.md |
| 200 | <https://linkedin.com/in/danielarifriedman> | [Public LinkedIn post](https://www.linkedin.com/posts/danielarifriedman_before-pragmatism-had-a-name-blakes-america-activity-7435455783934357504-tP9F) (context) · [Source notes](../discovery.html#access-67b57012ebf6) | 404.html, active-inference.html, art.html |
| 403 | <https://medium.com/@curiocards/daniel-friedman-decentralized-beauty-nft-art-and-ants-7dc664b72534> | [Full interview from Curio DAO](https://paragraph.com/@curio-dao/jfCSK9ivdbXSw3jqaQqW) (record) · [Source notes](../discovery.html#access-ba005e88bde0) | discovery.html, index.html, media.html |
| 403 | <https://mitpress.mit.edu/9780262045353/active-inference/> | [Archived edition](https://web.archive.org/web/20261205081503/https://mitpress.mit.edu/9780262045353/active-inference/) (record) · [Source notes](../discovery.html#access-2230f9da8e68) | active-inference.html, discovery.html, pages/LINKS.md |
| 403 | <https://mitpress.mit.edu/9780262050951/fundamentals-of-active-inference/> | [Distributor’s hardcover listing](https://www.penguinrandomhouse.com/books/814344/fundamentals-of-active-inference-by-sanjeev-v-namjoshi/9780262050951/) (record) · [Source notes](../discovery.html#access-ade7d2daa041) | README.md, active-inference.html, discovery.html |
| 403 | <https://orcid.org/0000-0001-6232-9096> | [ORCID public record (XML)](https://pub.orcid.org/v3.0/0000-0001-6232-9096) (record) · [Source notes](../discovery.html#access-0017ec81b7c6) | 404.html, CITATION.cff, README.md |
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
| 0 | <https://www.christies.com/en/lot/lot-6337619> | Review required | art.html, discovery.html, media.html |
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
| 503 | <https://web.archive.org/web/20261023173148/https://www.christies.com/en/lot/lot-6337619> | Review required | discovery.html, pages/LINKS.md |

## verified-via-doi-registry

| Status | URL | Alternative | Sources |
| ---: | --- | --- | --- |
| 403 | <https://doi.org/10.1002/asi.24900> | [Crossref (JSON)](https://api.crossref.org/works/10.1002/asi.24900) (record) · [Source notes](../discovery.html#access-ac3aafd8ca6f) | cognitive-security.html, discovery.html, domain-cognitive-security.html |
| 403 | <https://doi.org/10.1002/ece3.70063> | Review required | discovery.html, domain-entomology.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.1093/molbev/msu292> | [Crossref (JSON)](https://api.crossref.org/works/10.1093/molbev/msu292) (record) · [Source notes](../discovery.html#access-9fac117e84c1) | discovery.html, domain-biomedicine.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.1098/rspb.2016.0841> | Review required | discovery.html, insect-cognition.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.1111/mec.13964> | [Crossref (JSON)](https://api.crossref.org/works/10.1111/mec.13964) (record) · [Source notes](../discovery.html#access-f5c442b1b116) | discovery.html, pages/BIBLIOGRAPHY.md, pages/LINKS.md |
| 403 | <https://doi.org/10.1126/science.aag1520> | [Crossref (JSON)](https://api.crossref.org/works/10.1126/science.aag1520) (record) · [Source notes](../discovery.html#access-44ecaccb02d0) | discovery.html, domain-aii-ecosystem.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.1126/science.abg0904> | [Crossref (JSON)](https://api.crossref.org/works/10.1126/science.abg0904) (record) · [Source notes](../discovery.html#access-a93cb35f6310) | discovery.html, pages/BIBLIOGRAPHY.md, pages/LINKS.md |
| 403 | <https://doi.org/10.1146/annurev-neuro-070815-013927> | [Crossref (JSON)](https://api.crossref.org/works/10.1146/annurev-neuro-070815-013927) (record) · [Source notes](../discovery.html#access-5d1c7870816d) | discovery.html, domain-entomology.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.3109/09553002.2016.1144941> | [Crossref (JSON)](https://api.crossref.org/works/10.3109/09553002.2016.1144941) (record) · [Source notes](../discovery.html#access-9769cae5911c) | discovery.html, domain-biomedicine.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.20419007> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20420556> | Review required | computational-entomology.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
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
| 429 | <https://doi.org/10.5281/zenodo.25071358> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25091625> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25168404> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25168405> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25216383> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25219739> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25247793> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25247819> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25247831> | Review required | domain-entomology.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.25247846> | Review required | domain-active-inference.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.25247850> | Review required | domain-active-inference.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.25247866> | Review required | domain-active-inference.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.25247895> | Review required | domain-active-inference.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.25247907> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25247914> | Review required | domain-entomology.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.25247922> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25247935> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25259002> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25303666> | Review required | pages/SOFTWARE.md, software.html, updates.html |
| 429 | <https://doi.org/10.5281/zenodo.25578806> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25578807> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25579146> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25579147> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25579646> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25579761> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25579822> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25579884> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25579885> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25579912> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25579913> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25579914> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25579916> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25579917> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25579918> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25579981> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25579982> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25580006> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25580007> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25580010> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25580011> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25580016> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25580017> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25580184> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25580185> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25580284> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25580379> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25580517> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25580538> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25580539> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25580543> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25580544> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25580545> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25580546> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25580562> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25580563> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25580568> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25580569> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25580572> | Review required | domain-computational.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.25580573> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25580578> | Review required | domain-computational.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.25580579> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25580694> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25580919> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25581001> | Review required | domain-computational.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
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
| 429 | <https://doi.org/10.5281/zenodo.25615069> | Review required | domain-computational.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.25615072> | Review required | domain-computational.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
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
| 429 | <https://doi.org/10.5281/zenodo.7400525> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.7443847> | Review required | domain-aii-ecosystem.html, pages/BIBLIOGRAPHY.md, pages/DOMAINS.md |
| 429 | <https://doi.org/10.5281/zenodo.7449367> | Review required | domain-active-inference.html, pages/BIBLIOGRAPHY.md, pages/DOMAINS.md |
| 429 | <https://doi.org/10.5281/zenodo.7514367> | Review required | blake-pathway.html, domain-art-synergetics.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.7626768> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.7752714> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.7803313> | Review required | domain-active-inference.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.7803327> | Review required | active-inference.html, domain-active-inference.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.7838652> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.7855581> | Review required | domain-presentations-media.html, pages/BIBLIOGRAPHY.md, pages/DOMAINS.md |
| 429 | <https://doi.org/10.5281/zenodo.8118155> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 403 | <https://doi.org/10.7551/mitpress/12441.001.0001> | Review required | README.md, discovery.html, index.html |
