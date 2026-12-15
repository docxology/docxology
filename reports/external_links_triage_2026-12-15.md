# External Link Triage

Scoped network-link triage for public-facing repository hubs.

- Source report: `reports/external_links_2026-12-15.json`
- Checked URLs: 1277
- OK: 1210
- Warnings: 67

## Categories

| Category | Count | Meaning |
| --- | ---: | --- |
| `bot-protected-or-rate-limited` | 15 | Likely blocks automated checks; verify manually before replacing. |
| `ok` | 1210 | Returned a 2xx/3xx response. |
| `timeout` | 42 | Timed out under the bounded checker timeout. |
| `upstream-transient` | 1 | Server-side outage or temporary upstream failure. |
| `verified-via-doi-registry` | 9 | DOI landing page returned 403/429, but the doi.org handle registry confirms the DOI is registered; the page itself is unverified. |

## bot-protected-or-rate-limited

| Status | URL | Sources |
| ---: | --- | --- |
| 403 | <https://direct.mit.edu/books/oa-monograph/5299/Active-InferenceThe-Free-Energy-Principle-in-Mind> | README.md, index.html, pages/PROFILE.md |
| 403 | <https://europepmc.org/search?query=AUTH:%22Daniel%20Ari%20Friedman%22> | discovery.html, domain-biomedicine.html, pages/DISCOVERY.md |
| 403 | <https://medium.com/@curiocards/daniel-friedman-decentralized-beauty-nft-art-and-ants-7dc664b72534> | index.html, media.html, pages/LINKS.md |
| 403 | <https://mitpress.mit.edu/9780262045353/active-inference/> | active-inference.html, active-inference.html, active-inference.html |
| 403 | <https://mitpress.mit.edu/9780262050951/fundamentals-of-active-inference/> | README.md, active-inference.html, active-inference.html |
| 403 | <https://philpapers.org/rec/MUEFOC> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 403 | <https://philpeople.org/profiles/daniel-ari-friedman> | pages/LINKS.md |
| 403 | <https://projects.propublica.org/nonprofits/organizations/882985125> | domain-aii-ecosystem.html, pages/EVIDENCE.md, pages/EVIDENCE.md |
| 403 | <https://scholargps.com/scholars/96885945987887/daniel-ari-friedman> | pages/LINKS.md |
| 403 | <https://troncale.sched.com/> | domain-presentations-media.html |
| 999 | <https://www.linkedin.com/in/danielarifriedman> | pages/LINKS.md |
| 403 | <https://www.researchgate.net/profile/Daniel-Friedman-2> | index.html, index.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://www.science.org/doi/10.1126/science.abg0904> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 403 | <https://www.udemy.com/course/communication-for-remote-teams/> | domain-presentations-media.html, index.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://www.udemy.com/course/keybase-for-remote-teams/> | domain-presentations-media.html, pages/BIBLIOGRAPHY.md, pages/LINKS.md |

## timeout

| Status | URL | Sources |
| ---: | --- | --- |
| 0 | <https://arxiv.org/search/?query=daniel+ari+friedman&searchtype=author> | pages/LINKS.md |
| 0 | <https://grantome.com/grant/NSF/DBI-2010290> | pages/EVIDENCE.md, pages/EVIDENCE.md |
| 0 | <https://www.christies.com/en/lot/lot-6337619> | art.html, media.html, pages/EVIDENCE.md |
| 0 | <https://www.christies.com/en/stories/a-to-z-nft-collecting-guide-b9f875b864c7488eb094595ced7d60cd> | pages/EVIDENCE.md, pages/EVIDENCE.md |
| 0 | <https://zenodo.org/api/records?q=metadata.creators.person_or_org.identifiers.identifier%3A%220000-0001-6232-9096%22> | discovery.html, domain-active-inference.html, domain-aii-ecosystem.html |
| 0 | <https://zenodo.org/records/17243488> | blake-pathway.html |
| 0 | <https://zenodo.org/records/18984939> | blake-pathway.html |
| 0 | <https://zenodo.org/records/19335196> | blake-pathway.html |
| 0 | <https://zenodo.org/records/20144984> | blake-pathway.html |
| 0 | <https://zenodo.org/records/23551166> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/23631895> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/23900583> | blake-pathway.html |
| 0 | <https://zenodo.org/records/23900617> | blake-pathway.html |
| 0 | <https://zenodo.org/records/23902909> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/23921364> | blake-pathway.html, pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/23955189> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/23987623> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/24092899> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/24094526> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/24094530> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/24147321> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/24147945> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/24352380> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/24409077> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/24511763> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/24522522/files/fep_evolution-0.1.0.pdf> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/24625811> | pages/SOFTWARE.md, software.html, software.html |
| 0 | <https://zenodo.org/records/24629217> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/24635789> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/24636412> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/24636831> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/24636889> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/24636912> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/24636916> | pages/SOFTWARE.md, software.html, software.html |
| 0 | <https://zenodo.org/records/24637099> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/24637123> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/24639643> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/24747746> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/24801358> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/24987714> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/24991941> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/7519132> | blake-pathway.html |

## upstream-transient

| Status | URL | Sources |
| ---: | --- | --- |
| 503 | <https://dfri.people.stanford.edu/> | pages/LINKS.md |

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
