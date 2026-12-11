# PDF media plane

Status: **active split**, 2026-12-11.

The main `docxology/docxology` Pages artifact carries the catalog, HTML, metadata,
covers, search, reports, and Scholar alias PDFs. Canonical paper PDFs under
`papers/**/*.pdf` are served by the separate
[`docxology/media`](https://github.com/docxology/media) Pages site at
`https://docxology.github.io/media/`. Full-text media routing is implemented
behind `data/media-plane.json` but is disabled for this release: the
full-text-augmented media artifact reached 828 MiB and exceeded GitHub Pages'
deploy timeout, so current `papers/<folder>/full_text.md` files remain in the
main Pages artifact. The media workflow retains text support for a later
object-storage or split deployment.

The canonical PDF and current full-text bytes remain in the source repository
for provenance and offline validation. The source manifest records every moved
PDF and, when full-text routing is enabled, every current text path, byte
count, and SHA-256 in `data/pages-artifact-manifest.json` under
`media_plane.files` and `media_plane.text_files`. Generated work, paper,
citation, and README links resolve through `data/media-plane.json`. Scholar
alias PDFs under `works/` remain local because their exact route is part of the
Scholar projection contract.

## Current boundary

- Main artifact: catalog and HTML, no `papers/**/*.pdf`, and current
  `papers/<folder>/full_text.md` files retained because full-text routing is
  disabled for this release.
- Media artifact: 250 paper PDFs (about 781 MiB); no current text files are
  deployed while `full_text` is false.
- Media deployment source: sparse checkout of `docxology/docxology`, so the
  media repository does not duplicate PDF or current text bytes in Git.
- Main page policy: `build_pages_artifact.py` records the omitted PDFs and,
  when enabled, current text and emits both media manifests; deleted/local files
  are not silently redirected.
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
5. **Full-text media plane.** The 232-file, 828 MiB media artifact exceeded
   GitHub Pages' deploy timeout on 2026-12-11. Retry only after moving text to
   object storage or a separate bounded plane, or with a platform deployment
   path that completes within the Pages timeout. Keep `"full_text": false`
   until that deployment and all-text verification pass.
6. **Source-storage reduction.** If repository clone size becomes the priority,
   move canonical PDF blobs to the durable media archive while retaining hashes,
   provenance, and a checked media manifest. Do not use Git LFS as a substitute
   for the Pages deployment boundary.
7. **Scholar placement review.** The split does not move the pilot boundary:
   the five reviewed aliases stay local and budgeted, and any expansion needs
   an owner decision and a new dated review. After deployment, verify selected
   `citation_pdf_url` routes and deployed alias bytes; actual indexing remains
   a separate authenticated check.
