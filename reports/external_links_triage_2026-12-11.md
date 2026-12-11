# External Link Triage

Scoped network-link triage for public-facing repository hubs.

- Source report: `reports/external_links_2026-12-11.json`
- Checked URLs: 1247
- OK: 951
- Warnings: 296

## Categories

| Category | Count | Meaning |
| --- | ---: | --- |
| `bot-protected-or-rate-limited` | 73 | Likely blocks automated checks; verify manually before replacing. |
| `needs-replacement` | 47 | Returned 404 (or the DOI handle registry reports the DOI as not found) and should be replaced or removed if no longer valid. |
| `ok` | 951 | Returned a 2xx/3xx response. |
| `timeout` | 3 | Timed out under the bounded checker timeout. |
| `upstream-transient` | 1 | Server-side outage or temporary upstream failure. |
| `verified-via-doi-registry` | 172 | DOI landing page returned 403/429, but the doi.org handle registry confirms the DOI is registered; the page itself is unverified. |

## bot-protected-or-rate-limited

| Status | URL | Sources |
| ---: | --- | --- |
| 403 | <https://direct.mit.edu/books/oa-monograph/5299/Active-InferenceThe-Free-Energy-Principle-in-Mind> | README.md, index.html, pages/PROFILE.md |
| 403 | <https://europepmc.org/search?query=AUTH:%22Daniel%20Ari%20Friedman%22> | discovery.html, domain-biomedicine.html, pages/DISCOVERY.md |
| 429 | <https://github.com/docxology/template_madlib> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_madlib/releases/tag/v0.1.1> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_methods_paper> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_methods_paper#software> | software.html |
| 429 | <https://github.com/docxology/template_methods_paper/releases/tag/v2.0.0> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_newspaper> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_newspaper#software> | software.html |
| 429 | <https://github.com/docxology/template_newspaper/releases/tag/v1.0.3> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_pools_rules_tools> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_pools_rules_tools#software> | software.html |
| 429 | <https://github.com/docxology/template_pools_rules_tools/releases/tag/v1.0.0> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_prose_project> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_prose_project#software> | software.html |
| 429 | <https://github.com/docxology/template_prose_project/releases/tag/v0.4.2> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_redacted_report> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_redacted_report#software> | software.html |
| 429 | <https://github.com/docxology/template_redacted_report/releases/tag/v0.1.0> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_registered_report> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_registered_report#software> | software.html |
| 429 | <https://github.com/docxology/template_registered_report/releases/tag/v0.1.0> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_search_project> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_search_project#software> | software.html |
| 429 | <https://github.com/docxology/template_search_project/releases/tag/v0.1> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_sia> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_sia#software> | software.html |
| 429 | <https://github.com/docxology/template_sia/releases/tag/v0.1.2> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_storybook> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_storybook#software> | software.html |
| 429 | <https://github.com/docxology/template_storybook/releases/tag/v0.1.0> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_template> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_template#software> | software.html |
| 429 | <https://github.com/docxology/template_template/releases/tag/v2.0.0> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/template_textbook> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/template_textbook#software> | software.html |
| 429 | <https://github.com/docxology/template_textbook/releases/tag/v0.1.2> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/thalia> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/thalia#software> | software.html |
| 429 | <https://github.com/docxology/thalia/releases/tag/v0.4.0> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/thanks_for_nothing> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/thanks_for_nothing#software> | software.html |
| 429 | <https://github.com/docxology/thanks_for_nothing/releases/tag/v0.11.1> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/timeline_generator> | domain-computational.html, pages/DOMAINS.md, pages/SOFTWARE.md |
| 429 | <https://github.com/docxology/timeline_generator#software> | software.html |
| 429 | <https://github.com/docxology/timeline_generator/releases/tag/v0.1.0> | domain-computational.html, pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/transformer> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/transformer#software> | software.html |
| 429 | <https://github.com/docxology/ultralink-docx> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/ultralink-docx#software> | software.html |
| 429 | <https://github.com/docxology/violet_line_public> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/violet_line_public#software> | software.html |
| 429 | <https://github.com/docxology/violet_line_public/releases/tag/v0.5.0> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/white_line> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/white_line#software> | software.html |
| 429 | <https://github.com/docxology/white_line/releases/tag/v0.9.2> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology/witness_register> | pages/SOFTWARE.md, repositories.html, software.html |
| 429 | <https://github.com/docxology/witness_register#software> | software.html |
| 429 | <https://github.com/docxology/witness_register/releases/tag/v0.6.1> | pages/SOFTWARE.md, software.html |
| 429 | <https://github.com/docxology?tab=repositories> | pages/DISCOVERY.md |
| 429 | <https://github.com/infer-actively/pymdp> | active-inference.html |
| 403 | <https://medium.com/@curiocards/daniel-friedman-decentralized-beauty-nft-art-and-ants-7dc664b72534> | index.html, media.html, pages/LINKS.md |
| 403 | <https://mitpress.mit.edu/9780262045353/active-inference/> | active-inference.html, active-inference.html, active-inference.html |
| 403 | <https://mitpress.mit.edu/9780262050951/fundamentals-of-active-inference/> | README.md, active-inference.html, active-inference.html |
| 403 | <https://philpapers.org/rec/MUEFOC> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 403 | <https://philpeople.org/profiles/daniel-ari-friedman> | pages/LINKS.md |
| 403 | <https://scholargps.com/scholars/96885945987887/daniel-ari-friedman> | pages/LINKS.md |
| 403 | <https://troncale.sched.com/> | domain-presentations-media.html |
| 999 | <https://www.linkedin.com/in/danielarifriedman> | pages/LINKS.md |
| 403 | <https://www.researchgate.net/profile/Daniel-Friedman-2> | index.html, index.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://www.science.org/doi/10.1126/science.abg0904> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 403 | <https://www.udemy.com/course/communication-for-remote-teams/> | domain-presentations-media.html, index.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://www.udemy.com/course/keybase-for-remote-teams/> | domain-presentations-media.html, pages/BIBLIOGRAPHY.md, pages/LINKS.md |

## needs-replacement

| Status | URL | Sources |
| ---: | --- | --- |
| 404 | <https://docxology.github.io/media/papers/2023_AIAccountability/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2023_AccountActiveInference/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2023_CognitiveSovereignty/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2023_GuidedTourMinds/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2023_HoneyBeeGeneExpression/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2023_SinglePheromone/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2023_VariationalSynthesis/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2024_AII_v2/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2024_BlattodeaDiversity/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2024_CurioCards/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2024_DigitalTwins/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2024_FarmWorks/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2024_FederatedInference/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2024_ImageMemeResearch/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2024_InfiniteImaginarium/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2024_MathArtBlake/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2024_OntologySUMO/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2024_PopulationSearch/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2024_QuantumDreams/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2024_SensemakingFederation/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2024_SharedProtentions/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2025_5thSymposium/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2025_AII_v3/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2025_AccessibilityActiveInference/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2025_AgentAndNiche/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2025_AntStack/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2025_AntStackComplexity/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2025_AuBI/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2025_CEREBRUM/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2025_CognitiveArtScience/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2025_ConsciousnessAnts/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2025_DiscoveryEngine/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2025_EvoJump/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2025_MDKV/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2025_MarkdownDecisionProcess/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2025_OnTime/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2025_QuadMath/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2025_ResNei/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2025_Symergetics/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2025_SystemsProcesses/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2025_TemporalDepth/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2025_Thoughtseeds/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2026_BeforePragmatism/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2026_Bimetalism/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2026_CognitiveIntegrity/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2026_DoorsOfPerception/full_text.md> | publications.html |
| 404 | <https://docxology.github.io/media/papers/2026_ReproducibleResearch/full_text.md> | publications.html |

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
| 403 | <https://doi.org/10.1098/rspb.2016.0841> | domain-entomology.html, insect-cognition.html, insect-cognition.html |
| 403 | <https://doi.org/10.1111/mec.13964> | domain-entomology.html, pages/BIBLIOGRAPHY.md, publications.html |
| 403 | <https://doi.org/10.1126/science.aag1520> | domain-aii-ecosystem.html, pages/BIBLIOGRAPHY.md, publications.html |
| 403 | <https://doi.org/10.1126/science.abg0904> | pages/BIBLIOGRAPHY.md, publications.html, publications.html |
| 403 | <https://doi.org/10.1146/annurev-neuro-070815-013927> | domain-entomology.html, domain-entomology.html, pages/BIBLIOGRAPHY.md |
| 403 | <https://doi.org/10.3109/09553002.2016.1144941> | domain-biomedicine.html, domain-biomedicine.html, pages/BIBLIOGRAPHY.md |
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
