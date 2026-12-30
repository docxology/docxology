# AGENTS.md — `papers/2026_ActiveInferenceMulti/images/`

Extracted figures for [Active Inference Multi-Track Exemplar](../README.md)
(`2026_ActiveInferenceMulti`). The paper's `../full_text.md` embeds them, and the
generated work and paper pages link the folder as "Figures on GitHub" when figures
exist.

- The binaries are produced from the paper's archived PDFs in `../` by
  `code/orchestrators/extract_paper_texts.py`, which writes each file as
  `pageN_imgM.ext` from the PDF page and image position it came from. The folder holds 3
  candidate PDFs (`Friedman_2026_Active_158b2fe2.pdf`,
  `Friedman_2026_Active_713452dd.pdf`, `Friedman_2026_Active_f191b48f.pdf`) and nothing
  records which of them an individual figure came from. Regenerate from the same source
  PDF when extraction needs repair; never hand-edit, recompress, or swap in a figure
  from another manuscript version.
- The folder held 34 PNG images on 2026-11-02, named for PDF pages 1 through 62. Treat
  the directory listing as the current truth: this guide is not a manifest and will not
  be updated when extraction adds or removes files.
- Extracted paper-image binaries are deliberately omitted from the deployed Pages
  projection; the site links to them in the repository, and the paper's own PDF remains
  the authoritative figure source.
The paper-folder contract is in [`../../README.md`](../../README.md) and
[`../../AGENTS.md`](../../AGENTS.md).

## Preview files

The [preview manifest](../social/images/manifest.json) identifies the WebPs owned by the media builder. Preserve other files separately. Check the selected source before regenerating previews. From the repository root, run

```sh
uv run python3 code/orchestrators/build_paper_media.py --check --folder 2026_ActiveInferenceMulti
```
