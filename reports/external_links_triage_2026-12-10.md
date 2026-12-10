# External Link Triage

Scoped network-link triage for public-facing repository hubs.

- Source report: `reports/external_links_2026-12-10.json`
- Checked URLs: 1204
- OK: 403
- Warnings: 801

## Categories

| Category | Count | Meaning |
| --- | ---: | --- |
| `bot-protected-or-rate-limited` | 634 | Likely blocks automated checks; verify manually before replacing. |
| `connection-failure` | 2 | Could not connect during this run. |
| `ok` | 403 | Returned a 2xx/3xx response. |
| `timeout` | 4 | Timed out under the bounded checker timeout. |
| `upstream-transient` | 1 | Server-side outage or temporary upstream failure. |
| `verified-via-doi-registry` | 160 | DOI landing page returned 403/429, but the doi.org handle registry confirms the DOI is registered; the page itself is unverified. |

## bot-protected-or-rate-limited

| Status | URL | Sources |
| ---: | --- | --- |
| 403 | <https://direct.mit.edu/books/oa-monograph/5299/Active-InferenceThe-Free-Energy-Principle-in-Mind> | README.md, index.html, pages/PROFILE.md |
| 429 | <https://doi.org/10.5281/zenodo.4383229> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.5750934> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 403 | <https://europepmc.org/search?query=AUTH:%22Daniel%20Ari%20Friedman%22> | discovery.html, domain-biomedicine.html, pages/DISCOVERY.md |
| 429 | <https://github.com/ActiveInferenceInstitute> | index.html, pages/DISCOVERY.md, pages/LINKS.md |
| 429 | <https://github.com/ActiveInferenceInstitute/.github> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/.github#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/AEOS> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/AEOS#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/ATLAS> | domain-cognitive-security.html, domain-cognitive-security.html, pages/DOMAINS.md |
| 429 | <https://github.com/ActiveInferenceInstitute/ATLAS#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/ActInf_RxInfer> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/ActInf_RxInfer#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/ActiveBlockference#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/ActiveBlockference/tree/v0.1> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/ActiveInferAnts> | domain-entomology.html |
| 429 | <https://github.com/ActiveInferenceInstitute/ActiveInferenceCategoryTheory> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/ActiveInferenceCategoryTheory#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/ActiveInferenceImplementations> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/ActiveInferenceImplementations#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/ActiveInferenceJournal> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/ActiveInferenceJournal#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/ActiveInferenceJournal/releases/tag/v2.0.0> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Active_Cardference> | domain-active-inference.html, pages/SOFTWARE.md, repositories.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Active_Cardference#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Active_Cardference/releases/tag/paper-v1> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Active_Chessference> | domain-active-inference.html, pages/SOFTWARE.md, repositories.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Active_Chessference#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Active_Chessference/releases/tag/paper-v1> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Active_Fedference> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Active_Fedference#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Active_Fedference/releases/tag/v1.1.0> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Active_InferAnts> | computational-entomology.html, domain-active-inference.html, domain-entomology.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Active_InferAnts#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Active_InferAnts/releases/tag/1.2> | domain-active-inference.html, domain-entomology.html, pages/SOFTWARE.md |
| 429 | <https://github.com/ActiveInferenceInstitute/Active_Inference_Ontology> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Active_Inference_Ontology#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Active_Inference_Ontology/releases/tag/2026.12.03> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Active_Inference_Un0> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Active_Inference_Un0#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Active_Skillference> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Active_Skillference#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Active_Skillference/releases/tag/v1.0.1> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Biofirm#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Bots> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Bots#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/CEREBRUM> | domain-active-inference.html, domain-active-inference.html, pages/SOFTWARE.md |
| 429 | <https://github.com/ActiveInferenceInstitute/CEREBRUM#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/CEREBRUM/releases/tag/1.4> | domain-active-inference.html, pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/COGANT> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/COGANT#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/FEP_Evolution> | domain-active-inference.html, pages/SOFTWARE.md, repositories.html |
| 429 | <https://github.com/ActiveInferenceInstitute/FEP_Evolution#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/FEP_Evolution/releases/tag/v0.1.0> | domain-active-inference.html, pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/FieldShifter> | domain-computational.html, pages/SOFTWARE.md, repositories.html |
| 429 | <https://github.com/ActiveInferenceInstitute/FieldShifter#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/FieldShifter/releases/tag/v0.3.0> | domain-computational.html, pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/GEN24> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/GEN24#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/GEO_INFER> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/GEO_INFER/releases/tag/v0.5.0> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Garden-of-Iris> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Generalized_Notation_Notation> | active-inference.html, domain-active-inference.html, pages/DOMAINS.md |
| 429 | <https://github.com/ActiveInferenceInstitute/Generalized_Notation_Notation#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Generalized_Notation_Notation/releases/tag/v6.0.0> | domain-active-inference.html, pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/ISSS> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/ISSS#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Journal_Utilities> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Journal_Utilities#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Journal_Utilities/releases/tag/v1.1.0> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Knowledge-Engineering> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Knowledge-Engineering#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Knowledge-Engineering/releases/tag/2022.1> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/NoOrg> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/NoOrg#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Parr_et_al_2022_ActInf_Textbook> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Parr_et_al_2022_ActInf_Textbook#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Research-Discovery-Engine> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Research-Discovery-Engine#software> | software.html |
| 429 | <https://github.com/ActiveInferenceInstitute/Research-Discovery-Engine/releases/tag/0.01> | pages/SOFTWARE.md, software.html |

## connection-failure

| Status | URL | Sources |
| ---: | --- | --- |
| 0 | <https://www.complexityadventures.com/> | pages/LINKS.md, pages/PROFILE.md |
| 0 | <https://www.complexityadventures.com/organizers/2> | pages/LINKS.md |

## timeout

| Status | URL | Sources |
| ---: | --- | --- |
| 0 | <https://doi.org/10.5281/zenodo.24910333> | domain-computational.html, domain-computational.html, domain-computational.html |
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
| 403 | <https://doi.org/10.1098/rspb.2016.0841> | domain-entomology.html, insect-cognition.html, insect-cognition.html |
| 403 | <https://doi.org/10.1111/mec.13964> | domain-entomology.html, pages/BIBLIOGRAPHY.md, publications.html |
| 403 | <https://doi.org/10.1126/science.aag1520> | domain-aii-ecosystem.html, pages/BIBLIOGRAPHY.md, publications.html |
| 403 | <https://doi.org/10.1126/science.abg0904> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 403 | <https://doi.org/10.1146/annurev-neuro-070815-013927> | domain-entomology.html, domain-entomology.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.3109/09553002.2016.1144941> | domain-biomedicine.html, domain-biomedicine.html, pages/BIBLIOGRAPHY.md |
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
| 429 | <https://doi.org/10.5281/zenodo.22134547> | domain-cognitive-security.html, domain-cognitive-security.html, pages/BIBLIOGRAPHY.md |
| 429 | <https://doi.org/10.5281/zenodo.22243472> | domain-cognitive-security.html, pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md |
| 429 | <https://doi.org/10.5281/zenodo.22409418> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.22663906> | pages/BIBLIOGRAPHY.md, pages/SOFTWARE.md, publications.html |
| 429 | <https://doi.org/10.5281/zenodo.22663907> | pages/SOFTWARE.md, software.html |
