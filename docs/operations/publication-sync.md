# GitHub and Zenodo Publication Sync

This is the canonical runbook for checking GitHub releases against Zenodo records and adding new or updated publications to the unified bibliography.

Use this workflow when new GitHub releases, Zenodo deposits, PDFs, or DOI versions may have appeared. The automation keeps [`pages/BIBLIOGRAPHY.md`](../../pages/BIBLIOGRAPHY.md), [`data/works.json`](../../data/works.json), paper folders, generated paper pages, and site indexes aligned.

## Intake Decision Map

Use this map before editing curated files:

| Public record found | Integrate with | Rule |
| --- | --- | --- |
| GitHub release + matching Zenodo DOI | [`sync_paired_publications.py`](../../code/orchestrators/sync_paired_publications.py) | Dry-run first; apply only `create_new` / `update_existing` actions from a warning-free report. |
| Zenodo DOI with no matching GitHub release | [Zenodo-only review](#zenodo-only-publications) | Observe the exact record, decide its representation, and curate approved source changes before regeneration. |
| GitHub repository or release with no archival DOI | [`pages/SOFTWARE.md`](../../pages/SOFTWARE.md) and [`build_github_inventory.py`](../../code/orchestrators/build_github_inventory.py) | Catalog it as software only when it belongs in the curated software table; do not invent a bibliography row. |
| New Zenodo version of an existing work | Existing row and folder | Update the current row/folder metadata; do not create a duplicate work unless it is intentionally distinct. |
| Ambiguous match | [`data/paired-publication-decisions.json`](../../data/paired-publication-decisions.json) | Record the review decision; future scans should report the exact pair as `already_reviewed`. |

The safest default is: **scan live sources, inspect the report, apply only strong pairs, and treat everything else as manual curation.**

## Source Contract

- [`code/orchestrators/sync_paired_publications.py`](../../code/orchestrators/sync_paired_publications.py) is the canonical GitHub Releases + Zenodo Records pairing tool.
- [`code/orchestrators/check_zenodo_uncataloged.py`](../../code/orchestrators/check_zenodo_uncataloged.py) reports Zenodo records for [reviewed intake](#zenodo-only-publications) even when no release pairing exists.
- GitHub releases provide source-repository and release context. Zenodo records provide DOI, archival metadata, record URLs, and downloadable PDFs.
- Fresh GitHub scans exclude drafts, releases without a publication timestamp, and temporary `untagged-` identities before storing release bodies or assets. Published prereleases remain eligible for review. A cached replay preserves the observations in its original report.
- Strong `create_new` and `update_existing` actions may be applied automatically with `--apply`.
- A strong pair whose GitHub repository is listed in
  [`data/repository-exclusions.json`](../../data/repository-exclusions.json) is
  classified as `needs_review`, never auto-created or auto-updated. The
  recorded profile/website/test/mirror/fork decision controls what happens next;
  it is not permission to add a new bibliography row.
- `needs_review` actions are review-only. Do not auto-apply them without manual curation.
- Same-title / same-GitHub-release Zenodo versions update the existing row instead of creating duplicate bibliography entries.
- **Canonical citation DOI = the DOI in `pages/BIBLIOGRAPHY.md`.** This is normally Zenodo's *concept* DOI (which resolves to the latest version), but a deliberately distinct work may use a version DOI to remain unique. Mirror that selected citation DOI in `metadata.json` as `doi`; retain a version/download record separately as optional `artifact_doi` and `artifact_doi_url`. Never replace the bibliography citation DOI merely because an artifact record has a different DOI.
- Run `check_zenodo_uncataloged.py` after a Zenodo refresh. Its dated report records any approved version-DOI exception with the exact record id, title, concept DOI, and bibliography DOI; a missing or changed approved exception, or any new version-only DOI citation, fails `--check` for explicit review.
- A Zenodo **software** record that supplements an already cataloged work (typically the GitHub-release archive of that work's repository) is cataloged by linking its concept DOI from the repository's `pages/SOFTWARE.md` row, provided the row's `[📄]` paper folder is cited by a bibliography row. The check lists such records under `software_cataloged` with that folder, and later releases under the same concept need no further entry. Zenodo also classifies some paper archives as software. A catalog link alone cannot represent a missing paper.
- A **standalone software release** has no paper folder. After checking the
  release, record an attributed acceptance in the pairing ledger with
  `representation: software-catalog`, `standalone_software: true` and an
  empty folder. Link the exact GitHub tag, concept DOI and version record
  from that repository's software row. The check requires a software deposit
  consisting entirely of ZIP, tar.gz or wheel packages, a matching version
  tag and the same frozen source report and file checks as other reviewed
  archives. Each subsequent release requires a separate review.
- A differently typed record may be a **manually reviewed supplemental source
  archive** of an existing paper. Preserve its observed upstream type. An
  independent manual review must record an attributed `accept` decision with
  `representation: software-catalog` in
  [`data/paired-publication-decisions.json`](../../data/paired-publication-decisions.json).
  The exception binds the exact version record, complete record/file manifest,
  frozen source-report SHA-256 and GitHub release candidate, together with the
  current repository URL, concept DOI and bibliography-linked paper folder.
  The check lists it separately under `reviewed_source_archives`; a ZIP file,
  title match or software link alone grants no exception or new bibliography row.
- A reviewed archive exception applies only to its exact version record;
  another version needs its own review. Historical decisions absent from the
  current observation, and records already covered by ordinary bibliography or
  software rules, do not create missing-record drift. New reports retain their
  unrepresented observations separately from approval receipts. `--check`
  re-resolves that context against current decisions, frozen evidence and
  catalog links, refusing missing context, erased receipts or changed bindings.
- Public APIs are freshness checks. Curated local rows remain the source of truth after review and application.
- Public pairing reports redact local filesystem paths from captured release
  bodies. A `body_redaction` record retains the policy and SHA-256 of the
  original text; cached replay preserves this provenance. Redaction does not
  change observation dates, pairing decisions, or apply receipts. Before
  correcting an existing report, retain its raw bytes in private evidence, then
  run `uv run python3 code/orchestrators/sync_paired_publications.py --redact-local-paths --report reports/paired_publications_YYYY-MM-DD.json`.
  This mode performs no network intake or classification. `--check` rejects
  local paths reintroduced into release bodies.

## Public repository links in imported evidence

The observed public inventory in `data/github-repositories.json` authorizes new
`docxology` repository links. Refresh that inventory before deliberate intake
when a new public repository is expected. The paired-report writer and the
ordered local `project_public_source_links.py` step remove unlisted owned links
from new report data and registry-refresh sidecars. The projection records an
original observation digest, preserves capture dates, and grants no new
observation or approval receipt. Missing inventory fails closed.

Frozen source-PDF evidence and literal historical extracts remain unchanged.
The shipped-source regression permits previously published references only at
their original paths in the pinned public baseline; those historical references
do not authorize newly imported links.

## Private branch reconciliation

Run [the reconciliation audit](../../code/orchestrators/audit_private_reconciliation.py)
with explicit `--baseline` and `--private-ref` values from a checkout that
already contains both Git objects. The reports contain private paths, ref
identities, and candidate source values. The command writes them to an
owner-only temporary directory by default and prints both paths. For retained
private evidence, pass `--json-output` and `--markdown-output` with destinations
outside all of its worktrees and shared Git metadata. To compare an existing report, repeat its refs,
report date, and both paths with `--check`. Keep the raw reports in private
storage. Any public correction still requires independent public evidence.

## Exact Edition Review and Intake Limits

The public pairing key keeps its six existing fields, including the canonical
concept DOI and URL. An `already_reviewed` acknowledgement additionally requires
the exact immutable Zenodo record ID and a SHA-256 of its complete normalized
record, including version, creators, related identifiers and file manifest.
Another record or a changed manifest returns to review even when its concept,
title and GitHub release are unchanged. Differing complete observations of one
concept in a release pool refuse classification; input order does not select
an edition. Exact duplicate observations may be deduplicated. A cached assertion cannot replace the
current decision ledger's edition binding.

Historical actors, dates and rationales remain historical. Bind an original
edition only from an explicitly frozen source report, or from a reviewed compact
`edition_evidence` derivation that records its original Git commit, report path,
blob object ID and SHA-256 plus the exact candidate and record hashes. Use an
exact `https://github.com/docxology/docxology/blob/<commit>/reports/<report>.json`
URL for the compact evidence location, so the archive reference does not request
an extra current Pages copy. The URL must match the declared commit and report;
foreign repositories, queries, fragments and mixed local/URL locations refuse. Missing,
unsafe, ambiguous or unavailable evidence leaves the decision explicitly
unbound; it grants no current-edition acknowledgement. New editions need their
own attributed decision and exact supersession context. Offline checks use the
curated compact evidence without fetching historical Git objects or republishing
whole superseded reports.

When an original record has both a public projection and a private identifier,
verify the unprojected observation against its original SHA-256 in memory.
For a reordered file list, compare every complete entry including duplicates
and confirm that every other field matches. Record only verified digest pairs
in `reviewed_edition_variants` with their record ID, original source report
hash, reviewer, date and rationale. A third digest requires fresh review.

GitHub repository and release readers allow at most 20 pages of 100 rows per
endpoint. They refuse malformed rows, repeated numeric identities and a full
final-budget page whose completion cannot be proved. This accommodates the
current inventories while keeping failures finite. A repository/profile count
warning blocks inventory publication and preserves the prior output.

Paired metadata updates merge generator-owned fields into the existing paper
index; reviewed extensions remain intact. Invalid existing JSON refuses before
apply changes publication files. A change to an abstract or keywords that already
has source provenance also requires explicit provenance review before apply.

## Explicit Zenodo Record Inclusion

A source deposit outside the two author searches may be included deliberately:

```bash
uv run python3 code/orchestrators/sync_paired_publications.py --include-aii --zenodo-record 23986505
```

Repeat `--zenodo-record` for at most 20 unique positive ASCII record IDs. Live
intake performs only those exact record GETs, validates the returned identities
and complete normalized manifests, and merges an existing ID only when its
normalized record agrees exactly. A failed GET, malformed response or conflict
is an API warning that blocks report publication and apply. No latest-version
guess, related-record crawl or review approval is implied.

With `--cache-reports`, no GET occurs: every requested ID must already be present
unambiguously in the verified same-day cached records (`--force` retains its
existing stale-cache semantics). The optional report field
`explicit_zenodo_record_ids` records declared inclusion, not a fresh retrieval
time. Cached declarations are validated and retained. A frozen
`source_observations` object is carried forward only when both serialized record
and release pools match exactly; filtering the pool or a new live intake omits
it. Keep actual capture times and receipt hashes separate from report generation.
The option is rejected with `--check` and `--redact-local-paths`.

## PDF Hosting Decision

For new works and editions, prefer the full PDF already archived in a versioned
Zenodo record, with metadata, work/paper pages, available extracted text, and
previews kept here. Preserve existing local PDFs and their published URLs. See
[the artifact policy](github-pages-artifact.md#primary-pdf-hosting-and-source-custody)
for the hosting boundary and unchanged size budgets.

A paper's reviewed `remote_primary_pdf` declaration records `name`, `url`,
`version`, `record_id`, `bytes`, and `sha256`. Use the exact version-specific
Zenodo file URL and an independently observed byte count and SHA-256; a concept
DOI remains the citation identity, not the selected file URL. Record that source
observation and any source-bound extraction under `source_evidence`. The shared
[`PaperResources` resolver](../../code/src/paper_artifacts.py) selects the remote
primary while keeping local PDFs as historical attachments. A filename match
does not establish that an existing extraction belongs to the selected edition.

Paired intake requests a local PDF from its version-specific Zenodo content
endpoint and verifies the declared size, checksum, and PDF header before
changing catalog files. The automatic download is bounded to 128 MiB and
publishes into a fresh path. Use the reviewed archive workflow for larger files.

For the paired apply command, `--no-download-files` suppresses a duplicate local
PDF download; it does not create the remote-primary declaration, verify external
bytes, or approve the pair. Curate the declaration and evidence deliberately
before regenerating. Keep version-specific file metadata and preserved historical
sources even when the full PDF remains external. The remote-primary backend
currently accepts Zenodo file URLs; GitHub Releases support is a future option.

## Authorship Authority

The Authors column in [`pages/BIBLIOGRAPHY.md`](../../pages/BIBLIOGRAPHY.md)
owns public bylines. Keep its reviewed contributor record in
[`data/work-authors.json`](../../data/work-authors.json) under the permanent
citation key. Ordinary `verified` records use title-matched registry evidence;
`document_verified` remains restricted to works without a DOI.

For a DOI-bearing work whose selected PDF byline differs from registry creator metadata,
use `doi_document_verified` after explicit source review. Bind the work number,
catalog DOI, paper folder and exact PDF record to the extracted `source`
SHA-256, verbatim `evidence`, PDF SHA-256, and `source_evidence` sidecar SHA-256.
Retain the raw `registry_baseline` and selected `document_baseline`, including
their different order, dates or version information. The `review` records the
reviewer, timezone-qualified time and reason; copy only observed ORCIDs.
The selected byline applies to that reviewed edition.

Registry refreshes preserve this selected byline and its frozen observations.
They record a separate `registry_refresh` observation and expose drift or
unavailable registry evidence for review, without turning a new fetch into a
fresh document attestation. Drift, unavailable registry evidence or an invalid
source binding fails `--check`. Check the evidence before applying author changes:

```bash
uv run python3 code/orchestrators/fetch_work_authors.py --check
```

Resolve changed bindings or reported drift explicitly; do not replace the
reviewed PDF order with registry order automatically.

## Literal Institutional and Grouped Credits

Retain exact, ordered registry display labels when an institutional or grouped byline does not establish individual name structure. A reviewed literal-credit record binds the permanent work ID, current catalog DOI/title/byline, source-evidence SHA-256, immutable record/version and complete raw creator-list hash. Its source sidecar also records the observed document credit labels.

Use `Organization` only for an established institutional label and `Unspecified` for unstructured labels whose person/group type is not established. Existing literal records retain their established compatibility behavior. Preserve raw ORCIDs in the frozen registry observation; do not assign one person's identifier to a composite label. Literal credits stay intact in CSL, protected BibTeX groups, CFF, generated documentation, visible bylines and citation metadata. An unspecified label produces a name-only JSON-LD object.

A registry refresh retains the reviewed byline and its frozen baseline. It records a separate observation and derives matching, drift or unavailable status from that observation's DOI, work ID and ordered raw labels. Check the saved observation and timestamp instead of trusting its status string. A refresh does not create a fresh document attestation.

## Citation and Software Identities

Keep a software archive DOI distinct from the paper's citation DOI. Generic citation exports and the dual-role validator retain the explicitly labeled paper-citation priority. SoftwareSourceCode JSON-LD uses an explicitly labeled software archive/software DOI when present, with the established fallback for rows lacking that declaration. Link an event book through its paper folder without asserting that its DOI identifies the software package.

## Existing-Edition Text and Curated Metadata

After selecting a verified edition, bind its current extraction to the exact PDF bytes and record. Preserve older local PDFs, extracted text, image provenance and curated summaries as historical sources. Retain independently curated tags and relations. Review edition-sensitive abstracts, methods, findings and provenance before changing them; an apply operation must not silently discard curated extensions or transfer old prose to a new edition.

For a retained raw extraction named `full_text_before_YYYY-MM-DD.md`, record its exact filename and SHA-256 in the paper's `source_evidence.json` under `historical_sources`. The local link audit recognizes the file as an extraction only when that binding matches its retained bytes. Unbound or changed files and ordinary paper documentation still receive the normal link check.

Source-text checks and quoted evidence establish what the selected document reports. They do not independently reproduce its numerical, empirical, formal or software-test results. A retained GitHub release reference remains distinct from a selected PDF edition unless explicit release links or verified file evidence establish their association.

## Advisory Source Availability

A successful advisory-page observation needs HTTP 200, nonempty content and a usable title. HTTP 202 challenge/empty responses and access errors remain unavailable observations. Preserve their actual response status/time in the report; do not turn an unavailable profile into a successful identity or publication check.

## Preconditions

Use a GitHub token so rate limits do not truncate repository or release scans:

```bash
GITHUB_TOKEN="$(gh auth token)"
export GITHUB_TOKEN
```

Before applying changes, check the worktree and preserve unrelated edits:

```bash
git status --short --branch
```

If other work is present, layer the publication-sync changes on top without reverting or normalizing unrelated files.

## Flickr Artwork Sync

The gallery export [`data/artworks.json`](../../data/artworks.json) is refreshed from the
Flickr REST API by [`code/orchestrators/sync_flickr_artworks.py`](../../code/orchestrators/sync_flickr_artworks.py)
(`flickr.people.getPublicPhotos` for NSID `43693624@N07`, paginated at 500 per page, with
per-photo `flickr.photos.getSizes` for the resolution map). Like every network fetch it is a
deliberate freshness step outside `regenerate_all.py`.

Setup: create a **non-commercial** Flickr API key at
<https://www.flickr.com/services/apps/create/>, export it as `FLICKR_API_KEY` in the shell,
and add it as the `FLICKR_API_KEY` repository secret for the scheduled drift check in
`freshness.yml`. The key is never committed and never written to a repository file.

```bash
export FLICKR_API_KEY="<your non-commercial key>"
uv run python3 code/orchestrators/sync_flickr_artworks.py --dry-run   # summary + coverage, no write
uv run python3 code/orchestrators/sync_flickr_artworks.py             # applies data/artworks.json
```

Modes: default writes the export; `--dry-run` fetches and prints a summary without writing;
`--check-drift` exits nonzero when the checked-in export differs from live (the CI gate);
`--allow-count-mismatch` accepts a fetch that returned fewer public photos than Flickr's
public total (see "Tags and scope" below; the default is to refuse it).
`--local-thumbs` is a separate no-API-key pass that derives the same-origin previews
(`assets/art-thumbs/<id>.jpg`) from the public Flickr size URLs already in the checked-in
export and needs neither `FLICKR_API_KEY` nor the API. It never changes
`data/artworks.json`; Flickr still hosts every full-resolution image, and each artwork page
keeps its license notice and Flickr backlink.
The export is deterministic — records sort by upload date descending, and `generated_at` is
reused when the body is unchanged — so an unchanged photostream produces a no-op rebuild.
Descriptions are HTML-unescaped exactly once (the pre-sync snapshot carried double-encoded
`&quot;` entities), so a description that literally contains `&amp;amp;` is stored as `&amp;`.

The dry-run and write paths print a coverage report: artwork count against Flickr's public
total, untagged records, empty and short (< 40 plain characters) descriptions, thin pages,
tag-count spread, license and media mixes, and the delta against the checked-in export (ids
added or removed, records whose tags or description changed). Before anything is written the
sync runs `validate_export` (key order, unique numeric ids, exact record fields,
whitespace-free unique tags, `flickr_url` and `https` URL shapes, upload timestamps, sort
order) and refuses to write an invalid export.

Offline and completeness options:

- `--coverage-local` needs **no API key and no network**: it runs the same structural
  validation and coverage report on the checked-in `data/artworks.json` and (without
  `--require-complete`) exits 1 only when validation finds errors. Use it to see tag and description coverage before or after a sync.
- `--require-complete` is opt-in: after a live fetch it exits nonzero, writing nothing, when
  any record is untagged or has an empty description. It combines with `--dry-run`
  (`--dry-run --require-complete` is the read-only gate) and, with `--coverage-local`, applies
  to the checked-in file. The default run does not require completeness.
- `--check-drift` ignores Flickr's volatile `views` counter (`DRIFT_IGNORED_FIELDS`): a
  views-only difference is reported as informational and exits 0, so the weekly
  `freshness.yml` check does not fail on view counts. The write path still stores the current
  views.
- `--local-thumbs` downloads only the public preview URLs already stored in the export
  (`Medium 800` > `Large` > `Medium 640` > `Medium` > `thumb`), caps each canvas at 480px on
  the long edge, preserves aspect ratio, and targets roughly 15-30 KB per file; unusually
  dense drawings shrink below 480px only as needed to stay inside the byte cap. Run it after
  a sync that added or changed artworks, or once on a fresh checkout. Missing or failed files
  are reported and left on the Flickr fallback; the command exits nonzero so a blocked host
  is visible. Gallery tiles and artwork pages prefer a local file when it exists and use the
  Flickr URL otherwise.

Tags and scope:

- `tags` holds Flickr's **clean** tag tokens (lowercase, spaces and punctuation stripped) and
  is the key that art collections ([`pages/ART_COLLECTIONS.md`](../../pages/ART_COLLECTIONS.md)),
  related works, the gallery filter and search match on. A quoted multiword Flickr tag arrives
  without its spaces — `"summer solstice"` is `summersolstice` — and is stored that way. The
  human-readable (raw) spellings are available from `flickr.photos.getInfo` (not called by
  this sync), so raw display tags are not synced and `tags` is never split further.
- The export is **public-only**: it uses the unauthenticated `flickr.people.getPublicPhotos`.
  Totals shown in Flickr's signed-in owner view include non-public photos and will be larger
  than `count` here; the public profile count is the one that should match. That owner-view
  caveat is about what you see on flickr.com, not about the sync's own check: the sync
  compares the fetched count with the `total` Flickr returns in the same
  `getPublicPhotos` response, so the two are the same public set.
- **A fetched count below that public total is a truncated fetch** (for example a pagination
  page that came back empty). The sync refuses it in every mode (write, `--dry-run`,
  `--check-drift`) with an error and writes nothing, before spending the per-photo
  `getSizes` requests, because writing the shrunken export would drop real artworks and a
  later `build_artwork_pages.py --prune-owned` would delete their pages. Re-run the sync; if
  the lower count is genuinely correct, pass `--allow-count-mismatch` to proceed (a warning is
  still printed and the coverage report shows the `MISMATCH`). A fetched count **above** the
  public total (photos uploaded while the fetch ran) is only a warning and does not block
  the write. `--allow-count-mismatch` has no meaning offline and cannot be combined with
  `--coverage-local`.
- A checked-in `data/artworks.json` that is not an object with an `artworks` list is treated
  as no previous export (with a warning) by `--dry-run` and the write path, so a resync can
  repair it; `--check-drift` reports it as drift. `--coverage-local` prints only the
  validator's messages (exit 1) for a structurally broken export and no coverage report.
- `width`/`height` are deliberately not synced into the export; the art grid contract is
  pinned by
  [`code/tests/test_art_thumb_dimensions.py`](../../code/tests/test_art_thumb_dimensions.py).
  Artwork-page `og:image:width`/`height` come from the derived local JPEG's actual frame
  header, not from invented manifest fields.

Post-sync order: after the sync writes `data/artworks.json`, rebuild every dependent with
`regenerate_all.py`, then review the diff.

```bash
uv run python3 code/orchestrators/sync_flickr_artworks.py             # 1. sync
uv run python3 code/orchestrators/sync_flickr_artworks.py --local-thumbs  # 2. same-origin previews
uv run python3 code/orchestrators/regenerate_all.py --validate        # 3. rebuild + validate
```

Run `uv run python3 code/orchestrators/build_artwork_pages.py --prune-owned` only if photos
were **removed** from Flickr: it is the one manual step that deletes generated pages for ids
no longer in the export (the rebuild only reports them as orphans).

## Refresh Public Sources

Refresh the public-source snapshots and GitHub inventory before a pairing
decision or software-catalog review:

```bash
GITHUB_TOKEN="$(gh auth token)" uv run python3 code/orchestrators/refresh_public_sources.py
GITHUB_TOKEN="$(gh auth token)" uv run python3 code/orchestrators/refresh_public_source_inventory.py
GITHUB_TOKEN="$(gh auth token)" uv run python3 code/orchestrators/build_github_inventory.py
```

The generated reports under [`reports/`](../../reports/) are evidence snapshots. They support review but do not replace the curated bibliography.
After a software-catalog edit, run
`uv run python3 code/orchestrators/render_github_inventory.py`. This local step
refreshes the inventory's `curated` flags and counts from the authoritative
`pages/SOFTWARE.md` and rebuilds both inventory pages
while preserving GitHub API facts and their observation timestamp. Its check
rejects stale catalog membership even when JSON and HTML agree with each other.
The 21-check snapshot in `refresh_public_sources.py` fans out through a
thread pool (order-identical output — the serial fan-out is now concurrent),
and `refresh_public_source_inventory.py` accepts `--cache-reports` to reuse a
same-day report's payloads instead of re-fetching (see the
[fast intake path](#fast-intake-path-small-data-only-changes) below).


Before enabling document drift as a release blocker, reconcile bibliography and
folder DOI roles through an approval-bound receipt:

```bash
uv run python3 code/orchestrators/reconcile_paper_dois.py \
  --report reports/doi_role_reconciliation_YYYY-MM-DD.proposed.json
# Review the proposed actions. Record the independent, attributed approval in
# a separate JSON record bound to its proposal/source/action hashes, then apply:
uv run python3 code/orchestrators/reconcile_paper_dois.py --apply \
  --approved-report reports/doi_role_reconciliation_YYYY-MM-DD.proposed.json \
  --approval reports/doi_role_approval_YYYY-MM-DD.json \
  --report reports/doi_role_reconciliation_YYYY-MM-DD.json
uv run python3 code/orchestrators/regenerate_docs.py --doi-audit
```

The audit must report zero conflicts before paper-document regeneration is
treated as a release gate. The generated proposal cannot approve itself: an
approval must name the reviewer, record a timezone-qualified review time, and
bind the exact proposal, source, and action hashes. Do not use it to infer a
new citation DOI from a download URL or a version-specific Zenodo record.

For a focused recent-release pass, use the pairing tool's date filter:

```bash
GITHUB_TOKEN="$(gh auth token)" uv run python3 code/orchestrators/sync_paired_publications.py --include-aii --since YYYY-MM-DD
```

Use a broad scan when the prior report is old, when API warnings appeared, or when the latest known publication date is uncertain.

## Dry Run Pairing

Run the pairing scan without changing curated files:

```bash
GITHUB_TOKEN="$(gh auth token)" uv run python3 code/orchestrators/sync_paired_publications.py --include-aii
```

This writes `reports/paired_publications_YYYY-MM-DD.json`. Review:

- `counts.github_releases`, `counts.zenodo_records`, and `counts.pairs` for scan coverage.
- `counts.create_new`, `counts.update_existing`, and `counts.needs_review` for action load.
- `actions[].action_type`:
  - `create_new`: strong GitHub + Zenodo pair not already represented in the bibliography.
  - `update_existing`: existing row/folder should receive newer DOI, version, PDF, metadata, or source links.
  - `needs_review`: plausible but ambiguous pair; inspect manually before changing curated files.
  - `software_cataloged`: a software-typed record already linked by concept DOI from a software row whose paper folder is cited in the bibliography; preserve that supplemental linkage without creating or updating a publication. Publication-typed records and unlinked software methods manuscripts still require normal intake.
- `already_reviewed`: exact release/record pair is recorded in `data/paired-publication-decisions.json` as represented, superseded, or version-history-only; do not create a duplicate row.
- `warnings[]` for API or metadata issues that may affect completeness.

Validate the latest cached report:

```bash
uv run python3 code/orchestrators/sync_paired_publications.py --check
```

Do not rely on a report that fails `--check`. A report with API warnings, count mismatches, or stale `create_new` actions is only a failed scan artifact, not evidence that the repository is current.

## Apply Strong Pairs

Apply only strong create/update actions:

```bash
GITHUB_TOKEN="$(gh auth token)" uv run python3 code/orchestrators/sync_paired_publications.py --include-aii --apply
```

Apply mode retains its download-by-default behavior. For a reviewed externally
hosted primary, use `--no-download-files` and record the declaration and source
evidence described in [PDF Hosting Decision](#pdf-hosting-decision).

Expected source-owned updates include:

- bibliography rows in [`pages/BIBLIOGRAPHY.md`](../../pages/BIBLIOGRAPHY.md)
- per-paper folders under [`papers/`](../../papers/) with `README.md`, `AGENTS.md`, `SKILL.md`, `metadata.json`, `CITATION.cff`, and reviewed local or remote PDF links
- [`papers/paper_metadata.json`](../../papers/paper_metadata.json)
- [`papers/README.md`](../../papers/README.md) and [`papers/AGENTS.md`](../../papers/AGENTS.md)
- software cross-links in [`pages/SOFTWARE.md`](../../pages/SOFTWARE.md) when a paired repository should be cataloged

Apply mode writes **folders and curated files only**. Run
[`regenerate_all.py`](#regenerate-dependent-surfaces) afterward for its two ordered
local passes, then validate. Generation of the resume/CV exports, current counts,
agent data (`claims.json`), and the `exports`/`updates`/`evidence`/`reconciliation`
pages goes through that driver. Refresh the live-site verification snapshot
separately when counts changed, as described below.
Apply also keeps the `**N** works` and `**N** indexed paper folders` prose counts
in [`pages/BIBLIOGRAPHY.md`](../../pages/BIBLIOGRAPHY.md) in sync via
`refresh_bibliography_counts`.

For a manually composed addition, update the bibliography’s works, type and
folder totals from the table. Add the new folders to the papers index and update
its heading count before regenerating. Link externally hosted PDFs using their
verified versioned URLs. The current-counts builder reads these source indexes;
it does not rewrite them.

## Fast Intake Path (Small, Data-Only Changes)

The full recipe above is the always-correct path. When the change is small and
the evidence is fresh, most of the network fan-out and regeneration work can
be reused instead of repeated. The fast path applies when **all** of these
hold:

- 1-3 new pairs, and the change is **data-only** (new/updated rows, folders,
  counts — no template, generator, or code changes).
- The prior same-day scan was **warning-free** (`sync_paired_publications.py --check`
  passes on it).
- A same-day snapshot/inventory exists (or you are willing to make one).

Command sequence:

```bash
GITHUB_TOKEN="$(gh auth token)" uv run python3 code/orchestrators/refresh_public_sources.py
GITHUB_TOKEN="$(gh auth token)" uv run python3 code/orchestrators/refresh_public_source_inventory.py --cache-reports
GITHUB_TOKEN="$(gh auth token)" uv run python3 code/orchestrators/sync_paired_publications.py --include-aii --cache-reports
GITHUB_TOKEN="$(gh auth token)" uv run python3 code/orchestrators/sync_paired_publications.py --include-aii --apply --cache-reports
uv run python3 code/orchestrators/check_zenodo_uncataloged.py --records-from reports/paired_publications_YYYY-MM-DD.json
uv run python3 code/orchestrators/regenerate_all.py --validate
```

Measured same-day on this machine (2026-09-15, empty-cache runs on live
network): the 21-check snapshot fan-out 11.4s serial-equivalent → 1.8s
parallel (6.4×, byte-identical modulo `generated_at`); the pairing scan
122.1s full → 0.60s with `--cache-reports` (~200×; 464 pairs — actions and
counts byte-equal, zero warnings, fingerprint hashes stable across the two
runs). Regeneration contributes the smallest share: cold chain 48 steps in
~1m52s; warm no-op rerun skipped 7/7 then-gated steps and ran the remaining
41 in ~1m35s (byte-identical tree; measured while only 7 steps were gated —
the gated set has since widened, so warm reruns now execute fewer steps) —
the network-side caches are the headline, not the skip savings. The full
settle battery (~6 min) and CI (~4 min) are unchanged and never skippable.

What each cache buys:

- `--cache-reports` on `refresh_public_source_inventory.py` reuses the
  same-day report's paginated Zenodo + slow-page payloads instead of
  re-fetching them. Freshness is keyed on `generated_at` (same-day only); any
  `!ok` section fails closed to a live fetch, `--force` reuses a stale or
  warned cache as-is, and reuse adds an `anchors` provenance block to the
  report.
- `--cache-reports` on `sync_paired_publications.py` reuses the same-day
  report's GitHub releases and Zenodo records. The `already_reviewed`
  classification is fingerprint-incremental: it short-circuits when the
  (bibliography, decisions) content hashes match the prior report's persisted
  `classification_cache`; on hash drift the full classification scan re-runs
  and the drift is surfaced via a stderr note — never absorbed.
  `create_new`/`update_existing`/`needs_review` are always re-derived.
  Cached-but-warned scans fail validation; `--force` lifts the same-day
  requirement only (warnings still fail closed).
- `--records-from <paired_report.json>` on `check_zenodo_uncataloged.py`
  reuses the pairing scan's Zenodo records — **one Zenodo fetch per intake
  instead of two**. It fails closed on a non-pairing source report, a warned
  scan, or a stale report unless `--force`. With this flag the recipe no
  longer needs a separate uncataloged-records network pass.
- `regenerate_all.py` is input-gated: every plan step that declares source
  inputs (`regenerate_all.py --list` prints each step's effective inputs)
  is **skipped when its input
  fingerprints are unchanged**. State lives in a gitignored local `reports/`
  state file named `regeneration-state.json` (never shipped to Pages); a
  fingerprint is recorded only after a
  successful run. Cached steps fingerprint their owning orchestrator and all
  shared Python libraries under `code/src/` in addition to declared data and
  template inputs; imported orchestrator helpers are explicit inputs in the
  plan. This conservative source dependency prevents a shared navigation,
  metadata, or parser edit from leaving old generated bytes behind. Byte
  changes invalidate the cache; mtime-only touches do not. Missing writers,
  missing shared source, unmatched patterns, and empty inputs never skip
  (failsafe). Steps without declared inputs are always-run by classification:
  cross-pass cycle consumers (current-counts, repository-classification,
  domain-pages read a projection rewritten later in the same pass), in-place
  patchers whose read scope equals their write scope (scholar metrics,
  citation CFF roles, site facts, SEO/security normalization, agent
  navigation), git-state-driven outputs (sitemap lastmod, release-integrity
  envelope), the whole-tree Pages projection, and renderers with no
  repository-file inputs (pillar pages, redirect stubs, 404 page, generated
  manifests). `--force` restores always-run, and `validate_repo.py` never
  consults this state — the `--check` battery stays the authority.

Do-not-skip list — the fast path shortens fetches and regeneration, never
validation:

- `regenerate_all.py --validate` (and `validate_repo.py`) — the
  `--check` battery remains the ungated authority regardless of skip state.
- `verify_live_site.py` whenever counts changed — the live snapshot must
  match local expected counts.
- `check_zenodo_uncataloged.py` — still required after every Zenodo-touching
  intake; `--records-from` only deduplicates its fetch.
- Sitemap re-commit **after** landing (its `<lastmod>` derives from git
  commit dates) — see [Acceptance Checks](#acceptance-checks).
- Receipt + rebind co-commit — a dated receipt committed without its binder
  rebind re-stales the binders. A new outbound publication URL requires a full
  current external-link scan and its exact paired triage before landing. Use
  the explicit prepayload source-evidence mode described in
  [settle.md](settle.md#pre-commit-source-evidence); strict assembly and
  postlanding checks remain unchanged.
- Discovery-pointer re-render when the intake created new dated reports:
  `latest_source_report()` resolves only **git-tracked** receipts
  (clean-checkout determinism — a committed page must never reference a
  receipt a clean checkout lacks). Cached source-report consumers declare
  `index_inputs`, so staging or untracking a receipt invalidates the cache
  without a byte change. The pointer steps are in the plan
  (`sync_site_facts.py`, `build_search_index.py`, `build_catalog.py`); a normal
  driver run now re-renders them when tracked membership changes. Two flows: (a) `git add` the new receipts
  *before* running the driver (staged counts as tracked) — the plan's
  pointer steps then consume them in the same lap and receipt + pointers
  land in one commit; this collapses the intended two-step acceptance
  cadence (evidence lands, then a reviewed source update consumes it), so
  weigh it per lap; or (b) after the payload commit, re-run
  `regenerate_all.py` normally (`--force` is an optional diagnostic), and land
  the pointer updates as a second payload commit before the binder tail.

And a `data/` intake still auto-raises the settle tier to `full`
([settle.md](settle.md)) — nothing here changes the landing battery.


## Manual Review Path For Ambiguous Pairs

For `needs_review` actions, inspect the GitHub release, Zenodo record, DOI, title, creator list, repository URL, and PDF before deciding.

Record manual decisions in [`data/paired-publication-decisions.json`](../../data/paired-publication-decisions.json) and, when useful, in a dated review queue under [`reports/`](../../reports/). An `accept` or `superseded` decision records the GitHub release + Zenodo record relationship; it does not by itself require a new bibliography row when the record is software/version metadata, version history, or an already represented work. Exact reviewed pairs will be reported as `already_reviewed` on future scans.

Use the [exact-edition rules](#exact-edition-review-and-intake-limits) above
when recording a decision. A new raw candidate retains its
`zenodo_version_record_id`, exact frozen `source_report` and
`source_report_sha256`; the report must retain that candidate and its complete
normalized record/file evidence. Compact historical evidence is a derivation
of the original review, never a new approval.

If the item is a real publication but cannot be safely auto-applied:

1. Add or update the row in [`pages/BIBLIOGRAPHY.md`](../../pages/BIBLIOGRAPHY.md).
2. Create or update the matching `papers/YYYY_Topic/` folder with `README.md`, `AGENTS.md`, `SKILL.md`, `metadata.json`, `CITATION.cff`, and reviewed local or remote artifact links.
3. Update [`papers/paper_metadata.json`](../../papers/paper_metadata.json) and paper indexes if the folder set changed.
4. Run the regeneration and validation commands below.

Do not create duplicate rows for newer Zenodo versions of the same work; update the existing row and preserve version-chain context where useful.

## Zenodo-Only Publications

Scan for candidates that have no matching GitHub release:

```bash
uv run python3 code/orchestrators/check_zenodo_uncataloged.py
```

Use `--records-from <paired_publications_report.json>` to review records from a
retained pairing scan. For a known version record outside the author searches,
use [explicit record inclusion](#explicit-zenodo-record-inclusion) in the
report-only pairing command before reviewing the retained records. The scan
writes a review report. Curated bibliography, paper, and software files change
only through the following review steps.

1. Identify the exact version record and confirm the title, type, authorship,
   and relationship to the concept DOI. Apply the
   [authorship rules](#authorship-authority) to individual, institutional, and
   grouped credit. Preserve the citation identity and work number for an
   edition of an existing work. Use the software catalog for an archive that
   represents software rather than a separate publication.
2. Follow the [manual curation steps](#manual-review-path-for-ambiguous-pairs)
   for a reviewed publication. Choose its domain from the source and document
   the selected edition using the [PDF hosting policy](#pdf-hosting-decision).
   Bind any locally retained PDF or remote primary to reviewed file evidence.
3. Register permanent identifiers for approved new bibliography rows with
   `uv run python3 code/orchestrators/export_bibliography.py --register-new-identifiers`.
   Run [regeneration and validation](#regenerate-dependent-surfaces) after
   the curated edits.

The former [`add_zenodo_only.py`](../../code/orchestrators/add_zenodo_only.py)
command remains as a migration notice. `--help` describes the replacement.
Former write invocations, including `<record_id>:<domain>` and
`--no-regenerate`, exit with status 2 before doing network or repository work.

## GitHub-Only Records

A GitHub repository or release without a DOI is not automatically a publication. Decide whether it belongs in:

- [`pages/SOFTWARE.md`](../../pages/SOFTWARE.md), for curated owned or AII-contribution software.
- [`data/github-repositories.json`](../../data/github-repositories.json), for the complete generated public GitHub inventory.
- [`repositories.html`](../../repositories.html) / [`repositories-forks.html`](../../repositories-forks.html), for the primary non-fork inventory and the separate fork archive.
- No curated surface, for forks, tests, internal-only releases, or repositories outside the profile scope.

After a curated software edit, run:

```bash
uv run python3 code/orchestrators/sync_software_html.py --apply
uv run python3 code/orchestrators/export_agent_data.py
uv run python3 code/orchestrators/render_github_inventory.py
```

Review the generated project profile linked from the catalog. A curated
repository has a `software/<owner>--<repository>.html` route. Add project visuals
through the source and license records described in [regeneration.md](regeneration.md).

## Storefront editions

The [published editions registry](../../data/published-editions.json) adds
storefront links to canonical work pages. For each verified public listing,
record the permanent `citation_key`, the bibliography’s canonical `doi`, the
`provider` and the public book `url`. Check that the listing matches the work by
title and author. Use the public book page once its edition is available.

The original DOI, dates and archival downloads still govern citation. Keep
publisher credentials, draft links, pricing decisions and rights records in
the publishing workflow. Regenerate work pages and validate the site after
changing the registry.

## Regenerate Dependent Surfaces

The bibliography export carries `publication_date` and `latest_update_date`
as ISO calendar strings (`YYYY`, `YYYY-MM`, or `YYYY-MM-DD`) or null.
The bibliography year is the fallback when no more precise first-publication
date is established. Matching publisher citation metadata can establish a
more precise date. A dated archive tied to a separate edition can establish
a later update when earlier publication is already supported.

Use [work publication history](../../data/work-publication-history.json) for
first or later edition dates that need an explicit reviewed source. Key each
record by its permanent citation key and bind its `identity` to the catalog
DOI, or to the exact publication URL for a DOI-less work. Record the observed
date and source URL for each edition. A repository commit date, catalog intake
date, or software-only release does not establish a publication date.

After any apply or manual curation, rebuild the generated layer with the single
dependency-ordered driver. It runs two ordered local passes by default to refresh
consumers of later-produced projections, then `--validate` checks the result:

```bash
uv run python3 code/orchestrators/regenerate_all.py --validate
```

`regenerate_all.py` is the write-mode counterpart to `validate_repo.py`'s ordered
`--check` sequence. It is **local-only and idempotent** — it does not run network
freshness steps (GitHub inventory, live-site snapshot, public sources), because each of
those writes a new dated report and mutates externally-sourced data, which would make the
command non-idempotent and inflate `reports/`. Run `--list` to print the plan without
executing.

Two follow-ups it intentionally leaves to you:

```bash
# 1. When counts changed (a new publication), refresh the live-site snapshot so its
#    expected_counts match local; otherwise verify_live_site --check reports a mismatch.
#    overall_ok may be false while GitHub Pages rebuilds — that is fine when the
#    report marks a locally-present 404 as deployment_pending or only has stale
#    content markers. A 4xx/5xx for a route missing locally remains a hard failure.
GITHUB_TOKEN="$(gh auth token)" uv run python3 code/orchestrators/verify_live_site.py

# 2. Core checks. See development.md for browser and full-suite prerequisites.
uv run --no-sync python3 code/orchestrators/validate_repo.py
uv run --no-sync python3 -m pytest code/tests -q -m "not browser and not manuscript_render" -n auto --dist loadfile
```

Land the intake with the settle driver (see [settle.md](settle.md)) — a
`data/` intake auto-raises to the `full` tier.

The `**N** indexed paper folders` prose count in `pages/BIBLIOGRAPHY.md` is now refreshed
automatically by apply (`refresh_bibliography_counts` updates it alongside the works
total). If `validate_repo.py` still reports `Stale generated <file>`, run the matching
generator from [`GENERATED.md`](../../GENERATED.md) and re-run `regenerate_all.py`.
Regenerate [`sitemap.xml`](../../sitemap.xml) **after committing** (its `<lastmod>` is
derived from git commit dates) — see [Acceptance Checks](#acceptance-checks).

## Reports Retention

`visual_qa.py` and `browser_smoke.py` write a fresh dated screenshot set under
`reports/<tool>/YYYY-MM-DD/` every run, and only the latest is read by validation. Left
unpruned these dominate the tracked tree (~88 MB at one point). Before any removal,
record a reviewed provenance-preserving decision in
[`report-retention.md`](report-retention.md) and `data/report-retention.json`; then
trim only the explicitly approved sets:

```bash
uv run python3 code/orchestrators/prune_old_reports.py          # dry-run
uv run python3 code/orchestrators/prune_old_reports.py --apply  # requires reviewed retention records
git add -A reports/ && uv run python3 code/orchestrators/validate_repo.py
```

It only prunes the self-contained screenshot subdirectories (and skips any still referenced
by published content). Dated JSON reports (`paired_publications_*`, `public_source_*`, …)
are intentionally retained — paper `metadata.json`, the claims ledger, and `GENERATED.md`
cite specific ones as provenance.

## Acceptance Checks

Before committing or pushing, confirm:

- [`publications.html`](../../publications.html) includes each new or updated work.
- [`data/works.json`](../../data/works.json) includes the canonical DOI, paper-folder path, and date values at supported precision.
- The [publication-year archive](../../works/years/) links to the permanent work page under its first-publication year. A later edition appears as an update date.
- Each publication folder has `README.md`, `AGENTS.md`, `SKILL.md`, `metadata.json`, `CITATION.cff`, and a reviewed local or remote artifact link when a PDF exists. A remote primary has exact source evidence; historical local PDF links still resolve.
- [`papers/<folder>/index.html`](../../papers/) exists for every bibliography row with a docs path.
- The curated [software catalog](../../software.html) links to any new project profile, and the profile links back to verified related works and source releases where available.
- [`sitemap.xml`](../../sitemap.xml), [`search-index.json`](../../search-index.json), [`GENERATED.md`](../../GENERATED.md), and [`data/generated-manifest.json`](../../data/generated-manifest.json) reflect the new public URLs.

After push, verify representative live URLs:

```bash
curl -L -I https://danielarifriedman.com/publications.html
curl -L -I https://danielarifriedman.com/data/works.json
curl -L -I https://danielarifriedman.com/papers/<folder>/
curl -L -I https://danielarifriedman.com/papers/<folder>/README.md
# Check this route only for a PDF included in the Pages manifest.
curl -L -I https://danielarifriedman.com/papers/<folder>/<paper>.pdf
# For a remote primary, check the exact versioned URL recorded in metadata.json.
```


## Historical pairing evidence and bounded hosting

Historical decision records may cite a source report through an exact-commit
GitHub blob URL after its committed object has been verified. The original
reports remain in repository history and the current checkout. This preserves
the evidence used for a past decision without requiring each superseded scan
body in the Pages projection. The shared citation scan excludes only exact
immutable links to this repository's report archive; local, same-origin, and
unpinned references still protect report files. Current scans remain published.
