# PDF media plane

Status: **active split**, 2026-12-11.

The main `docxology/docxology` Pages artifact carries the catalog, HTML, metadata,
covers, search, reports, and Scholar alias PDFs. Reviewed current paper PDFs
from `data/paper-editions.json` are served by the separate
[`docxology/media`](https://github.com/docxology/media) Pages site at
`https://docxology.github.io/media/`. Full-text media routing is active for
current `papers/<folder>/full_text.md` files. Historical PDF editions,
superseded versions, and historical full-text variants remain in Git source
custody but are not deployed.

The canonical PDF and current full-text bytes remain in the source repository
for provenance and offline validation. The source manifest records every moved
PDF and current text path, byte count, and SHA-256 in
`data/pages-artifact-manifest.json` under `media_plane.files` and
`media_plane.text_files`. Generated work, paper, citation, and README links
resolve through `data/media-plane.json`. Scholar alias PDFs under `works/`
remain local because their exact route is part of the Scholar projection
contract.

## Checking PDF routes

Run `uv run python3 code/orchestrators/sync_paper_editions.py` to review
local editions after intake. Inspect any missing or mismatched sources before
using `--apply`, which can download missing files. Stage the verified registry
and dated audit, then regenerate the site. Standard validation runs the
read-only `--check` to catch a stale selection before deployment.

The page generators and media manifest read the same registry. Current local
PDFs use the media site. Links to other archived PDFs use their encoded paths
in the public GitHub repository. A versioned Zenodo primary retains its
independent citation and download links.

## Current boundary

- Main artifact: catalog and HTML, no `papers/**/*.pdf`, and no current
  `papers/<folder>/full_text.md` while full-text routing is enabled.
- Media artifact: reviewed current paper PDFs plus current
  `papers/<folder>/full_text.md` files. Historical editions and superseded
  PDFs stay in Git only.
- Media deployment source: sparse checkout of `docxology/docxology`, so the
  media repository does not duplicate PDF or current text bytes in Git.
- Main page policy: `build_pages_artifact.py` records the omitted PDFs and
  current text and emits both media manifests; deleted/local files are not
  silently redirected.
- Full-text boundary: `data/media-plane.json` must declare both a valid
  `base_url` and `"full_text": true` before a current `full_text.md` leaves the
  main artifact. Without that working URL it stays in the Pages projection.
  Only the exact current `full_text.md` filename is routed. Historical
  `full_text_before_*`, `full_text_r2052`, `full_text_r2061`, and
  `full_text_v0.1` variants remain omitted beside their current text under the
  existing rule and use the GitHub raw fallback; they are never routed to the
  media plane.
- Current media URL is a GitHub Pages project URL. A custom domain is deferred.
- Main artifact budget: 930 MiB CI/release ceiling with an 890 MiB review
  warning and a separate 1 GiB configured outer bound.
- Scholar placement: the five reviewed `works/<sha256>.pdf` aliases stay in the
  main artifact beside their `works/<citation_key>.html` pages, because the
  media origin and directory differ from the abstract page. They reserve
  4,471,163 of the 5,242,880-byte (5 MiB) aggregate allowance, with 771,717
  bytes headroom; each document is at most 5,000,000 bytes. Adding, enlarging,
  or reassigning a reservation is an owner decision, and served-byte identity
  is not indexing evidence. See the
  [Scholar inclusion contract](../seo/scholar-inclusion.md) and the
  [2026-11-05 placement review](../../reports/scholar_pdf_placement_review_2026-11-05.md).

## Deferred improvements

1. **Custom media domain.** Put `media.danielarifriedman.com` in front of the
   media plane with a CNAME and certificate. Change only
   `data/media-plane.json` and regenerate links.
2. **Durable object storage.** Move the media plane to Cloudflare R2 or an
   equivalent immutable object store before growth approaches GitHub Pages'
   1 GiB cap and bandwidth limit. Keep the same path layout and manifest hashes.
3. **Canonical deposit pass.** Prefer Zenodo/Internet Archive URLs for PDFs with
   DOI-bearing records; use the media plane for the remainder. This improves
   preservation and citation behavior but requires per-work rights review.
4. **Deployment coupling.** The media workflow now runs daily at 05:17 UTC,
   supports manual dispatch and a `papers-updated` repository-dispatch event,
   and deploys the current manifest. The main repository has no immediate
   cross-repository sender yet; the daily schedule bounds propagation delay
   when an owner does not dispatch the event directly.
5. **Source-storage reduction.** If repository clone size becomes the priority,
   move canonical PDF blobs to the durable media archive while retaining hashes,
   provenance, and a checked media manifest. Do not use Git LFS as a substitute
   for the Pages deployment boundary.
6. **Scholar placement review.** The split does not move the pilot boundary:
   the five reviewed aliases stay local and budgeted, and any expansion needs
   an owner decision and a new dated review. After deployment, verify selected
   `citation_pdf_url` routes and deployed alias bytes; actual indexing remains
   a separate authenticated check.
