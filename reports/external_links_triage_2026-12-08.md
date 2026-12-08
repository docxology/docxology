# External Link Triage

Scoped network-link triage for public-facing repository hubs.

- Source report: `reports/external_links_2026-12-08.json`
- Checked URLs: 1194
- OK: 826
- Warnings: 368

## Categories

| Category | Count | Meaning |
| --- | ---: | --- |
| `bot-protected-or-rate-limited` | 141 | Likely blocks automated checks; verify manually before replacing. |
| `connection-failure` | 2 | Could not connect during this run. |
| `ok` | 826 | Returned a 2xx/3xx response. |
| `timeout` | 3 | Timed out under the bounded checker timeout. |
| `upstream-transient` | 1 | Server-side outage or temporary upstream failure. |
| `verified-via-doi-registry` | 221 | DOI landing page returned 403/429, but the doi.org handle registry confirms the DOI is registered; the page itself is unverified. |

## bot-protected-or-rate-limited

| Status | URL | Sources |
| ---: | --- | --- |
| 403 | <https://direct.mit.edu/books/oa-monograph/5299/Active-InferenceThe-Free-Energy-Principle-in-Mind> | README.md, index.html, pages/PROFILE.md |
| 403 | <https://europepmc.org/search?query=AUTH:%22Daniel%20Ari%20Friedman%22> | discovery.html, domain-biomedicine.html, pages/DISCOVERY.md |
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
| 429 | <https://github.com/docxology/template_code_project> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_code_project#software> | software.html |
| 429 | <https://github.com/docxology/template_code_project/releases/tag/v2.5.2> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_data_descriptor> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_data_descriptor#software> | software.html |
| 429 | <https://github.com/docxology/template_data_descriptor/releases/tag/v0.1.0> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_eda_notebook> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_eda_notebook#software> | software.html |
| 429 | <https://github.com/docxology/template_eda_notebook/releases/tag/v1.0.0> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_formal> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_formal#software> | software.html |
| 429 | <https://github.com/docxology/template_formal/releases/tag/v0.1.0> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_gold_refinement> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_gold_refinement#software> | software.html |
| 429 | <https://github.com/docxology/template_gold_refinement/releases/tag/v0.1.0> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_literature_meta_analysis> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_literature_meta_analysis#software> | software.html |
| 429 | <https://github.com/docxology/template_literature_meta_analysis/releases/tag/v0.1.0> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_madlib> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_madlib#software> | software.html |
| 429 | <https://github.com/docxology/template_madlib/releases/tag/v0.1.1> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_methods_paper> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_methods_paper#software> | software.html |
| 429 | <https://github.com/docxology/template_methods_paper/releases/tag/v1.0.0> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_newspaper> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_newspaper#software> | software.html |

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
| 403 | <https://doi.org/10.1098/rspb.2016.0841> | insect-cognition.html, insect-cognition.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.1111/mec.13964> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 403 | <https://doi.org/10.1126/science.aag1520> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 403 | <https://doi.org/10.1126/science.abg0904> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 403 | <https://doi.org/10.1146/annurev-neuro-070815-013927> | domain-entomology.html, domain-entomology.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.3109/09553002.2016.1144941> | domain-biomedicine.html, domain-biomedicine.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.3390/arts7030039> | domain-art-synergetics.html, domain-art-synergetics.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.3390/e25070964> | domain-active-inference.html, domain-active-inference.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.3390/e26040303> | domain-active-inference.html, domain-active-inference.html, insect-cognition.html |
| 403 | <https://doi.org/10.3390/e27050459> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.18807970> | blake-pathway.html, domain-art-synergetics.html, domain-art-synergetics.html |
| 429 | <https://doi.org/10.5281/zenodo.20144983> | blake-pathway.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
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
| 429 | <https://doi.org/10.5281/zenodo.21298885> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21298888> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21298890> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21298892> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21298894> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21316510> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.21330636> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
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
