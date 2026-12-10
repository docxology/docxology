# GSC observations — 2026-12-10

Property: `https://danielarifriedman.com/` (URL-prefix). Account: `danielarifriedman@gmail.com` (property owner).
Release context: `v2026.12.09.6` / `476663aa84f4decb0bc5ed47fa6f931f53fc6f75`. Tracking: Issue #89.
Issue #89 was closed on 2026-12-10 after this pass. Future recurring checks should use a new tracking issue.
Collected in the signed-in Safari session. No CAPTCHA or quota challenge was hit.

## 1. Sitemaps

| Item | Observation |
| --- | --- |
| `/sitemap.xml` before | Success, submitted Dec 8 2026, last read Dec 8 2026, **2,670** discovered pages, 0 videos |
| Action | Re-submitted `sitemap.xml` for the Dec 10 release |
| `/sitemap.xml` after | Success, submitted/last read Dec 10 2026, **2,670** discovered pages, 0 videos |
| `sitemap-images.xml` | Not listed |

Success confirmation: “Sitemap submitted successfully.”

## 2. Page indexing (filter: All known pages; last update 12/6/26)

Not indexed **219** across 6 reasons / Indexed **~2.43K**.

| Reason | Source | Validation | Pages |
| --- | --- | --- | --- |
| Not found (404) | Website | **Failed** (started 11/19/26, failed 11/27/26) | 12 |
| Page with redirect | Website | Not Started | 33 |
| Excluded by ‘noindex’ tag | Website | Not Started | 13 |
| Alternate page with proper canonical tag | Website | Not Started | 10 |
| Crawled - currently not indexed | Google systems | Not Started | 144 |
| Discovered - currently not indexed | Google systems | Passed | 7 |

The 404 drilldown shows **12 affected pages**, with examples including the pruned report files. No **Validate fix** action was available or clicked; the prior validation remains failed pending re-crawl of the accepted and retired URLs. The three pruned QA manifest paths remain accepted permanent 404s.

## 3. URL Inspection / Request Indexing

Quota used: **10/10 accepted** (“URL was added to a priority crawl queue”). One queued URL was already indexed and skipped.

| URL | Status before | Result |
| --- | --- | --- |
| `works/Friedman2026SortitionUpstreamNTQR180.html` | Crawled - currently not indexed | Requested |
| `works/Friedman2026DomainLanguageSpecifyingControlled182.html` | Crawled - currently not indexed | Requested |
| `works/Friedman2026CaliforniaPublicRecordsTechnical173.html` | Crawled - currently not indexed | Requested |
| `works/Friedman2026ENTOENcryptedTypedOmnitrack167.html` | Crawled - currently not indexed | Requested |
| `works/Friedman2023ActiveInferenceInstituteActive061.html` | Discovered - currently not indexed | Requested |
| `works/Friedman2023ATLASQuestionOrientedApproach136.html` | URL is unknown to Google | Requested |
| `works/Friedman2025ConCatEnateEmulation129.html` | Discovered - currently not indexed | Requested |
| `works/Friedman2023SlidesIris139.html` | Discovered - currently not indexed | Requested |
| `works/Friedman2024PushPullPrimingSequence134.html` | Discovered - currently not indexed | Requested |
| `videos/institute-QmVuId8SY8k.html` | Crawled - currently not indexed | Requested |
| `works/Friedman2026RefinementGoldMetallurgicalAnalogy177.html` | URL is on Google | Already indexed; skipped |

## 4. Weekly monitoring

- **2026-12-10** captured above with the **All known pages** filter.
- 2026-11-26 and 2026-12-03 were not captured; the UI no longer exposes those historical indexing snapshots.
- 2026-12-17 was not due at closure. Issue #89 was closed by owner instruction after the December 10 pass; future periodic observations should use a new tracking issue.

## 5. Result

- Sitemap current: **Success**, 2,670 URLs, 0 videos.
- Remaining indexing queue: all 10 daily requests accepted; quota exhausted.
- 404 validation: still **Failed**; no re-validation clicked. Accepted and retired 404s remain, and the fix has not been re-crawled site-wide.
- No intended exclusion was validated or dismissed.
