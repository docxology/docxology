# PDF media plane

Status: **active split**, 2026-12-11.

The main `docxology/docxology` Pages artifact carries the catalog, HTML, metadata,
covers, search, reports, and Scholar alias PDFs. Canonical paper PDFs under
`papers/**/*.pdf` are served by the separate
[`docxology/media`](https://github.com/docxology/media) Pages site at
`https://docxology.github.io/media/`.

The canonical PDF bytes remain in the source repository for provenance and
offline validation. The source manifest records every moved PDF path, byte
count, and SHA-256 in `data/pages-artifact-manifest.json` under `media_plane`.
Generated work, paper, citation, and README links resolve through
`data/media-plane.json`. Scholar alias PDFs under `works/` remain local because
their exact route is part of the Scholar projection contract.

## Current boundary

- Main artifact: catalog and HTML, no `papers/**/*.pdf`.
- Media artifact: 250 paper PDFs (about 781 MiB).
- Media deployment source: sparse checkout of `docxology/docxology`, so the
  media repository does not duplicate PDF bytes in Git.
- Main page policy: `build_pages_artifact.py` records the omitted PDFs and emits
  the media manifest; deleted/local PDFs are not silently redirected.
- Current media URL is a GitHub Pages project URL. A custom domain is deferred.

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
4. **Deployment coupling.** Dispatch or schedule the media deployment whenever
   the main PDF set changes. Today the media workflow is manually dispatched
   and supports a `papers-updated` repository-dispatch event.
5. **Media verification.** Expand the media workflow from one sample route to a
   manifest-bound verification of all 250 PDFs, with bounded concurrency and
   explicit failure receipts.
6. **Further main-site trim.** Move `full_text*.md` (about 45 MiB) or reduce its
   duplicate presentation after rewriting its 239 linking pages. Keep a
   searchable summary or a separate text plane if full-text search is retained.
7. **Budget restoration.** Once the media split is the normal release shape,
   restore the ordinary artifact budget to 930 MiB or lower; the current
   960 MiB ceiling is no longer needed for PDF headroom.
8. **Source-storage reduction.** If repository clone size becomes the priority,
   move canonical PDF blobs to the durable media archive while retaining hashes,
   provenance, and a checked media manifest. Do not use Git LFS as a substitute
   for the Pages deployment boundary.
9. **Scholar review.** Recheck selected PDFs, alias routes, `citation_pdf_url`,
   and Scholar inclusion after the media split. Keep selected small PDFs and
   alias routes local until the evidence says otherwise.
