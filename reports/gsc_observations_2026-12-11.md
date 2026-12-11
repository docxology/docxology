# GSC observations — 2026-12-11

Property: `https://danielarifriedman.com/` (URL-prefix). Account: `danielarifriedman@gmail.com` (property owner).
Release context: post-media-split candidate `28b91a239` / deployment run `48880116478`.
Tracking: Issue #142.

Collected through the signed-in Chrome DAF profile via its authenticated AppleScript tab bridge. No CAPTCHA or quota challenge was hit.

## 1. Sitemaps

| Item | Observation |
| --- | --- |
| `/sitemap.xml` before | Success, submitted Dec 10 2026, last read Dec 10 2026, **2,670** discovered pages, 0 videos |
| Action | Re-submitted `sitemap.xml` for the Dec 11 release |
| `/sitemap.xml` after | Success, submitted/last read Dec 11 2026, **2,680** discovered pages, 0 videos |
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

The 404 drilldown showed the prior failed validation and examples including pruned report files. I started a new validation from the drilldown.

| 404 validation action | Observation |
| --- | --- |
| Previous validation | Failed; started 11/19/26, failed 11/27/26 |
| New validation | **Validation started — 12/11/26** |
| Pending | **12** |
| Failed | **0** |

The three pruned QA manifest paths remain accepted permanent 404s. The work stubs #049 and #193 were previously confirmed live HTTP 200; this pass did not reclassify intended exclusions.

## 3. URL Inspection / Request Indexing

No Request indexing actions were taken in this pass. The daily quota was left unused because the task was the post-split sitemap and 404 validation review.

## 4. Weekly monitoring

- **2026-12-11** captured above with the **All known pages** filter.
- Weekly observation remains due **2026-12-17**; compare the indexed/not-indexed buckets and the new 404 validation outcome at that time.
- Do not recreate or submit the retired image sitemap.

## 5. Result

- Sitemap current: **Success**, **2,680** discovered pages, 0 videos.
- Indexing: **219 not indexed / 2,428 indexed**; unchanged from the Dec 10 scope.
- 404 validation: **new validation started 12/11/26**, 12 pending, 0 failed.
- No intended exclusion was validated or dismissed.

Limits: this is one authenticated observation and a validation start; it does not prove future indexing or that every 404 will be recrawled. The historical Page-indexing snapshots are no longer exposed by the UI.
