# External Link Triage

Scoped network-link triage for public-facing repository hubs.

- Source report: `reports/external_links_2026-12-15.json`
- Checked URLs: 1301
- OK: 1175
- Warnings: 126

## Categories

| Category | Count | Meaning |
| --- | ---: | --- |
| `bot-protected-or-rate-limited` | 17 | Likely blocks automated checks; verify manually before replacing. |
| `ok` | 1175 | Returned a 2xx/3xx response. |
| `timeout` | 2 | Timed out under the bounded checker timeout. |
| `upstream-transient` | 1 | Server-side outage or temporary upstream failure. |
| `verified-via-doi-registry` | 106 | DOI landing page returned 403/429, but the doi.org handle registry confirms the DOI is registered; the page itself is unverified. |

## bot-protected-or-rate-limited

| Status | URL | Sources |
| ---: | --- | --- |
| 429 | <https://api.crossref.org/works?filter=orcid:0000-0001-6232-9096> | discovery.html, domain-active-inference.html, domain-active-inference.html |
| 403 | <https://direct.mit.edu/books/oa-monograph/5299/Active-InferenceThe-Free-Energy-Principle-in-Mind> | README.md, index.html, pages/PROFILE.md |
| 403 | <https://europepmc.org/search?query=AUTH:%22Daniel%20Ari%20Friedman%22> | discovery.html, domain-biomedicine.html, pages/DISCOVERY.md |
| 403 | <https://medium.com/@curiocards/daniel-friedman-decentralized-beauty-nft-art-and-ants-7dc664b72534> | index.html, media.html, pages/LINKS.md |
| 403 | <https://mitpress.mit.edu/9780262045353/active-inference/> | active-inference.html, active-inference.html, active-inference.html |
| 403 | <https://mitpress.mit.edu/9780262050951/fundamentals-of-active-inference/> | README.md, active-inference.html, active-inference.html |
| 403 | <https://philpapers.org/rec/MUEFOC> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 403 | <https://philpeople.org/profiles/daniel-ari-friedman> | pages/LINKS.md |
| 403 | <https://projects.propublica.org/nonprofits/organizations/882985125> | domain-aii-ecosystem.html, pages/EVIDENCE.md, pages/EVIDENCE.md |
| 403 | <https://scholargps.com/scholars/96885945987887/daniel-ari-friedman> | pages/LINKS.md |
| 403 | <https://sciprofiles.com/profile/447575> | pages/LINKS.md |
| 403 | <https://troncale.sched.com/> | domain-presentations-media.html |
| 999 | <https://www.linkedin.com/in/danielarifriedman> | pages/LINKS.md |
| 403 | <https://www.researchgate.net/profile/Daniel-Friedman-2> | index.html, index.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://www.science.org/doi/10.1126/science.abg0904> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 403 | <https://www.udemy.com/course/communication-for-remote-teams/> | domain-presentations-media.html, index.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://www.udemy.com/course/keybase-for-remote-teams/> | domain-presentations-media.html, pages/BIBLIOGRAPHY.md, pages/LINKS.md |

## timeout

| Status | URL | Sources |
| ---: | --- | --- |
| 0 | <https://www.christies.com/en/lot/lot-6337619> | art.html, media.html, pages/EVIDENCE.md |
| 0 | <https://www.christies.com/en/stories/a-to-z-nft-collecting-guide-b9f875b864c7488eb094595ced7d60cd> | pages/EVIDENCE.md, pages/EVIDENCE.md |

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
| 403 | <https://doi.org/10.3390/arts7030039> | domain-art-synergetics.html, domain-art-synergetics.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.3390/e25070964> | domain-active-inference.html, domain-active-inference.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.3390/e26040303> | domain-active-inference.html, domain-active-inference.html, insect-cognition.html |
| 403 | <https://doi.org/10.3390/e27050459> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20144983> | blake-pathway.html, domain-art-synergetics.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.20286170> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20286171> | updates.html |
| 429 | <https://doi.org/10.5281/zenodo.20286477> | domain-biomedicine.html, domain-computational.html, domain-presentations-media.html |
| 429 | <https://doi.org/10.5281/zenodo.20286478> | pages/SOFTWARE.md, software.html, updates.html |
| 429 | <https://doi.org/10.5281/zenodo.20396328> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20417016> | neurosymbolic-ai.html, neurosymbolic-ai.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.20417021> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20417104> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20417136> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20418904> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20419007> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20420556> | computational-entomology.html, computational-entomology.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.20450880> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20450970> | pages/SOFTWARE.md, software.html, software.html |
| 429 | <https://doi.org/10.5281/zenodo.20453879> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20469500> | discovery.html, updates.html |
| 429 | <https://doi.org/10.5281/zenodo.20482025> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20482026> | pages/SOFTWARE.md, software.html, software.html |
| 429 | <https://doi.org/10.5281/zenodo.20498699> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.20533125> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20533669> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20533675> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20584820> | pages/DISCOVERY.md, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.20614908> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20693216> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20705350> | computational-entomology.html, computational-entomology.html, neurosymbolic-ai.html |
| 429 | <https://doi.org/10.5281/zenodo.20705351> | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.20732274> | neurosymbolic-ai.html, neurosymbolic-ai.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.22833491> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23066904> | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23196891> | pages/SOFTWARE.md, software.html, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23306200> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.23321280> | domain-active-inference.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.23372602> | domain-cognitive-security.html, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23380253> | pages/SOFTWARE.md, software.html, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23397452> | domain-active-inference.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.23402516> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.23404028> | pages/SOFTWARE.md, software.html, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23484107> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.23670187> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.23676081> | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23900582> | blake-pathway.html, domain-entomology.html, domain-entomology.html |
| 429 | <https://doi.org/10.5281/zenodo.23900616> | README.md, blake-pathway.html, domain-art-synergetics.html |
| 429 | <https://doi.org/10.5281/zenodo.23922457> | pages/SOFTWARE.md, software.html, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23986504> | domain-presentations-media.html, domain-presentations-media.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.23987622> | pages/SOFTWARE.md, software.html, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23987670> | README.md, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.24034464> | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24061758> | pages/SOFTWARE.md, software.html, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24062584> | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24069255> | cognitive-security.html, cognitive-security.html, domain-cognitive-security.html |
| 429 | <https://doi.org/10.5281/zenodo.24069414> | domain-cognitive-security.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.24069423> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.24069433> | cognitive-security.html, cognitive-security.html, neurosymbolic-ai.html |
| 429 | <https://doi.org/10.5281/zenodo.24069438> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.24069450> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.24069456> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.24069474> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.24069487> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.4170025> | cognitive-security.html, cognitive-security.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.4383229> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.4624298> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.5034808> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.5565577> | cognitive-security.html, cognitive-security.html, domain-cognitive-security.html |
| 429 | <https://doi.org/10.5281/zenodo.5573946> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.5750934> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
