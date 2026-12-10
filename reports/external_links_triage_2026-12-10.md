# External Link Triage

Scoped network-link triage for public-facing repository hubs.

- Source report: `reports/external_links_2026-12-10.json`
- Checked URLs: 1204
- OK: 867
- Warnings: 337

## Categories

| Category | Count | Meaning |
| --- | ---: | --- |
| `bot-protected-or-rate-limited` | 176 | Likely blocks automated checks; verify manually before replacing. |
| `connection-failure` | 2 | Could not connect during this run. |
| `ok` | 867 | Returned a 2xx/3xx response. |
| `timeout` | 11 | Timed out under the bounded checker timeout. |
| `upstream-transient` | 2 | Server-side outage or temporary upstream failure. |
| `verified-via-doi-registry` | 146 | DOI landing page returned 403/429, but the doi.org handle registry confirms the DOI is registered; the page itself is unverified. |

## bot-protected-or-rate-limited

| Status | URL | Sources |
| ---: | --- | --- |
| 403 | <https://direct.mit.edu/books/oa-monograph/5299/Active-InferenceThe-Free-Energy-Principle-in-Mind> | README.md, index.html, pages/PROFILE.md |
| 403 | <https://europepmc.org/search?query=AUTH:%22Daniel%20Ari%20Friedman%22> | discovery.html, domain-biomedicine.html, pages/DISCOVERY.md |
| 429 | <https://github.com/docxology/mhh#software> | software.html |
| 429 | <https://github.com/docxology/millennium_audit> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/millennium_audit#software> | software.html |
| 429 | <https://github.com/docxology/multi-time> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/multi-time#software> | software.html |
| 429 | <https://github.com/docxology/nockchain-migration> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/nockchain-migration#software> | software.html |
| 429 | <https://github.com/docxology/ntqr_allotment> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/ntqr_allotment#software> | software.html |
| 429 | <https://github.com/docxology/ntqr_allotment/releases/tag/v0.1.0> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/ntqr_llm> | pages/SOFTWARE.md, pages/SOFTWARE.md, repositories.html |
| 429 | <https://github.com/docxology/ntqr_llm#software> | software.html |
| 429 | <https://github.com/docxology/ntqr_llm/releases/tag/v1.0.0> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/ntqr_llm_personas> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/ntqr_llm_personas#software> | software.html |
| 429 | <https://github.com/docxology/obsidian-construction-from-text> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/obsidian-construction-from-text#software> | software.html |
| 429 | <https://github.com/docxology/opentir> | domain-cognitive-security.html, domain-cognitive-security.html, pages/DOMAINS.md |
| 429 | <https://github.com/docxology/opentir#software> | software.html |
| 429 | <https://github.com/docxology/opentir/releases/tag/v1.1.0> | domain-cognitive-security.html, pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/p3if> | domain-cognitive-security.html, domain-cognitive-security.html, pages/DOMAINS.md |
| 429 | <https://github.com/docxology/p3if#software> | software.html |
| 429 | <https://github.com/docxology/p3if/releases/tag/v2.5.0> | domain-cognitive-security.html, pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/pragmatism_blake> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/pragmatism_blake#software> | software.html |
| 429 | <https://github.com/docxology/prior_cognitive_art> | repositories.html |
| 429 | <https://github.com/docxology/py-CIPro> | README.md, domain-computational.html, pages/SOFTWARE.md |
| 429 | <https://github.com/docxology/py-CIPro#software> | software.html |
| 429 | <https://github.com/docxology/py-CIPro/releases/tag/v0.9.3> | domain-computational.html, pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/qr_live_protocol> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/qr_live_protocol#software> | software.html |
| 429 | <https://github.com/docxology/qr_live_protocol/releases/tag/v1.5.0> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/realizing_emptiness> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/realizing_emptiness#software> | software.html |
| 429 | <https://github.com/docxology/realizing_emptiness/releases/tag/v3.0.1> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/reason> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/reason#software> | software.html |
| 429 | <https://github.com/docxology/red_line> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/red_line#software> | software.html |
| 429 | <https://github.com/docxology/red_line/releases/tag/v0.5.2> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/region-intel> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/region-intel#software> | software.html |
| 429 | <https://github.com/docxology/reno-nv-intel> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/reno-nv-intel#software> | software.html |
| 429 | <https://github.com/docxology/rikishi> | README.md, pages/SOFTWARE.md, repositories.html |
| 429 | <https://github.com/docxology/rikishi#software> | software.html |
| 429 | <https://github.com/docxology/rikishi/releases/tag/v1.1.0> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/rsv-forecast-hub> | repositories-forks.html |
| 429 | <https://github.com/docxology/service> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/service#software> | software.html |
| 429 | <https://github.com/docxology/silver_line> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/silver_line#software> | software.html |
| 429 | <https://github.com/docxology/silver_line/releases/tag/v0.5.0> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/snake> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/snake#software> | software.html |
| 429 | <https://github.com/docxology/steganographer> | domain-computational.html, pages/DOMAINS.md, pages/SOFTWARE.md |
| 429 | <https://github.com/docxology/steganographer#software> | software.html |
| 429 | <https://github.com/docxology/steganographer/releases/tag/v0.9.1> | domain-computational.html, pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/sunspot> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/sunspot#software> | software.html |
| 429 | <https://github.com/docxology/symergetics> | domain-art-synergetics.html, pages/DOMAINS.md, pages/SOFTWARE.md |
| 429 | <https://github.com/docxology/symergetics#software> | software.html |
| 429 | <https://github.com/docxology/symergetics/releases/tag/1.4.0> | domain-art-synergetics.html, pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template> | domain-computational.html, domain-computational.html, pages/DOMAINS.md |
| 429 | <https://github.com/docxology/template#software> | software.html |
| 429 | <https://github.com/docxology/template-pitch-deck> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template-pitch-deck#software> | software.html |
| 429 | <https://github.com/docxology/template-pitch-deck/releases/tag/v1.0.2> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template-release-smoke> | repositories.html |
| 429 | <https://github.com/docxology/template/releases/tag/v5.0.0> | domain-computational.html, pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_active_inference> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_active_inference#software> | software.html |
| 429 | <https://github.com/docxology/template_active_inference/releases/tag/v0.3.2> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_advanced_literature_review> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_advanced_literature_review#software> | software.html |
| 429 | <https://github.com/docxology/template_advanced_literature_review/releases/tag/v0.1.0> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_autopoiesis> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_autopoiesis#software> | software.html |

## connection-failure

| Status | URL | Sources |
| ---: | --- | --- |
| 0 | <https://www.complexityadventures.com/> | pages/LINKS.md, pages/PROFILE.md |
| 0 | <https://www.complexityadventures.com/organizers/2> | pages/LINKS.md |

## timeout

| Status | URL | Sources |
| ---: | --- | --- |
| 0 | <https://grantome.com/grant/NSF/DBI-2010290> | pages/EVIDENCE.md, pages/EVIDENCE.md |
| 0 | <https://www.christies.com/en/lot/lot-6337619> | art.html, media.html, pages/EVIDENCE.md |
| 0 | <https://www.christies.com/en/stories/a-to-z-nft-collecting-guide-b9f875b864c7488eb094595ced7d60cd> | pages/EVIDENCE.md, pages/EVIDENCE.md |
| 0 | <https://zenodo.org/api/records?q=metadata.creators.person_or_org.identifiers.identifier%3A%220000-0001-6232-9096%22> | discovery.html, domain-active-inference.html, domain-aii-ecosystem.html |
| 0 | <https://zenodo.org/api/records?q=metadata.creators.person_or_org.name%3A%22Friedman%2C%20Daniel%20Ari%22> | domain-active-inference.html, domain-aii-ecosystem.html, domain-art-synergetics.html |
| 0 | <https://zenodo.org/records/21388457> | blake-pathway.html |
| 0 | <https://zenodo.org/records/23607007> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/23902909> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/23955189> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/23987623> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/24094527> | pages/SOFTWARE.md, software.html |

## upstream-transient

| Status | URL | Sources |
| ---: | --- | --- |
| 503 | <https://dfri.people.stanford.edu/> | pages/LINKS.md |
| 500 | <https://zenodo.org/records/24987646> | pages/SOFTWARE.md, software.html |

## verified-via-doi-registry

| Status | URL | Sources |
| ---: | --- | --- |
| 403 | <https://doi.org/10.1002/asi.24900> | cognitive-security.html, cognitive-security.html, domain-cognitive-security.html |
| 403 | <https://doi.org/10.1002/ece3.70063> | domain-entomology.html, domain-entomology.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.1093/molbev/msu292> | domain-biomedicine.html, domain-biomedicine.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.1098/rspb.2016.0841> | domain-entomology.html, insect-cognition.html, insect-cognition.html |
| 403 | <https://doi.org/10.1111/mec.13964> | domain-entomology.html, pages/BIBLIOGRAPHY.md, publications.html |
| 403 | <https://doi.org/10.1126/science.aag1520> | domain-aii-ecosystem.html, pages/BIBLIOGRAPHY.md, publications.html |
| 403 | <https://doi.org/10.1126/science.abg0904> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 403 | <https://doi.org/10.1146/annurev-neuro-070815-013927> | domain-entomology.html, domain-entomology.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.3109/09553002.2016.1144941> | domain-biomedicine.html, domain-biomedicine.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.20417104> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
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
| 429 | <https://doi.org/10.5281/zenodo.20747834> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20749817> | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.20786638> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20789899> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20804585> | pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.20834846> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20931955> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20931964> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.20976824> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21047573> | blake-pathway.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.21074926> | pages/SOFTWARE.md, software.html, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21083779> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21086292> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21086548> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21137276> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21176000> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21227869> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.21281509> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21298883> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21298885> | domain-entomology.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.21298888> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21298890> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21298892> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21298894> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21316510> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21330636> | domain-cognitive-security.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.21388456> | blake-pathway.html, domain-art-synergetics.html, domain-art-synergetics.html |
| 429 | <https://doi.org/10.5281/zenodo.21418687> | pages/SOFTWARE.md, software.html, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21418782> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21419693> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21513254> | domain-computational.html, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21513316> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21513385> | pages/SOFTWARE.md, software.html, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21513392> | domain-cognitive-security.html, pages/SOFTWARE.md, software.html |
| 429 | <https://doi.org/10.5281/zenodo.21513412> | domain-computational.html, pages/SOFTWARE.md, software.html |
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
