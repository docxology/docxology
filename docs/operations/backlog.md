# Active Backlog

This is the hand-maintained backlog for unfinished and recurring work. Completed
work belongs in [CHANGELOG.md](../../CHANGELOG.md), release snapshots, dated reports,
and [historical backlog notes](../../docs/operations/backlog-history.md).

Each item has a stable ID, priority, owner, trigger, deliverable, acceptance
criteria, and dependencies. Re-review this file before each public release.

- Status: active backlog
- Last reviewed: 2026-12-11; only unfinished work and recurring checks remain.
  Completed implementation and source-review history lives in CHANGELOG.md and
  the linked dated reports. Effort estimates below are separate from priority.

## Remaining work by effort

| Effort | Unfinished work | Main dependency |
| --- | --- | --- |
| Minor | Search Console cleanup and selected URL inspections; retry unavailable source queries | Signed-in owner access, public source availability |
| Medium | Candidate Lighthouse review after relevant changes; Pages growth and retention review; later Scholar index observations | Reviewer/access, measured candidate evidence, reviewed source/projection contract |
| Major | Deferred licensed full-text acquisition and originating-paper corrections; manuscript human/editorial review; managed-profile security scan and finding disposition | Rights holders, depositors/authors, editorial decisions, required scan runtime |

The [reviewed Scholar pilot](../../reports/scholar_pdf_placement_review_2026-11-05.md)
implements bounded, byte-identical same-directory aliases while preserving
permanent URLs and the artifact limit. Retain exact deployed-route checks and
later index observations as separate evidence. Actual Scholar indexing remains
unverified.
Recurring checks below are operating obligations, not unfinished feature work.

## P0 — Release and integrity

### DOC-002 — Release integrity and public artifact gate

- Priority: P0
- Owner: MAINTAINER
- Trigger: every release or Pages deployment
- Deliverable: run `regenerate_all.py --validate`, then verify the Pages artifact and live deployment before each release; a named human reviewer inspects the post-deploy desktop and mobile visual-QA captures and records the review (`visual_qa.py --approve-existing --reviewed-by <reviewer>`, see [accessibility-qa.md](../../docs/operations/accessibility-qa.md))
- Acceptance: source hashes, generator metadata, Pages file/byte counts, omitted-image policy, deployment metadata, fresh revision-bound browser/link/source/live evidence, and a deployment-SHA attestation that includes the human visual-review record are present; a second offline regeneration pass produces no content changes
- Dependencies: `regenerate_all.py`, Pages workflow, live verification
- Wave 2A starts from `d9a4d674e3` (2026-11-16). Candidate validation and PR review do not establish deployment readiness; repeat the ordered release gate after integration.
- On 2026-11-08, [`84f2a348`](https://github.com/docxology/docxology/commit/84f2a348358d92d03a2c7fbb34590593f4d3374f)
  passed the full release gate after human review of all 26 screenshots.
  The maintainer retains its revision-bound attestation and source receipts.
  Repeat the [ordered release gate](../../docs/operations/release-integrity.md) for
  each new deployment.

### DOC-003 — Public privacy and claim safety

- Priority: P0
- Owner: MAINTAINER / RESEARCHER
- Trigger: every CV or evidence refresh
- Deliverable: keep public CV/source manifests free of local paths, secrets, unsafe URLs, and unsupported current claims
- Acceptance: `validate_repo.py` and the CV regression tests pass; uncertain, stealth, ongoing, and dated records retain their explicit status
- Dependencies: `code/src/public_integrity.py`, `resume/source.json`, `data/claims.json`

## P1 — Evidence, intake, and agent navigation

### DOC-005 — Classify uncatalogued repositories

- Priority: P1
- Owner: INTEGRATOR
- Trigger: GitHub inventory refresh
- Deliverable: update `data/repository-classification.json` and promote only manually reviewed repositories into `pages/SOFTWARE.md`
- Acceptance: all uncatalogued repositories have ownership, fork/archive state, catalog role, exclusion reason, and review status
- Dependencies: `data/github-repositories.json`
- Review rule: standing-policy fork exclusions name their policy source;
  primary-repository promotion requires an individual source-backed decision.
  Review the current classification queue rather than relying on historical
  queue counts.
- Open work: none from the complete November 6 inventory: repository IDs and
  membership are unchanged from the previously reviewed inventory. Two primary
  repositories added afterward remain deferred in
  `data/repository-classification.json` (`primary_requires_review: 2`) because
  neither has an individual principal decision: `docxology/.github` (default
  community health files; its repository evidence fits the existing
  `profile_infrastructure` category) and `docxology/template_experiment_tree`
  (described as an Experiment Tree exemplar mirror from `docxology/template`;
  its evidence suggests a mirror-or-rename exclusion). Standing policy may not
  retire a primary repository, and an owner-authorized curation label is not a
  principal decision; both stay reviewable pending principal review. The
  [current refresh](../../reports/publication_software_refresh_2026-11-06.md) records
  discovery; [the prior identity/classification review](../../reports/public_projection_github_inventory_review_2026-11-05.json)
  retains the fork-policy and individually approved organization-infrastructure
  decisions. Repeat when the inventory changes.

### DOC-006 — Refresh external evidence and coverage exceptions

- Priority: P1
- Owner: RESEARCHER
- Trigger: monthly, before a claim-sensitive release, or when an enabled
  `freshness.yml` run reports drift. A missing run calls for the manual steps in
  [evidence-refresh.md](evidence-refresh.md).
- Open work: review ResearchGate, SciProfiles, PhilPeople, DBLP and Semantic Scholar
  when their unavailable or incomplete responses permit; repeat source refreshes on their declared triggers.
  Refresh Scholar only after a direct authenticated observation. A live Flickr
  refresh needs its approved API-key workflow.
- Latest dated evidence (2026-12-11): the
  [public-source snapshot](../../reports/public_source_snapshot_2026-12-11.json),
  [source inventory](../../reports/public_source_inventory_2026-12-11.json),
  and [public-source review](../../reports/public_source_review_2026-12-11.md)
  are recorded. All 21 snapshot checks ran; 17 passed and four remain advisory
  because DBLP, ResearchGate, PhilPeople, and Semantic Scholar public responses
  are incomplete or bot-protected.
- Latest intake (2026-12-11): live GitHub/Zenodo scans are recorded in the
  [paired-publication report](../../reports/paired_publications_2026-12-11.json)
  and [uncatalogued-Zenodo report](../../reports/zenodo_uncatalogued_2026-12-11.json).
  Applied three new works (#254 LocalFirstVisual, #255 ReadingDeclaredResource,
  #256 IronLine) plus the independently curated #257 ActiveComputeference.
  Added six curated software rows, including docxology-art, copper_line,
  iron_line, violet_line_public, docxology, and agentic-energy-ledger. The four
  remaining software/supplemental records were reviewed on 2026-12-11 and are
  retained as known non-actionable archives rather than duplicated rows: Active
  Computeference software (paper #257 is canonical; no public code repository),
  Journal_Utilities (software row and concept DOI already exist),
  GNN-based Battleship (a version archive with a file-set mismatch; retain the
  existing paper/software rows pending an edition review), and Agentic Energy
  (software row already exists). The uncatalogued-Zenodo count is now zero; the
  exact review is encoded in `code/orchestrators/check_zenodo_uncatalogued.py`.
- Earlier reviewed refresh (2026-11-06): the complete 21-check snapshot,
  20-section source inventory, public repository/release inventories and
  exact-edition decisions are recorded in the
  [current source review](../../reports/publication_software_refresh_2026-11-06.md).
  Five advisory observations remain unavailable, including incomplete HTTP202
  responses; those are not successful profile checks. Scholar retains its
  separate direct authenticated November 1 observation.
- Previous reviewed refresh (2026-11-01): the 2026-10-31 public-source snapshot
  and complete GitHub inventory are paired with the 2026-11-01 GitHub/Zenodo
  report and individual repository-promotion decisions. The retained paginated
  source inventory is dated 2026-10-23. The
  [source review](../../reports/public_source_review_2026-11-01.md) records the exact
  inputs and keeps changed observations and access limitations explicit.
  A fresh direct authenticated Scholar owner-profile observation was recorded
  on 2026-11-01 through the snapshot/receipt recorder.
- Deliverable: refresh ORCID, Crossref, Zenodo, PubMed, Europe PMC, GitHub, Scholar, organizational, teaching, art, and software evidence; review `data/coverage-exceptions.json`
- Acceptance: only verified metadata is applied, access dates and caveats remain visible, and current coverage is linked from agent and human discovery surfaces
- Dependencies: public-source APIs, primary profile pages, coverage report

### DOC-015 — Review moved AII governance and program claim values

- Priority: P1
- Owner: INTEGRATOR / EDUCATOR
- Trigger: official AII route migration or a public-source refresh that changes governance, advisory-board, or cohort wording
- Deliverable: record an applied, deferred, or rejected decision for every affected AII officer, board, advisory-board, and textbook-cohort claim before updating curated profile surfaces
- Acceptance: the dated evidence report and claim ledger identify the reviewed source, decision, owner, and rationale; approved edits regenerate dependent HTML, JSON, resume, and discovery outputs
- Dependencies: official AII governance/program pages, `reports/public_source_review_*.json`, `pages/EVIDENCE.md`, `data/claims.json`
- Open work: none from the reviewed migration; repeat only when official
  wording changes. Prior decisions remain in the claim ledger and dated review.

### DOC-016 — Finish paper-archive curation and registry judgment calls

- Priority: P1
- Owner: RESEARCHER / ARCHIVIST
- Trigger: next bibliography pass, or any per-paper review
- Deliverable: resolve the remaining source-access, registry, and originating-
  publication discrepancies with recorded evidence and explicit decisions
- Full-text acquisition is deferred. Retain the explicit source gaps for **#63** `2023_ToComment`,
  `2024_PaleolithicRockstars`, and `2026_FocusedAttentionMeditation`, then
  extract and summarize from those sources. Direct publisher/registry checks
  found no accessible licensed full text. Distribution copies remain unavailable;
  do not infer redistribution permission. Unsupported seed content has been
  cleared; the meditation chapter retains a labeled publisher synopsis. Three
  newly cataloged 2026 works (`2026_FOLIO` closed/all-rights-reserved,
  `2026_FieldShifter` all-rights-reserved, and `2026_PersistenceLinkageModel` CC-BY-4.0 software archive awaiting accompanying manuscript PDF) and link-only `2024_NeuronalPacketsThoughtseeds` retain explicit
  source gaps in `reports/source_coverage_*.md`; 2026 papers with committed
  open-license full-text extractions (`2026_PyCIPro`, `2026_FrontierStudio`,
  `2026_FrontierHandbook`, `2026_H3Dymaxion`, `2026_EvolutionaryEcology`,
  `2026_StepByStepActiveInference`, `2026_CallSigner`, `2026_ActiveChessference`,
  `2026_ActiveCardference`, `2026_SEMWEFT`) carry verified `metadata.json`
  methods, findings, and domain classifications.
- Resolved source-custody decisions (2026-12-10): **#78**, **#81**, **#155**,
  **#158**, and **#159** now have reviewed paper folders, original catalog
  summaries, and public source links without new local PDF redistribution.
  **#81** records the document's CC BY-NC-ND 4.0 statement against the
  record's CC BY 4.0 metadata; **#158** links the UNSW green OA accepted
  manuscript as a partial contribution. **#162** now shares
  `papers/2024_DigitalTwins/` with concept record **#33** while retaining its
  canonical override. #43/#63 remain closed-access; #83/#87 have no stable
  public course description; #157 has no standalone source; #163/#164 remain
  author-held with no verified public deposit.
  retain Scott Ryan Maybell in the registered SUMO creators and R.J. Cordes
  as Digital Twins first author. The representative list is not inferred to
  be a byline. Current source-backed decisions are recorded in
  [the consistency review](../../reports/publication_consistency_review_2026-10-13.json);
  the earlier review remains historical evidence.
- Current-source review and corrections for all ten publication questions
  are recorded in [the consistency review](../../reports/publication_consistency_review_2026-10-13.json).
  [The corrected-source review](../../reports/publication_source_corrections_2026-10-19.json)
  records the active manuscript revisions, implementation fixes and validation
  limits. Current work and paper pages label the preserved historical summaries
  and link to immutable corrected source. Remaining evidence work concerns
  MarkdownDecisionProcess checkpoint,
  participant and statistical provenance; PopulationSearch's historical
  table-specific graph/run membership; and MappingWilliamBlake's older
  coverage/embedding discrepancy. The [November 5 source review](../../reports/publication_source_corrections_2026-11-05.json)
  records completed current-source/test contracts and exact retained-run audits
  at the published originating commits. Those repairs do not close the missing
  historical-evidence questions.
  DopamineForaging is outside this revision scope; its published archive remains unchanged.
  Current compiler/test/source corrections do not establish broader scientific
  validity or revise archived PDFs. Any corrected archival publication needs
  a separately reviewed revision, followed by source-backed archive and summary
  updates. Native, installed and final-release acceptance remain governed by
  their originating repositories.
- Acceptance: each item has a recorded keep/change decision;
  `test_bibliography_authority.py` stays green
- Dependencies: `papers/*/full_text.md`, `data/work-authors.json`,
  `code/tests/fixtures/frozen-work-keys.json`

### DOC-007 — Keep agent schemas and manifests current

- Priority: P1
- Owner: EDUCATOR / INTEGRATOR
- Trigger: any new public dataset or route
- Deliverable: update the versioned agent schema, examples, hashes, freshness guidance, Pages availability, fallbacks, and query recipes
- Acceptance: `data/agent-index.json` validates against the source datasets and all hosted/fallback URLs resolve locally
- Dependencies: generated manifest, Pages artifact manifest, count report

## P1 — CV, accessibility, UX, security, and SEO

### DOC-008 — Maintain browser and progressive-enhancement QA

- Priority: P1
- Owner: WEB DEVELOPER
- Trigger: every interactive-layer or CSS change
- Deliverable: keep `browser_qa.py` and `browser_smoke.py` reports current for no-JavaScript fallback, keyboard navigation, announcements, sorting/filter state, gallery/lightbox focus, reduced motion, forced colors, 320px widths, YouTube policy, console, CSP, and visual output
- Acceptance: the latest browser QA report records each scenario and passes at supported breakpoints; known meta-CSP warnings are retained as warnings; static accessibility remains green
- Dependencies: Playwright/browser runtime, `browser_smoke.py`, `browser_qa.py`, visual QA

### DOC-009 — Performance and asset budgets

- Priority: P1
- Owner: WEB DEVELOPER / MAINTAINER
- Trigger: monthly and after data or asset growth
- Deliverable: retain compact artwork and video indexes with lazy detail loading, document per-asset budgets, and review Pages growth trends
- Acceptance: current HTML, JS, JSON, hero, thumbnail, CV, and generated-data budgets are measured and remain below documented thresholds; large interactive datasets do not load detail-only payloads before user need
- Dependencies: Pages artifact manifest, asset audit, browser QA
- Current evidence: use the asset-size audit linked from the
  [public data catalog](../../catalog.html). Re-measure after route, data, or
  asset growth.
- Candidate performance work from the November 4 refresh is complete in its
  retained Lighthouse evidence. Repeat the same candidate-bound diagnostics
  after relevant asset/runtime growth; do not carry that completed repair as
  a current failing-page queue. Keep the aspirational performance 85,
  accessibility 95 and SEO 95 targets alongside the enforced floors.
- Capacity priority: measure the current Pages projection and preserve room
  for reviewed scholarly discovery copies. New primary PDFs use reviewed
  versioned archives where appropriate; report omission requires working
  provenance consumers and pinned custody. Moving metadata-only art pages is
  not a substitute for measuring the dominant byte categories.
- Retained candidate review: commit `4b2af321e` reports performance 99 and
  130 ms blocking time for `art.html`; all eight sampled pages meet the
  aspirational category targets. The [exact-candidate review](../../reports/lighthouse_review_2026-10-17.json)
  retains source hashes, environment limits, and the measured 404 target-size
  follow-up. Re-measure after future growth; these observations do not establish
  universal scores. Prior fixture/parity repairs remain historical evidence in
  [the performance report](../../reports/lighthouse_gap_2026-10-06.md).
- Candidate review (2026-12-09): Pages run
  [48432561594](https://github.com/docxology/docxology/actions/runs/48432561594)
  measured Lighthouse 13.4.1 on `06bbb0c4` in mobile/simulated mode. Eleven
  sampled pages report performance 94–100, accessibility 100, and SEO 100;
  `404.html` reports SEO 66 because the error page deliberately carries its
  own indexing policy. The exact report is attached to release
  [v2026.12.09.2](https://github.com/docxology/docxology/releases/download/v2026.12.09.2/lighthouse_review_2026-12-09.json).
- Final candidate review (2026-12-11): Pages run
  [48866836764](https://github.com/docxology/docxology/actions/runs/48866836764)
  measured Lighthouse 13.4.1 on `606088ad` after the media split. All twelve
  sampled pages report performance 99–100 and accessibility 100; all report SEO
  100 except the deliberate `404.html` exception at 66. Maximum total blocking
  time is 85 ms. The exact report and artifact hashes are in
  [lighthouse_review_2026-12-11.json](../../reports/lighthouse_review_2026-12-11.json).

### DOC-010 — Security and SEO follow-up

- Priority: P1
- Owner: WEB DEVELOPER
- Trigger: every canonical, sitemap, CSP, iframe, or route-family change
- Deliverable: validate meta-policy limitations, CSP/URL/iframe/rel invariants, canonical and sitemap families, then record Search Console follow-up
- Acceptance: no inline handlers/scripts or unsafe schemes; approved YouTube origin only; every public family has canonical, metadata, schema, and sitemap policy coverage
- Dependencies: `seo_invariants.py`, `gsc_followup_preflight.py`, signed-in Search Console review
- Current evidence: the [agent index](../../data/agent-index.json) links the
  static accessibility report, and the [public data catalog](../../catalog.html)
  links external-link triage. Pair static results with browser checks. A confirmed 404 blocks attestation. Bot-protected,
  rate-limited, and transient results remain review warnings.
- Scholar follow-up: the reviewed five-document same-directory pilot is
  implemented through immutable reservations and an unchanged hosting budget.
  [The source review](../../reports/scholar_pdf_placement_review_2026-11-05.md) and
  [prerequisite audit](../../reports/scholar_readiness.md) distinguish reviewed
  content/rights evidence from actual deployment and indexing. Verify old/new
  PDF byte identity after deployment, then monitor index inclusion separately;
  see [scholar-inclusion.md](../../docs/seo/scholar-inclusion.md).
- Latest signed-in Search Console follow-up: 2026-12-10, recorded in
  [the dated report](../../reports/gsc_observations_2026-12-10.md). `/sitemap.xml`
  is Success with 2,670 discovered pages; 10/10 daily indexing requests were
  accepted; Page indexing remains 219 not indexed (~2.43K indexed), and the
  404 bucket remains Failed with no Validate fix clicked. Only the successful
  current sitemap remains on the apex property; the retired image sitemap was
  removed from the `www` property. A 2026-12-11 attempt to repeat the
  authenticated observation could not reach Search Console: the omp Chrome
  relay did not register after install, sync, and restart. The public
  `sitemap.xml` is live (HTTP 200, 2,680 `<loc>` entries), but no Validate fix
  or Request indexing action was taken. Open actions
  ([issue 85](https://github.com/docxology/docxology/issues/85)):
  - Submit **Validate fix** for the 404 bucket once the retired-key work stubs
    (049, 193) are confirmed live. The three pruned QA manifests are accepted
    permanent 404s.
  - Editorial: work pages without in-repository full text (tracked in
    `reports/source_coverage_*.md`) remain thin when only bibliography metadata is
    present (domain-page "Selected Works" order currently favours lower identifiers
    within a year).
  - Continue selective **Request indexing** for indexable canonical work and
    video pages, spread across days for the quota; never the noindex `videos/`
    index or redirect stubs. Recheck Page indexing weekly and retain the
    report's scope/date when comparing counts.
  - Follow [gsc-followup.md](../../docs/seo/gsc-followup.md); never recreate or resubmit
    the retired image sitemap.

## P1 — Pages and repository growth

### DOC-011 — Maintain the bounded Pages projection

- Priority: P1
- Owner: MAINTAINER
- Trigger: every Pages deployment and monthly size review
- Deliverable: preserve existing repository originals and history while keeping
  Pages bounded; keep reviewed new/current PDF editions at exact versioned
  Zenodo URLs with source-evidence sidecars, and apply the declared projection
  policy for extracted images, QA screenshots, and superseded reports
- Acceptance: artifact remains below the safety ceiling, manifest preserves GitHub tree/raw fallbacks, and retention changes are recorded
- Dependencies: `build_pages_artifact.py`, `docs/operations/github-pages-artifact.md`
- Current growth evidence: inspect the budget and growth-report reference in
  the [Pages manifest](../../data/pages-artifact-manifest.json) and the asset
  audit in the [public data catalog](../../catalog.html). Repeat both measures
  on the monthly trigger.

### DOC-012 — Retain historical reports deliberately

- Priority: P1
- Owner: MAINTAINER
- Trigger: quarterly report-size review or before deleting any QA/snapshot set
- Deliverable: apply current/archival/deletion retention tiers with provenance-preserving manifest entries
- Acceptance: current reports remain hosted/indexed; historical reports remain in GitHub or release archives; no evidence is deleted silently
- Dependencies: Pages growth report, release-integrity manifest

## P2 — Operating model

### DOC-013 — Keep runbooks and release checklist aligned

- Priority: P2
- Owner: MAINTAINER
- Trigger: any workflow or generator change
- Deliverable: maintain runbooks for intake, repository classification, CV release, Pages release, live verification, retention, claims, accessibility, and visual QA
- Acceptance: `AGENT_START.md`, `AGENTS.md`, `docs/README.md`, `GENERATED.md`, and the release checklist point to the same ordered commands
- Dependencies: generated manifest and CI workflows

### DOC-017 — Manuscript rendering, references, and editorial review

- Priority: P2
- Owner: RESEARCHER / MAINTAINER
- Trigger: before any claim that the repository-methods draft is rendered, reviewed, or publication-ready
- Deliverable: inspect the requested rendered formats and their cross-references; obtain editorial and human visual review before publication
- Acceptance: a declared render command binds direct inputs and the complete production-source inventory, produces output whose figures and references have been inspected, changed bibliography entries pass a real-parser syntax check outside the structural gate, and a named editorial reviewer's decision is recorded; until then `validate_manuscript.py` is reported only as structural source validation
- Dependencies: `docs/manuscript/config.yaml`, `code/orchestrators/validate_manuscript.py`, [MANUSCRIPT_STATUS.md](../../docs/manuscript/MANUSCRIPT_STATUS.md)
- Open work: obtain named editorial/human approval and repeat requested format
  checks after source changes. [Current manuscript status](../../docs/manuscript/MANUSCRIPT_STATUS.md)
  links exact source-bound rendering and format evidence, including retained
  earlier attempts;
  automated and assistant checks remain separate from named human approval.
  The pinned render command, real-parser checks, and CC BY 4.0 manuscript license
  are declared in [the manuscript guide](../../docs/manuscript/README.md); repeat
  verification whenever sources or rendering tools change.


### SEC-002 — Re-run the managed-profile deep security scan

- Priority: P1
- Owner: MAINTAINER / SECURITY REVIEWER
- Trigger: the required managed filesystem permission profile becomes available; also before a security-sensitive release
- Deliverable: run `codex-security:deep-security-scan` against the clean candidate and record its scope, evidence, validated findings, and explicit limitations
- Acceptance: the scan has actually run under its required profile and every validated finding is fixed, deferred with an owner, or otherwise resolved; lack of the profile remains an explicit blocked state, never a pass
- Dependencies: managed filesystem permission profile, clean candidate checkout, `codex-security:deep-security-scan`
- Status: a successful scan under the required permission profile is still
  needed. The prior runtime refusal produced no scan evidence; re-check the
  runtime prerequisite when this item is triggered.
