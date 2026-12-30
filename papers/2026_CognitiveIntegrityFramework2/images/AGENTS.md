# AGENTS.md — `papers/2026_CognitiveIntegrityFramework2/images/`

Extracted figures for [Cognitive Integrity Framework: Practical Applications and
Deployment Guide (Part 3: Practitioner Guidance and Cross-Domain CIF-AD-OODA
Applications)](../README.md) (`2026_CognitiveIntegrityFramework2`). The paper's
`../full_text.md` embeds all 9 of them as image links into this folder, so no captions
survive extraction and the filename is the only stable ordering. The generated work
pages carry a "Figures on GitHub" button to this folder, and the paper's own
`../index.html` links it as well.

- The binaries are produced from the paper's archived PDF
  (`cogsec_multiagent_3_practical_combined.pdf`) by
  `code/orchestrators/extract_paper_texts.py`, which writes `pageN_imgM.<ext>` for each
  embedded image it keeps and skips icon-sized ones. Regenerate from that source when
  extraction needs repair; never hand-edit, recompress, or swap in a figure from another
  manuscript version.

- The folder held 9 PNG files on 2026-11-02, the day this guide was written. Their
  filename page indices run from 1 to 87 across 8 of the PDF's pages, so 1 of the 9
  share a page with another figure. Treat the directory listing as the current truth:
  this guide is not a manifest and will not be updated when extraction adds or removes
  files. The `README.md` beside it and this guide are documentation, not
  figure assets.

- Extracted paper-image binaries are deliberately omitted from the deployed Pages
  projection; the site links to them in the repository, and the paper's own PDF remains
  the authoritative figure source.

The paper-folder contract is in [`../../README.md`](../../README.md) and
[`../../AGENTS.md`](../../AGENTS.md).

## Preview files

The [preview manifest](../social/images/manifest.json) identifies the WebPs owned by the media builder. Preserve other files separately. Check the selected source before regenerating previews. From the repository root, run

```sh
uv run python3 code/orchestrators/build_paper_media.py --check --folder 2026_CognitiveIntegrityFramework2
```
