# External Link Triage

Scoped network-link triage for public-facing repository hubs.

- Source report: `reports/external_links_2026-12-13.json`
- Checked URLs: 1253
- OK: 1008
- Warnings: 245

## Categories

| Category | Count | Meaning |
| --- | ---: | --- |
| `bot-protected-or-rate-limited` | 55 | Likely blocks automated checks; verify manually before replacing. |
| `connection-failure` | 16 | Could not connect during this run. |
| `ok` | 1008 | Returned a 2xx/3xx response. |
| `timeout` | 2 | Timed out under the bounded checker timeout. |
| `upstream-transient` | 2 | Server-side outage or temporary upstream failure. |
| `verified-via-doi-registry` | 170 | DOI landing page returned 403/429, but the doi.org handle registry confirms the DOI is registered; the page itself is unverified. |

## bot-protected-or-rate-limited

| Status | URL | Sources |
| ---: | --- | --- |
| 403 | <https://direct.mit.edu/books/oa-monograph/5299/Active-InferenceThe-Free-Energy-Principle-in-Mind> | README.md, index.html, pages/PROFILE.md |
| 403 | <https://medium.com/@curiocards/daniel-friedman-decentralized-beauty-nft-art-and-ants-7dc664b72534> | index.html, media.html, pages/LINKS.md |
| 403 | <https://philpapers.org/rec/MUEFOC> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 403 | <https://scholargps.com/scholars/96885945987887/daniel-ari-friedman> | pages/LINKS.md |
| 403 | <https://troncale.sched.com/> | domain-presentations-media.html |
| 999 | <https://www.linkedin.com/in/danielarifriedman> | pages/LINKS.md |
| 403 | <https://www.science.org/doi/10.1126/science.abg0904> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 429 | <https://zenodo.org/records/13711302> | blake-pathway.html |
| 429 | <https://zenodo.org/records/17243488> | blake-pathway.html |
| 429 | <https://zenodo.org/records/18600041> | blake-pathway.html |
| 429 | <https://zenodo.org/records/18984939> | blake-pathway.html |
| 429 | <https://zenodo.org/records/19335196> | blake-pathway.html |
| 429 | <https://zenodo.org/records/20144984> | blake-pathway.html |
| 429 | <https://zenodo.org/records/21388457> | blake-pathway.html |
| 429 | <https://zenodo.org/records/23551166> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/23607007> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/23631895> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/23900583> | blake-pathway.html |
| 429 | <https://zenodo.org/records/23900617> | blake-pathway.html |
| 429 | <https://zenodo.org/records/23902909> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/23921364> | blake-pathway.html, pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/23955189> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/23987623> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24092899> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24094526> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24094527> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24094530> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24147321> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24147945> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24352380> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24409077> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24511763> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24522522/files/fep_evolution-0.1.0.pdf> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24625811> | pages/SOFTWARE.md, software.html, software.html |
| 429 | <https://zenodo.org/records/24629217> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24635789> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24636412> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24636831> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24636889> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24636912> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24636916> | pages/SOFTWARE.md, software.html, software.html |
| 429 | <https://zenodo.org/records/24637099> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24637123> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24639643> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24665676> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24747746> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24801358> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24987646> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24987670> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24987714> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24991934> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/24991941> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/25136395> | pages/SOFTWARE.md, software.html |
| 429 | <https://zenodo.org/records/7519132> | blake-pathway.html |
| 429 | <https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Friedman%2C%20Daniel%20Ari%22> | discovery.html, pages/DISCOVERY.md, pages/LINKS.md |

## connection-failure

| Status | URL | Sources |
| ---: | --- | --- |
| 0 | <https://activeinferenceinstitute.substack.com/> | index.html, pages/LINKS.md, pages/PROFILE.md |
| 0 | <https://doi.org/10.1016/j.cell.2017.07.046> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 0 | <https://doi.org/10.1016/j.cogsys.2023.02.005> | computational-entomology.html, computational-entomology.html, domain-entomology.html |
| 0 | <https://doi.org/10.1016/j.isci.2018.09.001> | computational-entomology.html, computational-entomology.html, domain-entomology.html |
| 0 | <https://doi.org/10.1016/j.mehy.2015.09.015> | domain-biomedicine.html, pages/BIBLIOGRAPHY.md, publications.html |
| 0 | <https://doi.org/10.1016/j.neubiorev.2023.105500> | domain-active-inference.html, domain-active-inference.html, pages/BIBLIOGRAPHY.md |
| 0 | <https://doi.org/10.1016/j.plrev.2023.06.002> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 0 | <https://doi.org/10.1016/j.plrev.2023.11.001> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 0 | <https://doi.org/10.1016/j.plrev.2024.04.010> | domain-biomedicine.html, domain-biomedicine.html, pages/BIBLIOGRAPHY.md |
| 0 | <https://doi.org/10.1016/j.yhbeh.2020.104757> | domain-entomology.html, domain-entomology.html, insect-cognition.html |
| 0 | <https://www.youtube.com/@activeinference> | videos.html, videos.html |
| 0 | <https://www.youtube.com/@danielarifriedman> | videos.html |
| 0 | <https://www.youtube.com/@danielarifriedman/playlists> | domain-presentations-media.html, index.html, media.html |
| 0 | <https://www.youtube.com/watch?v=5R3VmqrE2Zg> | domain-presentations-media.html |
| 0 | <https://youtube.com/@activeinference> | domain-presentations-media.html |
| 0 | <https://youtube.com/@danielarifriedman> | 404.html, active-inference.html, art.html |

## timeout

| Status | URL | Sources |
| ---: | --- | --- |
| 0 | <https://loop.frontiersin.org/people/220679/overview> | pages/LINKS.md |
| 0 | <https://wonderfest.org/friedman/> | index.html, media.html, pages/LINKS.md |

## upstream-transient

| Status | URL | Sources |
| ---: | --- | --- |
| 503 | <https://dfri.people.stanford.edu/> | pages/LINKS.md |
| 503 | <https://grantome.com/grant/NSF/DBI-2010290> | pages/EVIDENCE.md, pages/EVIDENCE.md |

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
| 403 | <https://doi.org/10.3109/09553002.2016.1144941> | domain-biomedicine.html, domain-biomedicine.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.21419693> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21513316> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21513385> | pages/SOFTWARE.md, software.html, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21695160> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21750800> | domain-computational.html, domain-computational.html, domain-computational.html |
| 429 | <https://doi.org/10.5281/zenodo.21754235> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21754237> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21754239> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21754241> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21754243> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21754244> | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21754245> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21763244> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21815704> | domain-cognitive-security.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.21843592> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21864003> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21865643> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21983948> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.22134545> | domain-cognitive-security.html, domain-cognitive-security.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.22134547> | domain-cognitive-security.html, domain-cognitive-security.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.22243472> | domain-cognitive-security.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.22409418> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.22663906> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.22663907> | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.22664675> | domain-biomedicine.html, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.22712650> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.22754351> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.22816187> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.22833485> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.22833486> | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.22833487> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.22833489> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.22833491> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.23066903> | domain-aii-ecosystem.html, domain-aii-ecosystem.html, pages/BIBLIOGRAPHY.md |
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
| 429 | <https://doi.org/10.5281/zenodo.24297223> | domain-computational.html, domain-computational.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.24297224> | README.md |
| 429 | <https://doi.org/10.5281/zenodo.24352379> | domain-computational.html, domain-computational.html, domain-computational.html |
| 429 | <https://doi.org/10.5281/zenodo.24352380> | README.md |
| 429 | <https://doi.org/10.5281/zenodo.24508082> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.24522521> | domain-active-inference.html, domain-active-inference.html, domain-active-inference.html |
| 429 | <https://doi.org/10.5281/zenodo.24522522> | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.24629216> | pages/SOFTWARE.md, software.html, software.html |
