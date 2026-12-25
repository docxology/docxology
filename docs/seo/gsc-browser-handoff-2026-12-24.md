# Google Search Console browser-agent handoff — 2026-12-24

**Mission:** Collect a signed-in, read-mostly Search Console follow-up for
`https://danielarifriedman.com/` and return exact observations that can be
written into `reports/gsc_observations_2026-12-24.md`.

**Property:** URL-prefix property `https://danielarifriedman.com/` (apex, not
`www`). Use the already signed-in owner browser profile. The `www` property is
checked only for the retired sitemap entry described below.

**Procedure reference:** [gsc-followup.md](gsc-followup.md).

**Release context at handoff time:** canonical `main` was
`4c0cd95adcdc1e408ae97845d880cab384363e29`; the last recorded Pages deployment
was workflow run `51681629636` (successful, deploy artifact verified
1222/1222). If newer commits are live when you run this, record the actual
deployed commit/deployment you observe rather than assuming this SHA.

**Machine preflight at handoff time:** `gsc_followup_preflight.py` passed
(`overall: PASS`) with **2,781** sitemap URLs, 10 priority URLs indexable,
all priority hubs and redirect stubs returning HTTP 200, and
`/sitemap-images.xml` returning HTTP 404 as intended. If terminal access is
available, rerun:

```bash
uv run python3 code/orchestrators/gsc_followup_preflight.py
```

Do **not** treat this preflight as a substitute for the signed-in console
observation. Report any drift from these values.

---

## Hard safety and scope constraints

- Do **not** change account ownership, users, permissions, property settings,
  URL-removal requests, or Search Console settings.
- Do **not** bypass CAPTCHA, reCAPTCHA, login, quota, or access challenges. If a
  challenge or sign-in is required, stop that action and report it as blocked.
- Do **not** create, resubmit, or recreate `sitemap-images.xml`. It is retired
  and intentionally returns 404. The only allowed action involving it is
  removing an existing retired-sitemap row if one is still listed.
- Do **not** click **Validate fix** on a bucket unless every affected URL in
  that bucket is a real published URL with a live, site-wide fix. Never use
  Validate fix to dismiss intentional noindex, redirect, paper-folder, or pruned
  report exclusions.
- Do **not** request indexing for redirect stubs, `papers/{folder}/` pages,
  `/videos/`, or any `noindex` page. Request indexing only for canonical
  `index, follow` pages.
- Respect the daily URL Inspection quota (historically about **10 requests per
  day**). Stop when the quota is reached; do not retry in a loop.
- Do not paste or expose credentials, session tokens, cookies, or private
  account data in the final report.

---

## Step-by-step tasks

### 1. Confirm property and capture starting state

1. Open [Search Console](https://search.google.com/search-console) and select the
   URL-prefix property `https://danielarifriedman.com/` (apex).
2. If the signed-in account cannot access the property, stop and report the
   blocker without changing accounts or requesting access.
3. Record the account/profile used (owner role only; do not record secrets)
   and the UTC timestamp when the observation starts.

### 2. Sitemaps

Open [Sitemaps](https://search.google.com/search-console/sitemaps?resource_id=https://danielarifriedman.com/).

Record a before snapshot:

- every listed sitemap row and its status;
- submitted date, last-read date, and discovered URL count;
- whether the retired `sitemap-images.xml` row appears on the **apex** or
  **www** property.

Actions:

1. Resubmit `sitemap.xml` on the apex property (enter `sitemap.xml` under
   **Add a new sitemap** → **Submit**). If it is already listed, resubmission is
   still the intended refresh action. Record the exact confirmation message.
2. If `sitemap-images.xml` appears on either property, remove only that retired
   row. Record that it was removed. If it is absent, record "not listed".
3. Never add/resubmit `sitemap-images.xml` or any other sitemap.

Record an after snapshot with status, submitted date, last-read date, and
discovered URL count. Compare the discovered count against the expected local
sitemap count **2,781**; Google's last-read count may lag the deployment.

### 3. Page indexing and validation status

Open [Page indexing](https://search.google.com/search-console/index?resource_id=https://danielarifriedman.com/)
and select the **All known pages** filter (record the exact filter used).

Record:

- indexed and not-indexed totals;
- every visible "Why pages aren't indexed" row, with reason, source
  (Website vs Google systems), validation status, and page count;
- the report's "last updated" date.

Previous signed-in state for comparison
([2026-12-11 observation](../../reports/gsc_observations_2026-12-11.md)):
indexed **~2,428**; not indexed **219** (404 = 12, Page with redirect = 33,
Excluded by noindex = 13, Alternate page with proper canonical = 10, Crawled —
currently not indexed = 144, Discovered — currently not indexed = 7). A new
404 validation had been started on 2026-12-11 with 12 pending, 0 failed.

Check the **Not found (404)** drilldown:

- record whether the 12/11 validation is still pending, passed, failed, or
  replaced;
- list every affected URL shown (or all examples if the full list is shown);
- check each listed URL against the live site without destructive actions.

Known 404 context:

- The legacy work redirect stubs
  (`works/Friedman2026CogSecSkillsMultiharnessCognitiveSecurity174.html`,
  `works/Friedman2025CEREBRUMCaseEnabledReasoning118.html`,
  `works/Friedman2026LiteratureReviewArchitectureActive110.html`,
  `works/Friedman2023ATLASQuestionOrientedApproach049.html`,
  `works/Friedman2026TemplateApproachReproducibleGenerative193.html`) and
  `papers/2024_PopulationSearch/` are live HTTP 200 redirects/canonical pages
  per preflight.
- The three pruned May 2026 QA manifests
  (`reports/browser-smoke/2026-05-15/manifest.json`,
  `reports/visual-qa/2026-05-15/manifest.json`,
  `reports/browser-smoke/2026-05-13/manifest.json`) are expected permanent
  404s and need no stub.
- A validation can remain failed while those expected pruned files are listed.
  Do not click Validate fix merely to clear them; report the state and let the
  maintainer decide.

Review other buckets against the legitimate-exclusion list in
[gsc-followup.md](gsc-followup.md#step-3--review-exclusions-validate-only-real-fixes):

- `www` property: expect 0 indexed and Page with redirect (301 to apex).
- `search.html?q=…`, `collections.html?add=…`, and other parameter variants are
  expected redirect/canonical variants.
- `papers/{folder}/` pages and legacy redirect stubs are expected
  noindex/canonical exclusions.
- `/videos/` index is intentionally `noindex, follow`; per-video pages and
  `videos.html` are the indexed surfaces.

### 4. URL Inspection and Request indexing

Use [URL Inspection](https://search.google.com/search-console/inspect?resource_id=https://danielarifriedman.com/)
for canonical URLs. Check each URL's status (indexed / not indexed / unknown),
canonical/crawl details, and record whether **Request indexing** was available.

Priority order, respecting the ~10/day quota:

**A. Priority hubs from the runbook (check first; request only if not indexed
and available):**

- `https://danielarifriedman.com/`
- `https://danielarifriedman.com/repositories.html`
- `https://danielarifriedman.com/videos.html`
- `https://danielarifriedman.com/software.html`
- `https://danielarifriedman.com/exports.html`
- `https://danielarifriedman.com/catalog.html`
- `https://danielarifriedman.com/cite-verify.html`
- `https://danielarifriedman.com/discovery.html`
- `https://danielarifriedman.com/publications.html`
- `https://danielarifriedman.com/works/`

**B. Carry-over and new canonical work/video pages if quota remains:**

- `https://danielarifriedman.com/works/Friedman2026AgenticSecurityOperatingSystems218.html`
- `https://danielarifriedman.com/works/Friedman2020InnovatorSCatechism090.html`
- `https://danielarifriedman.com/works/Friedman2026GNNLifeGeneralizedNotation278.html`
- `https://danielarifriedman.com/works/Friedman2026GNNResearch266.html`
- `https://danielarifriedman.com/works/Friedman2026GNNDomainMusic273.html`
- `https://danielarifriedman.com/works/Friedman2026WeatherAdaptiveObservationWhere291.html`
- `https://danielarifriedman.com/works/Friedman2026ParticipatoryBudgetingWhosePriorities299.html`
- `https://danielarifriedman.com/works/Friedman2026TeamSportCollectiveAnticipation290.html`
- `https://danielarifriedman.com/works/Friedman2026HearableStateSpaceMusic279.html`
- `https://danielarifriedman.com/videos/institute-QmVuId8SY8k.html`

For each inspected URL record: URL, status before inspection, canonical/crawl
detail shown, whether Request indexing was clicked, and the exact UI result
(e.g. accepted priority crawl queue message, already indexed, quota message,
or error). If an attempt errors or a CAPTCHA/challenge appears, stop that
action and report the exact message; never bypass the challenge.

Do not inspect/request redirect stubs, `papers/` pages, `videos/index.html`,
`404.html`, or noindex URLs.

### 5. Weekly monitoring note and handoff output

Also record:

- the date you observed and the **All known pages** filter selection;
- any new/unexpected 404 sample URL not in the known context above;
- any quota exhaustion or UI error;
- whether any action was left incomplete.

Return a structured report using the same sections as the existing dated
observations, ready to save as `reports/gsc_observations_2026-12-24.md`:

```markdown
# GSC observations — 2026-12-24

Property: `https://danielarifriedman.com/` (URL-prefix).
Account/role: ...
Release context: commit ... / deployment ...
Provenance: signed-in Search Console UI observation; not a release attestation.

## 1. Sitemaps
- before: ...
- action: resubmitted sitemap.xml / result: ...
- retired sitemap-images.xml: ...
- after: ... discovered URLs (expected local count 2781)

## 2. Page indexing (filter: All known pages; report last updated ...)
| Reason | Source | Validation | Pages |
|---|---:|---|---:|
...

## 3. 404 drilldown
- previous validation state: ...
- current state: ...
- affected URLs/examples: ...
- live status notes: ...

## 4. URL Inspection / Request indexing
Quota used: X/10
| URL | Status before | Action | Result |
...

## 5. Result / blockers
- ...
```

Do not modify repository files, commit, push, or deploy. Return the report and
the exact observed values to the parent thread.
