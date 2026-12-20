# External Link Triage

Scoped network-link triage for public-facing repository hubs.

- Source report: `reports/external_links_2026-12-20.json`
- Checked URLs: 1377
- OK: 1347
- Warnings: 30
- Same record, work or query: 26
- Related context only: 4
- Without a checked alternative: 0

External alternatives require a successful GET in this scan. The site-hosted PhilPeople snapshot is checked against its reviewed content hash. The original warnings remain visible. See the [access directory](../discovery.html#access-alternatives) for limits and full texts.

[Source review and access alternatives](link_and_identifier_review_2026-12-20.md)

## Categories

| Category | Count | Meaning |
| --- | ---: | --- |
| `bot-protected-or-rate-limited` | 17 | Likely blocks automated checks; verify manually before replacing. |
| `ok` | 1347 | Returned a 2xx/3xx response. |
| `timeout` | 3 | Timed out under the bounded checker timeout. |
| `verified-via-doi-registry` | 10 | DOI landing page returned 403/429, but the doi.org handle registry confirms the DOI is registered; the page itself is unverified. |

## bot-protected-or-rate-limited

| Status | URL | Alternative | Sources |
| ---: | --- | --- | --- |
| 202 | <https://dblp.org/pid/346/2173.html> | [DBLP author record (XML)](https://api.dblp.org/v1/pid/346/2173.xml) (record) · [Source notes](../discovery.html#access-f68c4101a4a6) | discovery.html, pages/DISCOVERY.md, pages/LINKS.md |
| 403 | <https://europepmc.org/search?query=AUTH:%22Daniel%20Ari%20Friedman%22> | [Live exact author results (JSON)](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=AUTH%3A%22Daniel%20Ari%20Friedman%22&format=json&pageSize=10) (record) · [Source notes](../discovery.html#access-a9979980a080) | discovery.html, pages/DISCOVERY.md, pages/LINKS.md |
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

## timeout

| Status | URL | Alternative | Sources |
| ---: | --- | --- | --- |
| 0 | <https://loop.frontiersin.org/people/220679/overview> | [Archived profile](https://web.archive.org/web/20261001082733/https://loop.frontiersin.org/people/220679/overview) (record) · [Source notes](../discovery.html#access-971dcb2ac185) | discovery.html, pages/LINKS.md |
| 0 | <https://www.christies.com/en/lot/lot-6337619> | [Archived lot](https://web.archive.org/web/20261023173148/https://www.christies.com/en/lot/lot-6337619) (record) · [Source notes](../discovery.html#access-01a543da0e07) | art.html, discovery.html, media.html |
| 0 | <https://www.christies.com/en/stories/a-to-z-nft-collecting-guide-b9f875b864c7488eb094595ced7d60cd> | [Archived guide](https://web.archive.org/web/20251013022111/https://www.christies.com/en/stories/a-to-z-nft-collecting-guide-b9f875b864c7488eb094595ced7d60cd) (record) · [Source notes](../discovery.html#access-b2bc8452c0a6) | discovery.html, pages/EVIDENCE.md, pages/LINKS.md |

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
| 403 | <https://doi.org/10.7551/mitpress/12441.001.0001> | [Crossref (JSON)](https://api.crossref.org/works/10.7551/mitpress/12441.001.0001) (record) · [Source notes](../discovery.html#access-1c049a6ee4bc) | README.md, discovery.html, index.html |
