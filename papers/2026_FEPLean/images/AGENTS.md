# AGENTS.md — `papers/2026_FEPLean/images/`

Retained figure archive for [Towards Lean 4 Formalization of the Free Energy Principle: AI-Driven Theorem Sketching and Verification for Active Inference and Bayesian Mechanics](../README.md).

- These 11 PNG files belong to the preserved
  [historical extraction](../full_text_before_2026-11-06.md) from
  [fep_lean_v1_04-24-2026.pdf](../fep_lean_v1_04-24-2026.pdf).
  [source_evidence.json](../source_evidence.json) binds that extraction and its
  named PDF to their measured SHA-256 values and records the retained image hashes.
  The extraction header supplies the historical PDF association; no version-record
  identity is inferred from a filename or file size.

- As reviewed on 2026-11-06, the selected edition is version `2.1.0`,
  Zenodo record `23607007`. Its [current extracted text](../full_text.md)
  was produced without new image extraction. The selected PDF is the existing local `FEP_Formal-2.1.0.pdf` declared by `primary_pdf`;
  consult [metadata.json](../metadata.json) and the source evidence for selection.
  Do not select a source by the largest-PDF heuristic or present these older images
  as figures extracted from the current edition.

- Preserve the existing image binaries and their `pageN_imgM` filenames. Those page
  indices refer to the historical source, not necessarily the selected current PDF.
  A future extraction requires a separate source-bound review; do not overwrite,
  recompress or substitute an image from another edition. This guide and the
  gallery README are documentation, not figure assets.

- Extracted paper-image binaries remain omitted from the deployed Pages projection;
  work pages link to their repository archive. Consult the selected PDF for its
  current figures. Retention and hash checks do not establish caption accuracy,
  visual fidelity or scientific validity.

- This is a curated source guide, outside the generated paper-document manifest.
  Update its edition references when reviewed metadata changes. The repository-wide
  check is `uv run python3 code/orchestrators/validate_repo.py`; link and provenance
  checks are separate from human image review or a new extraction run.

The paper-folder contract is in [../../README.md](../../README.md) and
[../../AGENTS.md](../../AGENTS.md).

## Preview files

The [preview manifest](../social/images/manifest.json) identifies the WebPs owned by the media builder. Preserve other files separately. Check the selected source before regenerating previews. From the repository root, run

```sh
uv run python3 code/orchestrators/build_paper_media.py --check --folder 2026_FEPLean
```
