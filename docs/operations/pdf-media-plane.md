# PDF media plane

Updated December 16, 2026.

The [main site](https://danielarifriedman.com/) serves the catalog, current
full text, new local PDF editions and Scholar aliases. The separate
[media site](https://docxology.github.io/media/) preserves the PDF paths
reserved in `data/media-plane.json`, even after another edition becomes
current. Other historical PDFs and older text extractions remain available
in Git. A versioned Zenodo primary retains its independent download link.

## Checking PDF routes

Run `uv run python3 code/orchestrators/sync_paper_editions.py` after intake.
Inspect missing or mismatched sources before using `--apply`, which can
download missing files. Stage the verified registry and dated audit,
regenerate the site and run the read-only `--check` before deployment.

Keep the reserved filename and bytes when a new deposit reuses the same
name. Save the new local copy under a versioned filename, declare it as
`primary_pdf` and retain the deposit's original filename in
`remote_primary_pdf`. For example, FourCast 0.6.0 keeps its original
`FourCast.pdf` media URL. The main site serves `FourCast-0.7.0.pdf`.
A verified current copy must match the declared length and SHA-256.

## Deployment and size checks

1. Check `data/pages-artifact-manifest.json`. Its `media_plane.files` lists
   the reserved paths, sizes and hashes. With `full_text` false,
   `media_plane.text_files` is empty. The main artifact includes current
   `full_text.md` files. Historical text variants remain in Git.
2. Check both artifacts. The main site warns at 890 MiB and stops at
   930 MiB. The source manifest caps media payloads at 957,000,000 bytes
   to leave room for the media index and old text links. The complete
   media artifact must also fit in 930 MiB.
3. Deploy and verify the main site first. Dispatch the
   [media workflow](https://github.com/docxology/media/actions/workflows/pages.yml)
   with the exact deployed source commit as `source_ref`. Its sparse
   checkout verifies the live canonical text against that revision before
   replacing a legacy route. The [compatibility list](https://github.com/docxology/media/blob/main/legacy-text.json)
   stays fixed. Text up to 256 KiB is mirrored. Longer texts get a Markdown
   link with the original length and digest. New texts use the main site.
4. Check the media verification receipt against the source commit, declared
   routes and byte budget. A missing reserved file or a mismatched live text
   blocks an update. The scheduled job runs daily at 05:17 UTC.

## Scholar aliases

The five reviewed `works/<sha256>.pdf` aliases stay in the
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
   equivalent immutable object store before growth approaches the hosting limit. Keep the same path layout and manifest hashes.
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
6. **Scholar placement review.** The five reviewed aliases stay local and budgeted, and any expansion needs
   an owner decision and a new dated review. After deployment, verify selected
   `citation_pdf_url` routes and deployed alias bytes; actual indexing remains
   a separate authenticated check.
