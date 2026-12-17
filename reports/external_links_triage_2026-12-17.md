# External Link Triage

Scoped network-link triage for public-facing repository hubs.

- Source report: `reports/external_links_2026-12-17.json`
- Checked URLs: 1371
- OK: 1345
- Warnings: 26
- Same record, work or query: 21
- Related context only: 5
- Without a checked alternative: 0

Alternatives require a successful GET in this scan. The original warnings remain visible. See the [access directory](../pages/LINKS.md#access-alternatives) for limits and full texts.

## Categories

| Category | Count | Meaning |
| --- | ---: | --- |
| `bot-protected-or-rate-limited` | 13 | Likely blocks automated checks; verify manually before replacing. |
| `ok` | 1345 | Returned a 2xx/3xx response. |
| `timeout` | 2 | Timed out under the bounded checker timeout. |
| `upstream-transient` | 1 | Server-side outage or temporary upstream failure. |
| `verified-via-doi-registry` | 10 | DOI landing page returned 403/429, but the doi.org handle registry confirms the DOI is registered; the page itself is unverified. |

## bot-protected-or-rate-limited

| Status | URL | Alternative | Sources |
| ---: | --- | --- | --- |
| 403 | <https://europepmc.org/search?query=AUTH:%22Daniel%20Ari%20Friedman%22> | [Results from December 16, 2026](https://raw.githubusercontent.com/docxology/docxology/fded1dd445e8ea6541719276506d5f4f3f319084/reports/public_source_inventory_2026-12-16.json) (record) | discovery.html, domain-biomedicine.html, pages/DISCOVERY.md |
| 403 | <https://medium.com/@curiocards/daniel-friedman-decentralized-beauty-nft-art-and-ants-7dc664b72534> | [Curio Cards artist profile](https://docs.curio.cards/the-artists/daniel-friedman) (context) | index.html, media.html, pages/LINKS.md |
| 403 | <https://mitpress.mit.edu/9780262045353/active-inference/> | [Archived edition](https://web.archive.org/web/20261205081503/https://mitpress.mit.edu/9780262045353/active-inference/) (record) | active-inference.html, pages/LINKS.md |
| 403 | <https://mitpress.mit.edu/9780262050951/fundamentals-of-active-inference/> | [Archived edition](https://web.archive.org/web/20261124113849/https://mitpress.mit.edu/9780262050951/fundamentals-of-active-inference/) (record) | README.md, active-inference.html, index.html |
| 403 | <https://philpapers.org/rec/MUEFOC> | [Authors’ release](https://github.com/FloatingPragma/observer-patch-holography/releases/tag/r2061) (record) | pages/BIBLIOGRAPHY.md, pages/LINKS.md, publications.html |
| 403 | <https://philpeople.org/profiles/daniel-ari-friedman> | [Archived profile](https://web.archive.org/web/20250913014817/https://philpeople.org/profiles/daniel-ari-friedman) (record) | pages/LINKS.md |
| 403 | <https://philpeople.org/profiles/daniel-ari-friedman/publications> | [OpenAlex record](https://api.openalex.org/works/W7242042301) (context) | pages/LINKS.md |
| 403 | <https://projects.propublica.org/nonprofits/organizations/882985125> | [ProPublica record (JSON)](https://projects.propublica.org/nonprofits/api/v2/organizations/882985125.json) (record) | domain-aii-ecosystem.html, pages/EVIDENCE.md, pages/LINKS.md |
| 403 | <https://scholargps.com/scholars/96885945987887/daniel-ari-friedman> | [ORCID](https://orcid.org/0000-0001-6232-9096) (context) | pages/LINKS.md |
| 403 | <https://troncale.sched.com/> | [Archived event](https://web.archive.org/web/20251007093844/https://troncale.sched.com/) (context) | domain-presentations-media.html, pages/LINKS.md |
| 999 | <https://www.linkedin.com/in/danielarifriedman> | [Public LinkedIn post](https://www.linkedin.com/posts/danielarifriedman_before-pragmatism-had-a-name-blakes-america-activity-7435455783934357504-tP9F) (context) | pages/LINKS.md |
| 403 | <https://www.researchgate.net/profile/Daniel-Friedman-2> | [Archived profile](https://web.archive.org/web/20260918021442/https://www.researchgate.net/profile/Daniel-Friedman-2) (record) | index.html, pages/BIBLIOGRAPHY.md, pages/LINKS.md |
| 403 | <https://www.science.org/doi/10.1126/science.abg0904> | [Crossref (JSON)](https://api.crossref.org/works/10.1126/science.abg0904) (record) | pages/BIBLIOGRAPHY.md, pages/LINKS.md, publications.html |

## timeout

| Status | URL | Alternative | Sources |
| ---: | --- | --- | --- |
| 0 | <https://www.christies.com/en/lot/lot-6337619> | [Archived lot](https://web.archive.org/web/20261023173148/https://www.christies.com/en/lot/lot-6337619) (record) | art.html, media.html, pages/EVIDENCE.md |
| 0 | <https://www.christies.com/en/stories/a-to-z-nft-collecting-guide-b9f875b864c7488eb094595ced7d60cd> | [Archived guide](https://web.archive.org/web/20251013022111/https://www.christies.com/en/stories/a-to-z-nft-collecting-guide-b9f875b864c7488eb094595ced7d60cd) (record) | pages/EVIDENCE.md, pages/LINKS.md |

## upstream-transient

| Status | URL | Alternative | Sources |
| ---: | --- | --- | --- |
| 503 | <https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=AUTH%3A%22Daniel%20Ari%20Friedman%22&format=json&pageSize=10> | [Archived inventory](https://raw.githubusercontent.com/docxology/docxology/fded1dd445e8ea6541719276506d5f4f3f319084/reports/public_source_inventory_2026-12-16.json) (record) | pages/LINKS.md |

## verified-via-doi-registry

| Status | URL | Alternative | Sources |
| ---: | --- | --- | --- |
| 403 | <https://doi.org/10.1002/asi.24900> | [Crossref (JSON)](https://api.crossref.org/works/10.1002/asi.24900) (record) | cognitive-security.html, domain-cognitive-security.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.1002/ece3.70063> | [Crossref (JSON)](https://api.crossref.org/works/10.1002/ece3.70063) (record) | domain-entomology.html, pages/BIBLIOGRAPHY.md, pages/LINKS.md |
| 403 | <https://doi.org/10.1093/molbev/msu292> | [Crossref (JSON)](https://api.crossref.org/works/10.1093/molbev/msu292) (record) | domain-biomedicine.html, pages/BIBLIOGRAPHY.md, pages/DOMAINS.md |
| 403 | <https://doi.org/10.1098/rspb.2016.0841> | [Crossref (JSON)](https://api.crossref.org/works/10.1098/rspb.2016.0841) (record) | insect-cognition.html, pages/BIBLIOGRAPHY.md, pages/LINKS.md |
| 403 | <https://doi.org/10.1111/mec.13964> | [Crossref (JSON)](https://api.crossref.org/works/10.1111/mec.13964) (record) | pages/BIBLIOGRAPHY.md, pages/LINKS.md, publications.html |
| 403 | <https://doi.org/10.1126/science.aag1520> | [Crossref (JSON)](https://api.crossref.org/works/10.1126/science.aag1520) (record) | domain-aii-ecosystem.html, pages/BIBLIOGRAPHY.md, pages/LINKS.md |
| 403 | <https://doi.org/10.1126/science.abg0904> | [Crossref (JSON)](https://api.crossref.org/works/10.1126/science.abg0904) (record) | pages/BIBLIOGRAPHY.md, pages/LINKS.md, publications.html |
| 403 | <https://doi.org/10.1146/annurev-neuro-070815-013927> | [Crossref (JSON)](https://api.crossref.org/works/10.1146/annurev-neuro-070815-013927) (record) | domain-entomology.html, pages/BIBLIOGRAPHY.md, pages/DOMAINS.md |
| 403 | <https://doi.org/10.3109/09553002.2016.1144941> | [Crossref (JSON)](https://api.crossref.org/works/10.3109/09553002.2016.1144941) (record) | domain-biomedicine.html, pages/BIBLIOGRAPHY.md, pages/DOMAINS.md |
| 403 | <https://doi.org/10.7551/mitpress/12441.001.0001> | [Crossref (JSON)](https://api.crossref.org/works/10.7551/mitpress/12441.001.0001) (record) | README.md, index.html, pages/LINKS.md |
