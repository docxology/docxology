# External Link Triage

Scoped network-link triage for public-facing repository hubs.

- Source report: `reports/external_links_2026-12-17.json`
- Checked URLs: 1374
- OK: 1346
- Warnings: 28
- Same record, work or query: 22
- Related context only: 6
- Without a checked alternative: 0

Alternatives require a successful GET in this scan. The original warnings remain visible. See the [access directory](../pages/LINKS.md#access-alternatives) for limits and full texts.

[Source review and access alternatives](link_and_identifier_review_2026-12-17.md)

## Categories

| Category | Count | Meaning |
| --- | ---: | --- |
| `bot-protected-or-rate-limited` | 16 | Likely blocks automated checks; verify manually before replacing. |
| `ok` | 1346 | Returned a 2xx/3xx response. |
| `timeout` | 2 | Timed out under the bounded checker timeout. |
| `verified-via-doi-registry` | 10 | DOI landing page returned 403/429, but the doi.org handle registry confirms the DOI is registered; the page itself is unverified. |

## bot-protected-or-rate-limited

| Status | URL | Alternative | Sources |
| ---: | --- | --- | --- |
| 202 | <https://dblp.org/pid/346/2173.html> | [DBLP author record (XML)](https://api.dblp.org/v1/pid/346/2173.xml) (record) | discovery.html, pages/DISCOVERY.md, pages/LINKS.md |
| 403 | <https://europepmc.org/search?query=AUTH:%22Daniel%20Ari%20Friedman%22> | [Results from December 16, 2026](https://raw.githubusercontent.com/docxology/docxology/fded1dd445e8ea6541719276506d5f4f3f319084/reports/public_source_inventory_2026-12-16.json) (record) | discovery.html, domain-biomedicine.html, pages/DISCOVERY.md |
| 403 | <https://medium.com/@curiocards/daniel-friedman-decentralized-beauty-nft-art-and-ants-7dc664b72534> | [Curio Cards artist profile](https://docs.curio.cards/the-artists/daniel-friedman) (context) | discovery.html, index.html, media.html |
| 403 | <https://mitpress.mit.edu/9780262045353/active-inference/> | [Archived edition](https://web.archive.org/web/20261205081503/https://mitpress.mit.edu/9780262045353/active-inference/) (record) | active-inference.html, discovery.html, pages/LINKS.md |
| 403 | <https://mitpress.mit.edu/9780262050951/fundamentals-of-active-inference/> | [Archived edition](https://web.archive.org/web/20261124113849/https://mitpress.mit.edu/9780262050951/fundamentals-of-active-inference/) (record) | README.md, active-inference.html, discovery.html |
| 403 | <https://orcid.org/0000-0001-6232-9096> | [ORCID public record (XML)](https://pub.orcid.org/v3.0/0000-0001-6232-9096) (record) | 404.html, CITATION.cff, README.md |
| 403 | <https://philpapers.org/rec/MUEFOC> | [Authors’ release](https://github.com/FloatingPragma/observer-patch-holography/releases/tag/r2061) (record) | discovery.html, pages/BIBLIOGRAPHY.md, pages/LINKS.md |
| 403 | <https://philpeople.org/profiles/daniel-ari-friedman> | [Archived profile](https://web.archive.org/web/20250913014817/https://philpeople.org/profiles/daniel-ari-friedman) (record) | discovery.html, pages/LINKS.md |
| 403 | <https://philpeople.org/profiles/daniel-ari-friedman/publications> | [OpenAlex record](https://api.openalex.org/works/W7242042301) (context) | discovery.html, pages/LINKS.md |
| 403 | <https://projects.propublica.org/nonprofits/organizations/882985125> | [ProPublica record (JSON)](https://projects.propublica.org/nonprofits/api/v2/organizations/882985125.json) (record) | discovery.html, domain-aii-ecosystem.html, pages/EVIDENCE.md |
| 403 | <https://scholargps.com/scholars/96885945987887/daniel-ari-friedman> | [ORCID public record (XML)](https://pub.orcid.org/v3.0/0000-0001-6232-9096) (context) | discovery.html, pages/LINKS.md |
| 403 | <https://troncale.sched.com/> | [Archived event](https://web.archive.org/web/20251007093844/https://troncale.sched.com/) (context) | discovery.html, domain-presentations-media.html, pages/LINKS.md |
| 999 | <https://www.linkedin.com/in/danielarifriedman> | [Public LinkedIn post](https://www.linkedin.com/posts/danielarifriedman_before-pragmatism-had-a-name-blakes-america-activity-7435455783934357504-tP9F) (context) | discovery.html, pages/LINKS.md |
| 403 | <https://www.researchgate.net/profile/Daniel-Friedman-2> | [Archived profile](https://web.archive.org/web/20260918021442/https://www.researchgate.net/profile/Daniel-Friedman-2) (record) | discovery.html, index.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://www.science.org/doi/10.1126/science.abg0904> | [Crossref (JSON)](https://api.crossref.org/works/10.1126/science.abg0904) (record) | discovery.html, pages/BIBLIOGRAPHY.md, pages/LINKS.md |
| 202 | <https://www.semanticscholar.org/search?q=%22Daniel%20Ari%20Friedman%22&sort=relevance> | [Author candidates (JSON)](https://api.semanticscholar.org/graph/v1/author/search?query=Daniel%20Ari%20Friedman&limit=10&fields=name,externalIds,url) (context) | discovery.html, pages/DISCOVERY.md, pages/LINKS.md |

## timeout

| Status | URL | Alternative | Sources |
| ---: | --- | --- | --- |
| 0 | <https://www.christies.com/en/lot/lot-6337619> | [Archived lot](https://web.archive.org/web/20261023173148/https://www.christies.com/en/lot/lot-6337619) (record) | art.html, discovery.html, media.html |
| 0 | <https://www.christies.com/en/stories/a-to-z-nft-collecting-guide-b9f875b864c7488eb094595ced7d60cd> | [Archived guide](https://web.archive.org/web/20251013022111/https://www.christies.com/en/stories/a-to-z-nft-collecting-guide-b9f875b864c7488eb094595ced7d60cd) (record) | discovery.html, pages/EVIDENCE.md, pages/LINKS.md |

## verified-via-doi-registry

| Status | URL | Alternative | Sources |
| ---: | --- | --- | --- |
| 403 | <https://doi.org/10.1002/asi.24900> | [Crossref (JSON)](https://api.crossref.org/works/10.1002/asi.24900) (record) | cognitive-security.html, discovery.html, domain-cognitive-security.html |
| 403 | <https://doi.org/10.1002/ece3.70063> | [Crossref (JSON)](https://api.crossref.org/works/10.1002/ece3.70063) (record) | discovery.html, domain-entomology.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.1093/molbev/msu292> | [Crossref (JSON)](https://api.crossref.org/works/10.1093/molbev/msu292) (record) | discovery.html, domain-biomedicine.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.1098/rspb.2016.0841> | [Crossref (JSON)](https://api.crossref.org/works/10.1098/rspb.2016.0841) (record) | discovery.html, insect-cognition.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.1111/mec.13964> | [Crossref (JSON)](https://api.crossref.org/works/10.1111/mec.13964) (record) | discovery.html, pages/BIBLIOGRAPHY.md, pages/LINKS.md |
| 403 | <https://doi.org/10.1126/science.aag1520> | [Crossref (JSON)](https://api.crossref.org/works/10.1126/science.aag1520) (record) | discovery.html, domain-aii-ecosystem.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.1126/science.abg0904> | [Crossref (JSON)](https://api.crossref.org/works/10.1126/science.abg0904) (record) | discovery.html, pages/BIBLIOGRAPHY.md, pages/LINKS.md |
| 403 | <https://doi.org/10.1146/annurev-neuro-070815-013927> | [Crossref (JSON)](https://api.crossref.org/works/10.1146/annurev-neuro-070815-013927) (record) | discovery.html, domain-entomology.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.3109/09553002.2016.1144941> | [Crossref (JSON)](https://api.crossref.org/works/10.3109/09553002.2016.1144941) (record) | discovery.html, domain-biomedicine.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.7551/mitpress/12441.001.0001> | [Crossref (JSON)](https://api.crossref.org/works/10.7551/mitpress/12441.001.0001) (record) | README.md, discovery.html, index.html |
