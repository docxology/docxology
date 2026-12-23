# Repository classification review — 2026-12-23

Reviewed all **17** repositories listed in `data/repository-classification.json`
as uncataloged. GitHub REST metadata and README/contents were checked for each
repository on 2026-12-23; immutable GitHub identities were matched against
`data/github-repositories.json` and `data/repository-exclusions.json`.

Disposition: **3 cataloged**, **14 exclusions retained** (6 primary/infrastructure
exclusions, 8 standing-policy forks). After regeneration: 283 public repositories
in the inventory, **269 curated software entries** (195 docxology-owned + 74 AII),
**14 uncataloged** (0 primary repositories awaiting review).

## Cataloged in `pages/SOFTWARE.md`

| Repository | Evidence | Decision |
|---|---|---|
| `docxology/links` | Public original Python pipeline (MIT, 2 stars, Python, last push 2026-12-04; no fork/archive); README, CITATION.cff, docs/API_REFERENCE.md and software-methods manuscript describe a nine-stage URL metadata collection, extraction and Markdown/HTML/JSON rendering pipeline with offline fixtures and tests. | Prior exclusion (`profile_infrastructure`, note "Link-hub page repository") no longer describes the current repository; removed from exclusions and cataloged with its pipeline description. |
| `docxology/crescent_city` | Public scholarly-history manuscript repository (Python, 1 star, last push 2026-12-22); README/CITATION/metadata bind it to the bibliography work *Crescent City in Living Waves* (`papers/2026_CrescentCity/`), citation DOI `10.5281/zenodo.20286170`, archived edition record `20286171`, and GitHub release `v1.0.0`. Distinct from the curated `docxology/crescent-city` TypeScript municipal-code project. | Prior exclusion (`rename_duplicate`, note "Underscore variant of the catalogued docxology/crescent-city") was a false duplicate match; removed from exclusions and cataloged with Citation DOI, Release v1.0.0 and paper-folder link. |
| `docxology/prior_cognitive_art` | Public working-manuscript repository (Python, 1 star, last push 2026-12-22); README/CITATION/.zenodo.json bind it to the bibliography work *Prior Cognitive Art* (`papers/2026_PriorCognitiveArt/`), citation DOI `10.5281/zenodo.21316510`, version record `21316511`, release `v0.1.0`, and published GitHub Pages/archive copies. | The repository has become the primary public project for the paper rather than only a private mirror; removed the `private_mirror` exclusion (policy: remove when the exclusion no longer holds) and cataloged with Citation DOI, Release v0.1.0 and paper-folder link. |

## Exclusions retained

### Non-fork acknowledged exclusions (6)

| Repository | Retained reason | Evidence |
|---|---|---|
| `ActiveInferenceInstitute/aii-org` | `website` (principal, 2026-08-26) | Public GitHub Pages organizational website for activeinference.org; site infrastructure, not a software library. |
| `ActiveInferenceInstitute/institute_website` | `website` (principal, 2026-08-26) | Static multilingual public resource hub at activeinference.institute; site infrastructure. |
| `docxology/.github` | `profile_infrastructure` (principal, 2026-12-11) | Community health files, issue/PR templates, funding and SECURITY policy only. |
| `docxology/media` | `profile_infrastructure` (principal, 2026-12-14) | Static PDF media plane and deployment/verification tooling for the catalog site; referenced by the catalog's own media plane rather than a standalone software entry. |
| `docxology/template-release-smoke` | `test_repo` (principal, 2026-08-26) | README explicitly marks it a throwaway public integration fixture: "Do not cite releases or Zenodo records created by this smoke test." |
| `docxology/template_experiment_tree` | `rename_duplicate` (principal, 2026-12-11) | `.template-export.json` identifies it as standalone export of `templates/template_experiment_tree` from the curated `docxology/template` monorepo (source commit `3dd13aa7…`, infrastructure 5.3.0); CITATION.cff marks v0.2.0 as unpublished draft metadata with no GitHub release/tag or DOI. Note refreshed to record this evidence; mirror/variant of the curated template project. |

### Standing-policy public forks (8)

All eight match the principal's standing decision of 2026-08-26 (TODO.md
DOC-005: public forks stay `fork_not_curated`); they are acknowledged by
`reviewed_by: standing_policy` with immutable GitHub identities and upstream
parents verified from GitHub metadata on 2026-12-23. No individual promotion
was requested or authorized by the standing policy.

| Repository | Upstream parent | Standing policy review |
|---|---|---|
| `ActiveInferenceInstitute/ants` | `alec-tschantz/ants` | `fork_not_curated` (principal, 2026-08-26) |
| `ActiveInferenceInstitute/pymdp` | `infer-actively/pymdp` | `fork_not_curated` (principal, 2026-08-26) |
| `docxology/ActiveACO` | `haailabs/ActiveACO` | `fork_not_curated` (standing policy, 2026-11-30) |
| `docxology/covid19-forecast-hub` | `CDCgov/covid19-forecast-hub` | `fork_not_curated` (standing policy, 2026-10-06) |
| `docxology/FluSight-forecast-hub` | `cdcepi/FluSight-forecast-hub` | `fork_not_curated` (standing policy, 2026-11-04); note corrected: GitHub reports it public, not archived |
| `docxology/math-and-science` | `NousResearch/math-and-science` | `fork_not_curated` (standing policy, 2026-12-14) |
| `docxology/oh-my-pi` | `can1357/oh-my-pi` | `fork_not_curated` (standing policy, 2026-12-14) |
| `docxology/rsv-forecast-hub` | `CDCgov/rsv-forecast-hub` | `fork_not_curated` (standing policy, 2026-12-03) |

## Counts and checks

- Inventory 283 public repositories (205 docxology + 78 AII); curated software
  269 (195 docxology + 74 AII); uncataloged 14; `primary_requires_review: 0`.
- Exclusions ledger removes only the three promoted repositories and refreshes
  notes for `docxology/FluSight-forecast-hub` and
  `docxology/template_experiment_tree`; all remaining exclusion identities keep
  their recorded immutable `github_id`/`github_node_id` pairs.
- Generated surfaces (`SOFTWARE.md`, software project pages, exports, resume,
  search/sitemap/catalog/inventory/counts, review and external-link reports)
  are regenerated and validated through the repository gates in the same PR.
