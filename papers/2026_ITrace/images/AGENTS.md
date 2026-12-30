# Archived figure assets

Follow the repository's root instructions. These tracked public image files
belong to the older iTrace v0.4.1 manuscript, as recorded in PROVENANCE.json.

- Preserve original image bytes and inbound URLs.
- Keep their archival source explicit in the parent paper's curated metadata.
- Do not overwrite them with figures from a newer manuscript; use a separately
  identified versioned asset set with its own source provenance.
- Review and commit authorized metadata/guide changes on a work branch using
  the repository's payload/control-tail validation sequence.

## Preview files

The [preview manifest](../social/images/manifest.json) identifies the WebPs owned by the media builder. Preserve other files separately. Check the selected source before regenerating previews. From the repository root, run

```sh
uv run python3 code/orchestrators/build_paper_media.py --check --folder 2026_ITrace
```
