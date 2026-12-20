# Evidence and coverage refresh

Public APIs and profile pages are freshness evidence, not automatic replacements
for curated rows. Refresh before a claim-sensitive release, then review every
change before regeneration.

```bash
GITHUB_TOKEN="$(gh auth token)" uv run python3 code/orchestrators/refresh_public_sources.py
GITHUB_TOKEN="$(gh auth token)" uv run python3 code/orchestrators/refresh_public_source_inventory.py
GITHUB_TOKEN="$(gh auth token)" uv run python3 code/orchestrators/build_github_inventory.py
GITHUB_TOKEN="$(gh auth token)" uv run python3 code/orchestrators/sync_paired_publications.py --include-aii
uv run python3 code/orchestrators/build_public_source_review.py
```

The supplemental profile inventory records direct browser responses and
checked alternatives separately. DBLP's XML identifies the exact PID and
profile name. The ResearchGate and PhilPeople archives retain their capture
dates. Semantic Scholar's author-name API supplies advisory candidates from
the first page. Keep these candidates separate and verify their identities
with publication and author records before using them in a claim. Inventory
counts describe the original routes. The report also includes the date each
alternative was checked.

`build_public_source_review.py` writes a dated JSON and Markdown review record
under `reports/`. It is deliberately read-only with respect to curated source:
it never edits bibliography rows, paper metadata, claims, Scholar metrics,
repository classifications, or generated site data. Its `--check` mode
re-renders both artifacts without writing and fails on any difference.

For a pre-deploy committed review, the renderer records the latest non-control
payload revision. This permits the dated review itself to be committed in the
same narrow control tail as the Pages manifest without making its no-write
check self-referential. It is not a deployment receipt. After Pages has
deployed a clean candidate checkout, regenerate the review with
`--exact-source-revision` before creating the deployment attestation; that
mode binds its `source_commit` and `source_tree_sha` to the exact current
candidate `HEAD` required by `validate_repo.py --release`.

After capturing the deployed snapshot, copy the latest committed pairing to
scratch storage to retain matching apply receipts. Run a full live scan with
`sync_paired_publications.py --post-deploy --include-aii --report PATH` against that copy.
Omit `--cache-reports` and `--apply`. After a successful run, copy
the reviewed output to `reports/public_source_pairing_YYYY-MM-DD.json` for
the snapshot's UTC date. Both captures must fall on that day. Exact review
and its `--check` pick up this optional file automatically. Preserve it alongside
the attestation because the review binds its path and SHA-256. Routine
regeneration continues to use the committed `paired_publications_*` report.

If the GitHub–Zenodo scan is rate-limited or otherwise refuses to write a
fresh pairing report, do not let the prior dated report stand in for the failed
refresh. Record the bounded failure in the review artifact instead:

```bash
uv run python3 code/orchestrators/build_public_source_review.py \
  --pairing-refresh-status failed \
  --pairing-refresh-note "GitHub release API rate-limited; sync_paired_publications.py refused 403/429 warnings"
```

Without that flag, the builder still marks a pairing report older than the
selected public-source snapshot as deferred and stale.

The review record assigns each candidate one of `applied`, `deferred`, or
`rejected`, and explicitly includes:

- GitHub–Zenodo candidates and ambiguous DOI/release relations;
- DOI-role reconciliation proposals or conflicts;
- repository-classification queue rows;
- Scholar metrics; and
- every time-sensitive biographical claim in the claims ledger.

Treat a public endpoint response as evidence for review, not evidence that a
claim should be rewritten. In particular, Scholar metrics remain **deferred**
unless a direct authenticated verification receipt is supplied. A valid receipt
must name the canonical `profile_id`, state `direct: true` and
`authenticated: true`, include `verified_at`, and provide non-negative integer
`citations`, `h_index`, and `i10_index` fields under `metrics`. Even then, a
difference is only a reviewed candidate: record the observation deliberately
with
[`record_scholar_observation.py`](../../code/orchestrators/record_scholar_observation.py)
(it writes the snapshot and its SHA-256-bound receipt together), run
`sync_scholar_metrics.py`, and regenerate dependent outputs afterward.

The release source contract is stricter than the review queue: every curated
snapshot is bound to
[`data/scholar-verification-receipt.json`](../../data/scholar-verification-receipt.json).
That sidecar records the direct/authenticated assertion, the canonical metrics
and as-of date, a source/method note, and the SHA-256 of the exact snapshot
bytes. The recorder writes both files from one in-memory representation, so the
receipt is never edited by hand: the operator supplies the observed values and,
for a run that writes, `--attest-direct-authenticated` (the assertion is never
inferred), and the tool validates the written pair from disk, restoring the
original bytes on any failure (and saying so plainly, with the files and the
re-run recovery path, if the restoration itself fails). Use `--dry-run` to
preview the old-to-new values and the predicted snapshot SHA-256, and `--check`
to confirm the pair already records an exact observation; neither writes, so
neither needs the attestation. The six typed numbers are cross-checked first: a
since-2021 value above its all-time counterpart, or an h-index or i10-index above
the citations in its column, is refused. An observation must be strictly newer
than the recorded `as_of`; `verified_at` defaults to now only within one day of
`as_of`, so pass `--verified-at` to state a later verification. Re-running a
recorded observation is a no-op, and a missing, stale, or undecodable receipt for
an already-recorded snapshot is regenerated on its own, reusing the earlier
receipt's `verified_at` when it still fits. The default receipt `source` and
method assert only a direct authenticated observation of the canonical profile;
put interface details such as which browser in `--source` or `--method` only when
you attest them. Then run
`uv run python3 code/orchestrators/sync_scholar_metrics.py --check`; a stale,
missing, anonymous, or mismatched receipt fails before derived surfaces can be
accepted. The sidecar can preserve an already-verified baseline across later
releases; it is not evidence that a new external refresh found a change.

Use an explicit review record before applying any queue item. For example, a
DOI-role proposal must be reviewed and supplied back to
`reconcile_paper_dois.py --apply`; a pairing decision belongs in
`data/paired-publication-decisions.json`; and catalog decisions belong in the
human-reviewed software/source records. Regenerate only deterministic
derivatives after those source decisions are made, then rebuild this report for
the candidate release revision.

Public-source observations and time-sensitive biographical claims use separate
durable review inputs: `data/public-source-observation-decisions.json` and
`data/biographical-claim-decisions.json`. Each decision names the exact queue
item, a timezone-qualified reviewer decision, rationale, and SHA-256 digests
of the observed evidence. The review renderer accepts an acknowledgement or
rejection only when those hashes still match; changed evidence returns the item
to `deferred`. An acknowledgement may explicitly record that no curated claim
change was required. Do not advance a snapshot baseline merely to make an
unreviewed observation disappear.

Apply only strong, reviewed GitHub–Zenodo pairs. Record ambiguous outcomes in
`data/paired-publication-decisions.json`; do not auto-create bibliography rows
from a plausible title match. Rebuild `data/coverage-exceptions.json` to keep
legitimate missing-folder, missing-full-text, no-DOI, no-URL, and non-paper
records explicit.

Google Scholar counts and current organizational roles require direct primary
verification. If a signed-in or otherwise authoritative view is unavailable,
keep the dated snapshot and caveat rather than guessing. Finish with
`regenerate_all.py --validate`, then inspect the newest source, reconciliation,
and pairing reports — then land per [settle.md](settle.md).

## Drift detection

When enabled, `.github/workflows/freshness.yml` runs on
its weekly schedule and supports manual dispatch. Check the workflow's state
and most recent successful run before relying on the drift signal. Use the
explicit refresh commands above when the workflow is disabled or its last
observation is unavailable.

The workflow runs `refresh_public_sources.py` with its `GITHUB_TOKEN` and
compares the resulting `facts` with the newest committed dated
`reports/public_source_snapshot_YYYY-MM-DD.json`. Both sides drop only the
`updated_at` and `stargazers_count` telemetry, which moves with ordinary
repository activity and is not a curated claim; counts, Zenodo first results,
repository renames, record titles, and the GitHub account `type` all still
count. Any difference opens a "Public-source freshness drift detected" issue, or
comments on the one already open, and the job log shows the differing facts.

- Zenodo searches request `sort=mostrecent`, so `first_title` and `first_doi`
  name the newest deposit and change only when a new deposit appears. Under
  relevance ranking they flipped between runs with no new record.
- The snapshot records each GitHub account's `type` (`User` or `Organization`),
  so a change of account type surfaces as drift instead of silently staling the
  wording in claims and `organizations.json`.
- `fetch_json` retries HTTP 429 and transient connection errors (`URLError`,
  `ConnectionResetError`, `IncompleteRead`) with bounded backoff and never
  retries any other 4xx. A check that still fails is stored `ok: false` and
  left out of `facts`, which the detector reads as a missing label; the script
  exits 0 regardless, so confirm every check is `ok` before accepting a snapshot
  as a baseline.
- A reviewed baseline must reach `main` to quiet the detector. The workflow
  reads the checked-out default branch, so a snapshot that exists only on a
  working branch or in a local tree changes nothing. Closing an issue does not
  quiet it either: the next drift opens a new issue. Land extractor changes that
  add or rename facts together with, or before, the snapshot they shape.

## External-link triage categories

`check_external_links.py` writes `reports/external_links_<date>.json` and
`build_external_link_triage.py` classifies each row:

| Category | Meaning |
| --- | --- |
| `ok` | 2xx or 3xx response. |
| `verified-via-doi-registry` | A `doi.org` URL answered 403 or 429, and the doi.org handle API (`https://doi.org/api/handles/<doi>`) returned `responseCode` 1. The DOI is registered; the landing page itself was not verified. |
| `bot-protected-or-rate-limited` | 401, 402, 403, 429 or 999 with no successful registry lookup. Verify manually before replacing. |
| `needs-replacement` | 404, or a handle lookup that reports the DOI as not found. |
| `upstream-transient` | 500, 502, 503 or 504. |
| `timeout`, `connection-failure`, `review` | No response in time, no connection, or an unexpected status. |

The registry lookup runs only for 403/429 rows on `doi.org`, `dx.doi.org` and
`www.doi.org`. It runs inside the checker's bounded worker pool, retries a 429
or 5xx at most twice, and honors `Retry-After` (capped at 30 seconds). A row's
`ok` and `status` are never rewritten, so a successful lookup is recorded as
`registry_status: "registered"` and never counts as `ok`. A lookup that cannot
complete records `registry_status: "unavailable"` and leaves the category
unchanged. A refresh run is separate evidence from this contract.

### Maintaining access alternatives

Keep the original citation and add a row under [Access alternatives](../../pages/LINKS.md#access-alternatives).
Use one HTTPS link in each of the first two columns. Choose `Record` for the same
work, entry or query and `Context` for partial evidence. Explain limits and add
any available text in the last column. Verify the identity and scope manually.

Run the full external checker and rebuild triage. The checker requests the
alternative with GET, screens common challenge titles and checks the DOI in
Crossref responses. For ORCID, verify the public XML record’s owner identifier.
The known LinkedIn profile on each hostname uses a body-checked GET. The
report keeps the host-specific observations and links both to the same
Discovery row. The public post supplies byline context.
For the site-hosted PhilPeople publication list, triage checks the tracked
HTML bytes against the reviewed SHA-256. The snapshot has a fixed observation
date. Verify the hosted bytes after deployment.

The same table supplies [Discovery](../../discovery.html#access-alternatives),
which puts the reader route first and keeps the original source in the last
column. Use a note consisting of a single `Read the full text` link plus a
period to put a local `papers/.../full_text.md` ahead of citation metadata.
Triage links directly to each source's stable row in Discovery.

For external destinations, triage requires a complete HTTP 200 at the listed
URL in the same report. Europe PMC checks the exact live API query and uses the dated, digest
pinned inventory only after an observed failure at that API URL. HTTP 403,
429, 999 and timeouts qualify. Supplementary profile routes
also qualify if the browser endpoint refuses access, returns an interstitial or
suffers a transient connection or server failure. The listed alternative must
match the provider route and coverage classification. For DOI
links the handle must also be registered. Review `without_alternative` for
new failures and `context_only` for gaps in coverage. The raw warnings and
404 release gate still apply.
