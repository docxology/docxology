# Paper bundles, media, and social delivery

Every cataloged work has a paper folder under `papers/` and a generated posting bundle. The bundle is the template-composable contract between the archived paper, the public work page, and the delivery tools. Hand-authored paper material remains authoritative; generated files are projections.

## Per-folder contract

| File or directory | Owner | Purpose |
| --- | --- | --- |
| `metadata.json` | curated intake | Paper-specific title, abstract, keywords, methods, findings, DOI, and repository links |
| `README.md`, `AGENTS.md`, `SKILL.md` | `regenerate_docs.py` | Manifest-owned documentation guides |
| `CITATION.cff` | `generate_citation_cff.py` | Citation identity synchronized from the bibliography |
| `full_text.md` and `images/pageN_imgM.*` | `extract_paper_texts.py` | Extracted source text and figures, when a PDF is available |
| `images/cover.webp`, `images/highlight-N.webp` | `build_paper_media.py` | Generated cover page and up to four highlight figures/screenshots |
| `social/images/manifest.json` | `build_paper_media.py` | `PaperMedia.v1` manifest binding every generated image to source, hash, dimensions, alt text, and page |
| `bundle.json` | `build_paper_bundles.py` | `PaperBundle.v1` structured identity, links, media, and social copy |
| `SOCIAL.md`, `social/post.txt` | `build_paper_bundles.py` | Human-ready posting view and plain-text post |
| `social/<citation_key>.json`, `.md`, `.txt` | `build_paper_bundles.py` | Separate bundle, posting guide and plain text for each additional record in a shared folder |

The aggregate `data/social-bundles.json` contains every cataloged work, including the rare rows without a folder; totals live in [`reports/current_counts.md`](../../reports/current_counts.md), backed by [`data/current-counts.json`](../../data/current-counts.json). `social/README.md` is the cross-work index. Generated image names are reserved; extraction and media writers never overwrite `pageN_imgM.*` files.

## Documentation contract

Every folder under `papers/` carries a generated `README.md` and `AGENTS.md`, owned by [`papers/generated-documents.json`](../../papers/generated-documents.json). README keeps `Abstract`, `Keywords`, `Methods`, `Key Findings`, `Artifacts`, `Citation`, and `Related`; AGENTS keeps `Agent Roles`, `Extraction Log`, `Cross-References`, and `Repository Context`. Both link the generated counts — [`reports/current_counts.md`](../../reports/current_counts.md) and [`data/current-counts.json`](../../data/current-counts.json) — instead of hardcoding repository totals. Rebuild managed guides with `regenerate_docs.py --apply` and audit coverage, structure, and evergreen links with `audit_paper_docs.py --check`:

```bash
uv run --no-sync python3 code/orchestrators/regenerate_docs.py --apply
uv run --no-sync python3 code/orchestrators/audit_paper_docs.py --check
```

## Build and check

Run the deterministic writers from the repository root:

```bash
uv run --no-sync python3 code/orchestrators/build_paper_media.py --apply
uv run --no-sync python3 code/orchestrators/build_paper_bundles.py --apply
```

Use `--check` on either command for byte-exact drift checks. Targeted runs accept repeatable `--folder NAME`; `build_paper_bundles.py` also accepts `--work CITATION_KEY`. The generation plan runs media once before the work-cover and work-figure refresh and once after it so folders without a local PDF converge on the final cover assets.

## PDF editions

`sync_paper_editions.py` audits every folder against `metadata.json`:

```bash
# Read-only audit; writes nothing
uv run --no-sync python3 code/orchestrators/sync_paper_editions.py

# Download missing reviewed remote primaries and write the stable/dated reports
uv run --no-sync python3 code/orchestrators/sync_paper_editions.py --apply
```

The registry uses four statuses, `current`, `checksum_mismatch`,
`missing_remote` and `no_source`. Existing PDFs are preserved for review.
The offline `--check` compares local files with `data/paper-editions.json`.
The dated report in `reports/` also records download outcomes and any optional
`--online` observations. To compare those observations with Zenodo again, run
`--check --online`.

## Social delivery

The `paper-social` skill and `post_social.py` read a bundle and default to a dry run:

```bash
uv run --no-sync python3 code/orchestrators/post_social.py --list
uv run --no-sync python3 code/orchestrators/post_social.py --work CITATION_KEY --platform bsky
```

`--send` is limited to Bluesky and Mastodon and requires explicit user approval plus environment credentials (`BSKY_HANDLE`/`BSKY_APP_PASSWORD` or `MASTODON_INSTANCE`/`MASTODON_TOKEN`). LinkedIn and X remain copy-paste or intent-URL flows. The bundle carries the work-page URL, codebase URL when one is recorded, PDF link, hashtags, alt text, and 300/500/280/3000-character platform variants. Do not invent missing links or claims; if a field is null, omit it.

## Coverage expectations

- Every work has a `docs_path`. Registered versions can share a folder and media while retaining their own DOI, work page and social copy.
- Open [Publications by year](https://danielarifriedman.com/works/years/) and choose **Social media kit** beside a record. Work pages link back to that entry by first publication year. If the citation year differs, that year links to the first publication too.
- The preview loads a single bundle on demand. Copy a draft and the alt text for the images you choose. The posting guide, text and JSON links also work without JavaScript. Opening a kit never sends a post.
- Every folder has a generated cover; highlights come from extracted figures or honest page screenshots.
- A `null` codebase means no public repository is recorded in metadata, the software catalog, or the publishing-status index.
- A `no_source` edition means no local PDF and no reviewed remote primary; it is reported, not fabricated.
