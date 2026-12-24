# External Link Triage

Scoped network-link triage for public-facing repository hubs.

- Source report: `reports/external_links_2026-12-23.json`
- Checked URLs: 1499
- OK: 1277
- Warnings: 222
- Same record, work or query: 23
- Related context only: 4
- Without a checked alternative: 195

External alternatives require a successful GET in this scan. The site-hosted PhilPeople snapshot is checked against its reviewed content hash. The original warnings remain visible. See the [access directory](../discovery.html#access-alternatives) for limits and full texts.

## Categories

| Category | Count | Meaning |
| --- | ---: | --- |
| `bot-protected-or-rate-limited` | 77 | Likely blocks automated checks; verify manually before replacing. |
| `ok` | 1277 | Returned a 2xx/3xx response. |
| `review` | 1 | Unexpected status requiring manual review. |
| `timeout` | 3 | Timed out under the bounded checker timeout. |
| `verified-via-doi-registry` | 141 | DOI landing page returned 403/429, but the doi.org handle registry confirms the DOI is registered; the page itself is unverified. |

## bot-protected-or-rate-limited

| Status | URL | Alternative | Sources |
| ---: | --- | --- | --- |
| 429 | <https://api.crossref.org/works/10.1002/ece3.70063> | Review required | discovery.html, pages/LINKS.md |
| 202 | <https://dblp.org/pid/346/2173.html> | Review required | discovery.html, pages/DISCOVERY.md, pages/LINKS.md |
| 403 | <https://europepmc.org/search?query=AUTH:%22Daniel%20Ari%20Friedman%22> | [Live exact author results (JSON)](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=AUTH%3A%22Daniel%20Ari%20Friedman%22&format=json&pageSize=10) (record) · [Source notes](../discovery.html#access-a9979980a080) | discovery.html, pages/DISCOVERY.md, pages/LINKS.md |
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
| 429 | <https://github.com/docxology/violet_line_public> | Review required | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/violet_line_public#software> | Review required | software.html |
| 429 | <https://github.com/docxology/violet_line_public/releases/tag/v0.5.0> | Review required | pages/SOFTWARE.md, software.html |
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
| 403 | <https://troncale.sched.com/> | [Archived Sched print program](https://web.archive.org/web/20251007094325/https://troncale.sched.com/print) (record) · [Source notes](../discovery.html#access-604130e65f17) | discovery.html, domain-presentations-media.html, pages/LINKS.md |
| 999 | <https://www.linkedin.com/in/danielarifriedman> | [Public LinkedIn post](https://www.linkedin.com/posts/danielarifriedman_before-pragmatism-had-a-name-blakes-america-activity-7435455783934357504-tP9F) (context) · [Source notes](../discovery.html#access-67b57012ebf6) | discovery.html, pages/LINKS.md |
| 403 | <https://www.researchgate.net/profile/Daniel-Friedman-2> | [Archived profile](https://web.archive.org/web/20260918021442/https://www.researchgate.net/profile/Daniel-Friedman-2) (record) · [Source notes](../discovery.html#access-025655bebb6d) | discovery.html, index.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://www.science.org/doi/10.1126/science.abg0904> | [Crossref (JSON)](https://api.crossref.org/works/10.1126/science.abg0904) (record) · [Source notes](../discovery.html#access-594edfa994f7) | discovery.html, pages/BIBLIOGRAPHY.md, pages/LINKS.md |
| 202 | <https://www.semanticscholar.org/search?q=%22Daniel%20Ari%20Friedman%22&sort=relevance> | [Author candidates (JSON)](https://api.semanticscholar.org/graph/v1/author/search?query=Daniel%20Ari%20Friedman&limit=10&fields=name,externalIds,url) (context) · [Source notes](../discovery.html#access-d384f215c221) | discovery.html, pages/DISCOVERY.md, pages/LINKS.md |

## review

| Status | URL | Alternative | Sources |
| ---: | --- | --- | --- |
| 302 | <https://www.sciencemagazinedigital.org/sciencemagazine/20_may_2016?pg=24> | Review required | discovery.html, domain-entomology.html, pages/BIBLIOGRAPHY.md |

## timeout

| Status | URL | Alternative | Sources |
| ---: | --- | --- | --- |
| 0 | <https://api.dblp.org/v1/pid/346/2173.xml> | Review required | discovery.html, pages/DISCOVERY.md, pages/LINKS.md |
| 0 | <https://www.christies.com/en/lot/lot-6337619> | [Archived lot](https://web.archive.org/web/20261023173148/https://www.christies.com/en/lot/lot-6337619) (record) · [Source notes](../discovery.html#access-01a543da0e07) | art.html, discovery.html, media.html |
| 0 | <https://www.christies.com/en/stories/a-to-z-nft-collecting-guide-b9f875b864c7488eb094595ced7d60cd> | [Archived guide](https://web.archive.org/web/20251013022111/https://www.christies.com/en/stories/a-to-z-nft-collecting-guide-b9f875b864c7488eb094595ced7d60cd) (record) · [Source notes](../discovery.html#access-b2bc8452c0a6) | discovery.html, pages/EVIDENCE.md, pages/LINKS.md |

## verified-via-doi-registry

| Status | URL | Alternative | Sources |
| ---: | --- | --- | --- |
| 403 | <https://doi.org/10.1002/asi.24900> | [Crossref (JSON)](https://api.crossref.org/works/10.1002/asi.24900) (record) · [Source notes](../discovery.html#access-ac3aafd8ca6f) | cognitive-security.html, discovery.html, domain-cognitive-security.html |
| 403 | <https://doi.org/10.1002/ece3.70063> | Review required | discovery.html, domain-entomology.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.1093/molbev/msu292> | [Crossref (JSON)](https://api.crossref.org/works/10.1093/molbev/msu292) (record) · [Source notes](../discovery.html#access-9fac117e84c1) | discovery.html, domain-biomedicine.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.1098/rspb.2016.0841> | [Crossref (JSON)](https://api.crossref.org/works/10.1098/rspb.2016.0841) (record) · [Source notes](../discovery.html#access-38e0014a001a) | discovery.html, insect-cognition.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.1111/mec.13964> | [Crossref (JSON)](https://api.crossref.org/works/10.1111/mec.13964) (record) · [Source notes](../discovery.html#access-f5c442b1b116) | discovery.html, pages/BIBLIOGRAPHY.md, pages/LINKS.md |
| 403 | <https://doi.org/10.1126/science.aag1520> | [Crossref (JSON)](https://api.crossref.org/works/10.1126/science.aag1520) (record) · [Source notes](../discovery.html#access-44ecaccb02d0) | discovery.html, domain-aii-ecosystem.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.1126/science.abg0904> | [Crossref (JSON)](https://api.crossref.org/works/10.1126/science.abg0904) (record) · [Source notes](../discovery.html#access-a93cb35f6310) | discovery.html, pages/BIBLIOGRAPHY.md, pages/LINKS.md |
| 403 | <https://doi.org/10.1146/annurev-neuro-070815-013927> | [Crossref (JSON)](https://api.crossref.org/works/10.1146/annurev-neuro-070815-013927) (record) · [Source notes](../discovery.html#access-5d1c7870816d) | discovery.html, domain-entomology.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.3109/09553002.2016.1144941> | [Crossref (JSON)](https://api.crossref.org/works/10.3109/09553002.2016.1144941) (record) · [Source notes](../discovery.html#access-9769cae5911c) | discovery.html, domain-biomedicine.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.20732274> | Review required | neurosymbolic-ai.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.20747834> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20749817> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.20789899> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20804585> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.20834846> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20931964> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21047573> | Review required | blake-pathway.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.21074926> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21083779> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21086292> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21086548> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21298883> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21298885> | Review required | domain-entomology.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.21298890> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21298892> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21298894> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21316510> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21418687> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21418782> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21419693> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21513254> | Review required | domain-computational.html, pages/SOFTWARE.md, software.html |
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
| 429 | <https://doi.org/10.5281/zenodo.21843592> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21864003> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21865643> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.22134547> | Review required | domain-cognitive-security.html, pages/BIBLIOGRAPHY.md, pages/DOMAINS.md |
| 429 | <https://doi.org/10.5281/zenodo.22664675> | Review required | domain-biomedicine.html, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.22712650> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.22816187> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.22833487> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.22833489> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.22833491> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.22833507> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23066903> | Review required | domain-aii-ecosystem.html, pages/BIBLIOGRAPHY.md, pages/DOMAINS.md |
| 429 | <https://doi.org/10.5281/zenodo.23066904> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23287623> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23306200> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.23321280> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.23372602> | Review required | domain-cognitive-security.html, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23380253> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23484107> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.23670187> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.23676081> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23900582> | Review required | blake-pathway.html, domain-entomology.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.24069433> | Review required | cognitive-security.html, neurosymbolic-ai.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.24069438> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.24069450> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.24069456> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.24069487> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25071354> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25247846> | Review required | domain-active-inference.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.25247914> | Review required | domain-entomology.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.25247922> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25247928> | Review required | domain-active-inference.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.25247935> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25303666> | Review required | pages/SOFTWARE.md, software.html, updates.html |
| 429 | <https://doi.org/10.5281/zenodo.25578806> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25579146> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25579147> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25579646> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25579761> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25579822> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25579912> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25579913> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25579918> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25579981> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25580007> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25580379> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25580538> | Review required | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.25580563> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25580568> | Review required | domain-computational.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.25580569> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25580572> | Review required | domain-computational.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.25580573> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.25580578> | Review required | domain-computational.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.25580579> | Review required | pages/SOFTWARE.md, software.html |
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
| 429 | <https://doi.org/10.5281/zenodo.3986084> | Review required | cognitive-security.html, domain-cognitive-security.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.4021162> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.4062540> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.4170025> | Review required | cognitive-security.html, pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.5034808> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.5565577> | Review required | cognitive-security.html, domain-cognitive-security.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.5573946> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.5750934> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.5797040> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.7093836> | Review required | domain-cognitive-security.html, pages/BIBLIOGRAPHY.md, pages/PROFILE.md |
| 429 | <https://doi.org/10.5281/zenodo.7259006> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.7299755> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.7377255> | Review required | domain-art-synergetics.html, pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.7394900> | Review required | domain-biomedicine.html, pages/BIBLIOGRAPHY.md, pages/DOMAINS.md |
| 429 | <https://doi.org/10.5281/zenodo.7401874> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.7443847> | Review required | domain-aii-ecosystem.html, pages/BIBLIOGRAPHY.md, pages/DOMAINS.md |
| 429 | <https://doi.org/10.5281/zenodo.7449027> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.7449367> | Review required | domain-active-inference.html, pages/BIBLIOGRAPHY.md, pages/DOMAINS.md |
| 429 | <https://doi.org/10.5281/zenodo.7752714> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.7803327> | Review required | active-inference.html, domain-active-inference.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.7838652> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.7855581> | Review required | domain-presentations-media.html, pages/BIBLIOGRAPHY.md, pages/DOMAINS.md |
| 429 | <https://doi.org/10.5281/zenodo.7855582> | Review required | media.html |
| 429 | <https://doi.org/10.5281/zenodo.7972289> | Review required | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.8118155> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.8164666> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.8228934> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.8266280> | Review required | domain-aii-ecosystem.html, pages/BIBLIOGRAPHY.md, pages/DOMAINS.md |
| 429 | <https://doi.org/10.5281/zenodo.8377987> | Review required | domain-presentations-media.html, pages/BIBLIOGRAPHY.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.8377988> | Review required | media.html |
| 429 | <https://doi.org/10.5281/zenodo.8415312> | Review required | pages/BIBLIOGRAPHY.md, publications.html |
| 403 | <https://doi.org/10.7551/mitpress/12441.001.0001> | [Crossref (JSON)](https://api.crossref.org/works/10.7551/mitpress/12441.001.0001) (record) · [Source notes](../discovery.html#access-1c049a6ee4bc) | README.md, discovery.html, index.html |
