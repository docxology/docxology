# External Link Triage

Scoped network-link triage for public-facing repository hubs.

- Source report: `reports/external_links_2026-12-14.json`
- Checked URLs: 1255
- OK: 1067
- Warnings: 188

## Categories

| Category | Count | Meaning |
| --- | ---: | --- |
| `bot-protected-or-rate-limited` | 171 | Likely blocks automated checks; verify manually before replacing. |
| `needs-replacement` | 2 | Returned 404 (or the DOI handle registry reports the DOI as not found) and should be replaced or removed if no longer valid. |
| `ok` | 1067 | Returned a 2xx/3xx response. |
| `timeout` | 5 | Timed out under the bounded checker timeout. |
| `upstream-transient` | 1 | Server-side outage or temporary upstream failure. |
| `verified-via-doi-registry` | 9 | DOI landing page returned 403/429, but the doi.org handle registry confirms the DOI is registered; the page itself is unverified. |

## bot-protected-or-rate-limited

| Status | URL | Sources |
| ---: | --- | --- |
| 403 | <https://direct.mit.edu/books/oa-monograph/5299/Active-InferenceThe-Free-Energy-Principle-in-Mind> | README.md, index.html, pages/PROFILE.md |
| 403 | <https://europepmc.org/search?query=AUTH:%22Daniel%20Ari%20Friedman%22> | discovery.html, domain-biomedicine.html, pages/DISCOVERY.md |
| 429 | <https://github.com/docxology/ntqr_allotment/releases/tag/v0.1.0> | pages/SOFTWARE.md, software.html |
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
| 429 | <https://github.com/docxology/template_advanced_literature_review/releases/tag/v0.1.0> | domain-computational.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://github.com/docxology/template_autopoiesis> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_autopoiesis#software> | software.html |
| 429 | <https://github.com/docxology/template_autopoiesis/releases/tag/v1.0.1> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_autoresearch_project> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_autoresearch_project#software> | software.html |
| 429 | <https://github.com/docxology/template_autoresearch_project/releases/tag/v0.3.2> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_autoscientists> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_autoscientists#software> | software.html |
| 429 | <https://github.com/docxology/template_autoscientists/releases/tag/v1.0.2> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_bioinformatics_project> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_bioinformatics_project#software> | software.html |
| 429 | <https://github.com/docxology/template_bioinformatics_project/releases/tag/v0.1.0> | pages/SOFTWARE.md, software.html |

## needs-replacement

| Status | URL | Sources |
| ---: | --- | --- |
| 404 | <https://github.com/docxology/docxology/tree/main/papers/2026_ActiveInferenceJournal> | publications.html |
| 404 | <https://github.com/docxology/docxology/tree/main/papers/2026_PersonalYouTube> | publications.html |

## timeout

| Status | URL | Sources |
| ---: | --- | --- |
| 0 | <https://grantome.com/grant/NSF/DBI-2010290> | pages/EVIDENCE.md, pages/EVIDENCE.md |
| 0 | <https://www.christies.com/en/lot/lot-6337619> | art.html, media.html, pages/EVIDENCE.md |
| 0 | <https://www.christies.com/en/stories/a-to-z-nft-collecting-guide-b9f875b864c7488eb094595ced7d60cd> | pages/EVIDENCE.md, pages/EVIDENCE.md |
| 0 | <https://zenodo.org/records/24094526> | pages/SOFTWARE.md, software.html |
| 0 | <https://zenodo.org/records/24522522/files/fep_evolution-0.1.0.pdf> | pages/SOFTWARE.md, software.html |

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
