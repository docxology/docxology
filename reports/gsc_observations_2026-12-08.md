# GSC observations — 2026-12-08

Property: `https://danielarifriedman.com/` (URL-prefix). Release `v2026.12.08` / commit `67659fd`. Tracking: Issue #89.
Collected in the signed-in Chrome session (owner account). No CAPTCHA or quota challenge was hit.

## 1. Sitemaps

| Item | Observation |
| --- | --- |
| `/sitemap.xml` before | Success, submitted Jul 21 2026, last read Dec 5 2026, **2,658** discovered pages |
| Action | Re-submitted `sitemap.xml` (the Dec 5 read predated `v2026.12.08`) |
| `/sitemap.xml` after | Success, submitted/last read Dec 8 2026, **2,670** discovered pages, 0 videos |
| `sitemap-images.xml` | Not listed (nothing to remove) |

## 2. Page indexing (filter: All known pages; report last update 12/3/26)

Not indexed **226** (6 reasons) / Indexed **~2.41K**.

| Reason | Source | Validation | Pages |
| --- | --- | --- | --- |
| Not found (404) | Website | **Failed** (started 11/19, failed 11/27) | 12 |
| Page with redirect | Website | Not Started | 33 |
| Excluded by 'noindex' tag | Website | Not Started | 13 |
| Alternate page with proper canonical tag | Website | Not Started | 10 |
| Crawled - currently not indexed | Google systems | Not Started | 149 |
| Discovered - currently not indexed | Google systems | Passed | 9 |

No "Validate fix" was clicked on any bucket.

### Not found (404) — all 12 listed URLs (last crawled)
- Retired stubs still listed: `works/Friedman2026TemplateApproachReproducibleGenerative193.html` (Nov 16), `works/Friedman2023ATLASQuestionOrientedApproach049.html` (Nov 15), `works/Friedman2026CogSecSkillsMultiharnessCognitiveSecurity174.html` (Sep 12), `works/Friedman2025CEREBRUMCaseEnabledReasoning118.html` (Aug 11), `works/Friedman2026LiteratureReviewArchitectureActive110.html` (Jun 28).
- Pruned machine files: `reports/external_links_triage_2026-11-09.md` (Dec 1), `reports/accessibility_static_2026-11-09.json` (Nov 30), `reports/external_links_2026-11-09.json` (Nov 28), `reports/public_source_inventory_2026-11-06.json` (Nov 28), `reports/browser-smoke/2026-05-15/manifest.json` (Jul 23), `reports/visual-qa/2026-05-15/manifest.json` (Jul 22), `reports/browser-smoke/2026-05-13/manifest.json` (Jul 10).
- `papers/2024_PopulationSearch/` is not in the list.
- The stubs have not been re-crawled since they were fixed, so the validation run failed. The three "pruned May 2026 QA manifest" paths are expected to stay 404.
- Possible follow-up for the maintainer: restart validation only after the stubs are re-crawled.

## 3. URL Inspection / Request Indexing

Quota used: **10 requests** (all accepted: "URL was added to a priority crawl queue"). Stopped at the daily limit.

### Requested (10)
| URL | Status before |
| --- | --- |
| `works/Friedman2026PersistenceLinkageModel253.html` | Discovered - currently not indexed |
| `works/Friedman2026PortableRecordReferencesCallSigner248.html` | Discovered - currently not indexed |
| `works/Friedman2026AgenticSecurityOperatingSystems218.html` | URL is unknown to Google (no referring sitemap detected) |
| `works/Friedman2020InnovatorSCatechism090.html` | URL is unknown to Google (no referring sitemap detected) |
| `works/Friedman2024AligningActiveInferenceOntology029.html` | Not on Google |
| `works/Friedman2023SinglePheromoneModelAccounts046.html` | Not on Google |
| `works/Friedman2026VioletLineConsentLedger222.html` | Not on Google |
| `works/Friedman2026BlueLineStewardshipInstrument221.html` | Not on Google |
| `works/Friedman2025IncreasingAccessibilityApplicabilityActive013.html` | Not on Google |
| `works/Friedman2025CognitiveArtScienceToward016.html` | Not on Google |

### Already on Google (skipped, 13)
`works/Friedman2024FromNeuronalPacketsThoughtseeds160.html`, `works/Friedman2026ActiveInferenceJournal500002.html`, `works/Friedman2026PersonalYouTube200Livestreams006.html`, `updates.html`, `/`, `publications.html`, `works/`, `software.html`, `catalog.html`, `works/Friedman2026ForensicAuditMillenniumLeanClay215.html`, `works/Friedman2026JevPracticeComposablePython219.html`, `works/Friedman2026GreenLineCapacityUnder220.html`, `works/Friedman2026SilverLineMemorySuccession223.html`.

### Not on Google, not requested (quota reached — carry to next days, 11)
- Batch B: `177`, `180`, `182`, `173`, `167`, `061`, `136`, `129` (`works/Friedman2026RefinementGoldMetallurgicalAnalogy177.html`, `…SortitionUpstreamNTQR180.html`, `…DomainLanguageSpecifyingControlled182.html`, `…CaliforniaPublicRecordsTechnical173.html`, `…ENTOENcryptedTypedOmnitrack167.html`, `Friedman2023ActiveInferenceInstituteActive061.html`, `Friedman2023ATLASQuestionOrientedApproach136.html`, `Friedman2025ConCatEnateEmulation129.html`).
- Batch C: `works/Friedman2023SlidesIris139.html`, `works/Friedman2024PushPullPrimingSequence134.html`, `videos/institute-QmVuId8SY8k.html`.

Note: 218 and 090 report "no referring sitemap detected" even after the sitemap re-submit; likely processing lag, worth re-checking.

## 4. Authenticated / external checks

| Profile | Observation |
| --- | --- |
| Google Scholar (`DXjPFtYAAAAJ`, owner signed in) | Citations **851** (620 since 2021), h-index **14** (14), i10-index **16** (14). Snapshot 2026-11-01 was 835 / 14 / 16, so citations +16, others unchanged. Public access: 15 articles available. |
| ResearchGate | Loads without login wall: 54 publications, 20,343 reads, 596 citations. |
| SciProfiles | **Access Denied** (CDN edge block, reference #18.310c3417.1796768614.35426eff). Not bypassed; needs a manual check or a different network. |
| LinkedIn | Loads (signed in): 2,506 followers, 500+ connections. |
| Christie's lot 6337619 | Loads (Curio Cards lot page, closed 1 Oct 2021). |
