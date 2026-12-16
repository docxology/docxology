# External Link Triage

Scoped network-link triage for public-facing repository hubs.

- Source report: `reports/external_links_2026-12-16.json`
- Checked URLs: 1329
- OK: 1300
- Warnings: 29

## Categories

| Category | Count | Meaning |
| --- | ---: | --- |
| `bot-protected-or-rate-limited` | 15 | Likely blocks automated checks; verify manually before replacing. |
| `connection-failure` | 1 | Could not connect during this run. |
| `ok` | 1300 | Returned a 2xx/3xx response. |
| `review` | 1 | Unexpected status requiring manual review. |
| `timeout` | 2 | Timed out under the bounded checker timeout. |
| `verified-via-doi-registry` | 10 | DOI landing page returned 403/429, but the doi.org handle registry confirms the DOI is registered; the page itself is unverified. |

## bot-protected-or-rate-limited

| Status | URL | Sources |
| ---: | --- | --- |
| 403 | <https://europepmc.org/search?query=AUTH:%22Daniel%20Ari%20Friedman%22> | discovery.html, domain-biomedicine.html, pages/DISCOVERY.md |
| 403 | <https://medium.com/@curiocards/daniel-friedman-decentralized-beauty-nft-art-and-ants-7dc664b72534> | index.html, media.html, pages/LINKS.md |
| 403 | <https://mitpress.mit.edu/9780262045353/active-inference/> | active-inference.html, active-inference.html, active-inference.html |
| 403 | <https://mitpress.mit.edu/9780262050951/fundamentals-of-active-inference/> | README.md, active-inference.html, active-inference.html |
| 403 | <https://philpapers.org/rec/MUEFOC> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 403 | <https://philpeople.org/profiles/daniel-ari-friedman> | pages/LINKS.md |
| 403 | <https://philpeople.org/profiles/daniel-ari-friedman/publications> | pages/LINKS.md |
| 403 | <https://projects.propublica.org/nonprofits/organizations/882985125> | domain-aii-ecosystem.html, pages/EVIDENCE.md, pages/EVIDENCE.md |
| 403 | <https://scholargps.com/scholars/96885945987887/daniel-ari-friedman> | pages/LINKS.md |
| 403 | <https://troncale.sched.com/> | domain-presentations-media.html |
| 999 | <https://www.linkedin.com/in/danielarifriedman> | pages/LINKS.md |
| 403 | <https://www.researchgate.net/profile/Daniel-Friedman-2> | index.html, index.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://www.science.org/doi/10.1126/science.abg0904> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 403 | <https://www.udemy.com/course/communication-for-remote-teams/> | domain-presentations-media.html, index.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://www.udemy.com/course/keybase-for-remote-teams/> | domain-presentations-media.html, pages/BIBLIOGRAPHY.md, pages/LINKS.md |

## connection-failure

| Status | URL | Sources |
| ---: | --- | --- |
| 0 | <https://grantome.com/grant/NSF/DBI-2010290> | pages/EVIDENCE.md, pages/EVIDENCE.md |

## review

| Status | URL | Sources |
| ---: | --- | --- |
| 302 | <https://www.sciencemagazinedigital.org/sciencemagazine/20_may_2016?pg=24> | domain-entomology.html, pages/BIBLIOGRAPHY.md, publications.html |

## timeout

| Status | URL | Sources |
| ---: | --- | --- |
| 0 | <https://www.christies.com/en/lot/lot-6337619> | art.html, media.html, pages/EVIDENCE.md |
| 0 | <https://www.christies.com/en/stories/a-to-z-nft-collecting-guide-b9f875b864c7488eb094595ced7d60cd> | pages/EVIDENCE.md, pages/EVIDENCE.md |

## verified-via-doi-registry

| Status | URL | Sources |
| ---: | --- | --- |
| 403 | <https://doi.org/10.1002/asi.24900> | cognitive-security.html, cognitive-security.html, domain-cognitive-security.html |
| 403 | <https://doi.org/10.1002/ece3.70063> | domain-entomology.html, domain-entomology.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.1093/molbev/msu292> | domain-biomedicine.html, domain-biomedicine.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.1098/rspb.2016.0841> | domain-entomology.html, insect-cognition.html, insect-cognition.html |
| 403 | <https://doi.org/10.1111/mec.13964> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 403 | <https://doi.org/10.1126/science.aag1520> | domain-aii-ecosystem.html, pages/BIBLIOGRAPHY.md, publications.html |
| 403 | <https://doi.org/10.1126/science.abg0904> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 403 | <https://doi.org/10.1146/annurev-neuro-070815-013927> | domain-entomology.html, domain-entomology.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.3109/09553002.2016.1144941> | domain-biomedicine.html, domain-biomedicine.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.7551/mitpress/12441.001.0001> | README.md, index.html, pages/PROFILE.md |
