# Supplemental Source Surface {#sec:source_surface}

This supplement maps statements to the source owners that should be inspected when the draft or implementation changes.

- **Bibliography parsing and stable identity.** Source: [biblio_table.py](../../code/src/biblio_table.py), [work_identifiers.py](../../code/src/work_identifiers.py). Verification: [Canonical policy](../seo/canonical-policy.md), bibliography export checks.

- **Local generation and configuration.** Source: [generation_plan.py](../../code/src/generation_plan.py), [regenerate_all.py](../../code/orchestrators/regenerate_all.py). Verification: [Regeneration runbook](../operations/regeneration.md), no-write checks in the plan.

- **Structured resume and evidence.** Source: [resume_data.py](../../code/src/resume_data.py), [claim exports](../../code/orchestrators/export_agent_data.py). Verification: [Development map](../operations/development.md), generated manifest.

- **Static navigation and progressive search.** Source: [nav-toggle.js](../../js/nav-toggle.js), [search-page.js](../../js/search-page.js). Verification: [Runtime acceptance](../operations/site-runtime.md), rendered frontend tests.

- **Gallery and publication batching.** Source: [art-gallery.js](../../js/art-gallery.js), [publications.js](../../js/publications.js). Verification: [Progressive gallery tests](../../code/tests/test_art_gallery_progressive.py), [publication tests](../../code/tests/test_publications_startup.py).

- **Video browsing.** Source: [videos-page.js](../../js/videos-page.js). Verification: [Accessibility tests](../../code/tests/test_accessibility_refinements.py).

- **Browser caching.** Source: [sw.js](../../sw.js). Verification: [Service-worker tests](../../code/tests/test_service_worker.py).

- **Bounded hosting projection.** Source: [Artifact policy](../operations/github-pages-artifact.md). Verification: [Artifact builder](../../code/orchestrators/build_pages_artifact.py), manifest checks.

- **Deployed source/run binding.** Source: [verify_live_site.py](../../code/orchestrators/verify_live_site.py). Verification: [Live verification](../operations/live-verification.md), fresh scoped receipt.

- **Human review and release attestation.** Source: [visual_qa.py](../../code/orchestrators/visual_qa.py). Verification: [Accessibility QA](../operations/accessibility-qa.md), [release integrity](../operations/release-integrity.md).

- **Manuscript source checks.** Source: [manuscript_validation.py](../../code/src/manuscript_validation.py), [config.yaml](config.yaml). Verification: [Validator tests](../../code/tests/test_manuscript_validation.py), read-only JSON diagnostics.


- **Agent inspection and profiling.** Source: [agent entry point](../../code/orchestrators/agent.py), [backend profiler](../../code/src/backend_profiling.py). Verification: [agent interface](../operations/agent-interface.md), [profiling method](../operations/backend-profiling.md).

- **Native manuscript PDF.** Source: [renderer](../../code/src/manuscript_rendering.py), [template adapter](../../code/src/manuscript_template.py). Verification: [rendering guide](README.md), opt-in real integration and page inspection.

- **Package identity and dependency boundary.** Source: [package bootstrap](../../code/src/docxology_tools/__init__.py), [project metadata](../../pyproject.toml). Verification: [namespace tests](../../code/tests/test_package_namespace.py), [package guide](../../code/src/README.md).

- **Reader selections and citation exports.** Source: [generator](../../code/orchestrators/build_research_tools.py), [collection runtime](../../js/collections.js), [state-aware auditor](../../code/src/content_audit.py). Verification: [collection model and citation export tests](../../code/tests/test_research_tools.py), [browser workflows](../../code/tests/test_research_tools_browser.py).

- **Explained discovery and teaching.** Source: [relationship policy](../../code/src/research_connections.py), [trail source](../../data/research-trails-source.json), [map runtime](../../js/research-map.js), [model implementation](../../js/probability-lab.js). Verification: [research-tools guide](../operations/research-tools.md), numerical oracles and real browser acceptance.

- **Critical deployment coverage.** Source: [artifact verifier](../../code/orchestrators/verify_deployed_artifact.py). Verification: [real HTTP regressions](../../code/tests/test_deployed_artifact.py), including stale research-desk assets.

- **Complete external intake.** Source: [Zenodo pagination](../../code/src/zenodo_pagination.py). Verification: [completion and refusal tests](../../code/tests/test_zenodo_pagination.py), [paired-reader tests](../../code/tests/test_check_zenodo_uncatalogued.py).

- **Selected editions and document bylines.** Source: [paper resources](../../code/src/paper_artifacts.py). Verification: [artifact tests](../../code/tests/test_paper_artifacts.py), [PDF safety tests](../../code/tests/test_zenodo_pdf_safety.py), [document authority tests](../../code/tests/test_doi_document_authors.py).

- **Pinned archive custody and reference protection.** Source: [archive projection](../../code/src/archive_projection.py), [report references](../../code/src/report_references.py). Verification: [archive regression tests](../../code/tests/test_archive_projection.py), [hosting policy](../operations/github-pages-artifact.md).

- **Scholar technical readiness.** Source: [readiness policy](../../code/src/scholar_readiness.py), [PDF projection resolver](../../code/src/scholar_pdf_projection.py) and [reservation registry](../../data/scholar-pdf-projections.json). Verification: [readiness tests](../../code/tests/test_scholar_readiness.py), [follow-up runbook](../seo/gsc-followup.md). Actual indexing requires an independent observation.

- **Exact edition reviews and explicit intake.** Source: [pairing policy](../../code/src/publication_pairing.py), [paired intake](../../code/orchestrators/sync_paired_publications.py). Verification: [pairing regressions](../../code/tests/test_sync_paired_publications.py), [review renderer tests](../../code/tests/test_public_source_review.py).

- **Literal credits and separate software identities.** Source: [author authority](../../code/src/author_entities.py), [software table](../../code/src/software_table.py). Verification: [literal authority tests](../../code/tests/test_literal_credit_authority.py), [software identity tests](../../code/tests/test_software_archive_identity.py).

- **Selected credits, typed graph nodes and legacy links.** Source: [research generator](../../code/orchestrators/build_research_tools.py), [relationship policy](../../code/src/research_connections.py), [map runtime](../../js/research-map.js). Verification: [credit-consumer regressions](../../code/tests/test_research_credit_consumers.py), including actual browser ambiguity and history recovery.

- **Reviewed-authority cache invalidation.** Source: [generation inputs](../../code/src/generation_plan.py). Verification: [cold and warm cache tests with source changes](../../code/tests/test_generation_cache_sources.py); semantic authority checks remain separate.

## Expansion checklist

- Identify authored source and generated projections separately.
- Verify the commands and configuration that reproduce a claim.
- Keep volatile totals in generated snapshots until a manuscript value producer exists.
- Check external references and citation metadata before adding literature claims.
- Exclude credentials, personal records, and unpublished sensitive material from public prose.
