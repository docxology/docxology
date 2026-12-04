# Report retention

Historical reports are evidence, not disposable build by-products. Current
report manifests remain served by Pages; dated visual-QA screenshot binaries
remain committed in GitHub but are intentionally omitted from the bounded Pages
artifact. Older material is retained in Git history or a release archive only
after its provenance is recorded. This policy applies before any historical
report or screenshot directory is removed.

## Retention classes

- **Current:** the latest report required by validation stays in the repository
  and its manifest stays in the Pages projection; the newest dated receipt of
  every report family (and every file sharing that newest date) likewise stays
  published. Visual-QA screenshot binaries remain in the repository with their
  manifest SHA-256 values and are retrieved through the manifest's
  repository-relative path plus a GitHub raw/tree template for the commit that
  contains the evidence.
- **Archive:** superseded evidence may move out of the Pages projection only
  when a durable Git commit, GitHub release asset, or externally stable archive
  location is recorded. Since 2026-09-11 the default archive tier is
  projection-only omission: superseded dated reports — top-level receipts
  strictly older than their family's newest receipt, and whole dated screenshot
  sets older than their parent's newest date — leave the Pages artifact
  automatically while remaining in the Git checkout, so no retention entry is
  needed for it. Removal from the checkout requires the review below.
  Relative, same-origin, and unpinned citations from published pages or data
  protect the report bytes. An exact-commit GitHub blob or tree URL for this
  repository's `reports/` archive serves the historical citation separately.
  Verify the committed archive object before switching a citation to it.
- **Remove from checkout:** only an archived item with a reviewed entry in
  [`data/report-retention.json`](../../data/report-retention.json) may be
  pruned. This does not authorize rewriting Git history.

## Public repository-link projections

`data/public-link-evidence.json` is a closed, SHA-256-bound inventory of literal
historical reports and archived document extractions containing unavailable
repository references. Curated metadata, generated HTML and ordinary prose
have no historical-link exemption. The regression suite pins the ledger bytes;
new entries require review of the exact path, class, hash, reason and date.

An explicitly mapped report may have a public copy named
`reports/public_projection_<original-name>`. Both original and copy hashes are
bound in the ledger. The existing `public-owned-repositories-v1` projector
preserves records in these copies, replacing unavailable URL text without
changing observation dates, creator credits or recorded counts. These copies
are public views, not new upstream observations. Historical decisions retain
their original hashes and use exact-commit archive citations; current consumers
bind the projection hash and record the original hash separately.

The Pages builder omits mapped originals, including otherwise-current report
families, only after verifying both hashes. Its dangling-reference gate and
privacy regression reject published local links to omitted originals. The
ledger is an inventory rather than a live citation, like the artifact and
retention manifests. No original report, PDF or extraction is deleted or
rewritten. Literal PDF extraction exemptions do not authorize curated links.

## Required provenance record

Before running `prune_old_reports.py --apply`, add one entry per candidate to
`data/report-retention.json` with all of these fields:

```json
{
  "path": "reports/visual-qa/<YYYY-MM-DD>",
  "generated_at": "<ISO-8601 generation time of the set>",
  "provenance_sha256": "sha256 of the manifest or archive index before removal",
  "replacement_location": "git:<commit> or a durable release/archive URL",
  "decision": "remove-from-checkout",
  "reviewed_by": "name or accountable role"
}
```

The pruning tool rejects incomplete or duplicate records before deleting anything.
Apply also verifies the manifest hash and generation time, then compares every
current file and byte with the exact Git tree at the recorded commit. Missing
objects, extra/untracked files, changed bytes or executable modes, staged-only
changes, symlinks, and special filesystem entries stop deletion.
Use `git:<full-40-character-commit>` or the exact immutable
`https://github.com/docxology/docxology/tree/<commit>/<report-path>` archive URL;
remote archive accessibility must still be reviewed separately. Keep
the retention manifest itself in the release commit so later reviewers can
reconstruct why an artifact left the working tree.

## Operating sequence

1. Run the pruner without `--apply` and inspect its candidates. For a misplaced
   root-level screenshot copy, explicitly add `--legacy-root-set YYYY-MM-DD`
   to both preview and apply. It must predate the newest visual-QA set and
   contain only its manifest and PNG captures. It is never selected automatically.
2. Capture the source manifest/hash and create reviewed entries.
3. Confirm every `replacement_location` is durable and accessible to the
   intended audience.
4. Run the pruner with `--apply --retention-manifest data/report-retention.json`.
5. Regenerate manifests, validate links, and record the removal in the release
   change log.

Reference protection uses one shared scan per invocation with directory-boundary
matching. Destructive callers require complete Git and working-tree reader
observations; an unavailable reader or unreadable public source stops pruning.
It includes tracked and untracked public content; ignored local caches
do not define the published projection. Archive verification is repeated just
before each deletion; the repository lease must cover the entire operation.

No network snapshot, evidence ledger, publication-pairing report, or source
material is eligible for automatic pruning.

## Appendix: 2026-08-29 prune run (Option C)

On 2026-08-29 the first full application of this policy removed 4 superseded,
dated report sets, freeing **111.5 MB**:

| Path | Replacement |
| ---- | ----------- |
| `reports/visual-qa/2026-07-18` | `git:e7b6a45d68d5365d54b8f9d542ec589b1c351c1f` |
| `reports/visual-qa/2026-08-25` | `git:512cf51ba6287d535aab0a70774ea2faad702259` |
| `reports/browser-smoke/2026-07-29` | `git:57b5f35b95389f9db42644fc6cf526f3aa2418dc` |
| `reports/browser-smoke/2026-08-25` | `git:512cf51ba6287d535aab0a70774ea2faad702259` |

Each entry in [`data/report-retention.json`](../../data/report-retention.json)
records the set's generation time, the SHA-256 provenance hash of the
manifest before removal, the durable `git:` replacement commit, and the
reviewer identity, exactly as this document requires. Removal was from the
working checkout only; no history was rewritten and the current
browser/visual-QA manifests remain in the Pages projection.

**Scan-skip fix in `prune_old_reports.py`:** the pruner's reference safety net
(keep a dated subdir if any tracked file outside it references that path)
previously misread two surfaces as live references and blocked legitimate
pruning:

1. `_site/` — the generated local build projection mirrors the whole tree,
   including historical report paths, without being an actual consumer.
2. `data/report-retention.json` — the retention manifest names the very paths
   it authorizes for removal; reading it as a reference made every candidate
   self-blocking.

`code/orchestrators/prune_old_reports.py` now excludes both via the shared
reference scan in `code/src/report_references.py` (used by the pruner and the
Pages builder). The pinned behavior is
covered by `code/tests/test_prune_old_reports.py`. Strategic rationale and
revisit triggers for this prune: see
[`asset-strategy-adr.md`](asset-strategy-adr.md).
