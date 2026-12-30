# AGENTS.md — `papers/2022_SystematicLiteratureAnalysis/images/`

Extracted figures for [🧠 The Free Energy Principle & Active Inference: a Systematic Literature Analysis](../README.md) (`2022_SystematicLiteratureAnalysis`). The paper's `../full_text.md` embeds them, and the generated work and paper
pages link the folder as "Figures on GitHub" when figures exist.

- The binaries are produced from the paper's archived PDF by
  `code/orchestrators/extract_paper_texts.py`. Regenerate from that source when
  extraction needs repair; never hand-edit, recompress, or swap in a figure from
  another manuscript version.
- The folder held 11 PNG files when this guide was written (2026-11-02). Treat the directory
  listing as the current truth: this guide is not a manifest and will not be updated
  when extraction adds or removes files.
- Extracted paper-image binaries are deliberately omitted from the deployed Pages
  projection; the site links to them in the repository, and the paper's own PDF remains
  the authoritative figure source.
The paper-folder contract is in [`../../README.md`](../../README.md) and
[`../../AGENTS.md`](../../AGENTS.md).

## Preview files

The [preview manifest](../social/images/manifest.json) identifies the WebPs owned by the media builder. Preserve other files separately. Check the selected source before regenerating previews. From the repository root, run

```sh
uv run python3 code/orchestrators/build_paper_media.py --check --folder 2022_SystematicLiteratureAnalysis
```
