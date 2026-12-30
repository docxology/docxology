# Manuscript - docxology

This directory contains a source-backed technical draft for:

**docxology: Research, Software, and Citation Index**

A public profile repository indexing bibliography, software, generated GitHub inventory, and research documentation across entomology, active inference, cognitive security, and art/synergetics. The draft describes this repository system. Retained local publication sources and per-work evidence remain under [`papers/`](../../papers/); selected versioned editions may be hosted externally. Draft 0.7.0 adds explicit intake, custody, failure-control and evaluation methods. The [evidence map](04_artifacts_and_evidence.md) states the claim supported by each check.

Read [`MANUSCRIPT_STATUS.md`](MANUSCRIPT_STATUS.md) for the evidence and rendering boundary. The architecture and configuration map is in [`development.md`](../operations/development.md).

## File Inventory

- `config.yaml`
- `preamble.md`
- `references.bib`
- `00_abstract.md`
- `01_introduction.md`
- `02_system_context.md`
- `03_methods.md`
- `04_artifacts_and_evidence.md`
- `05_reproducibility.md`
- `06_limitations_and_next_steps.md`
- `S01_source_surface.md`
- `98_symbols_glossary.md`
- `99_references.md`
- `AGENTS.md`
- `README.md`
- `SYNTAX.md`
- `MANUSCRIPT_STATUS.md`

## Source Surfaces

| Surface | Role |
|---|---|
| [`pages/`](../../pages/) | Curated bibliography, software catalog, profile, and discovery documentation |
| [`papers/`](../../papers/) | Retained local documents, edition-specific source evidence, available extracted text, and per-paper documentation |
| [`code/`](../../code/) | Executable generation, validation, intake, and browser tests |
| [`reports/`](../../reports/) | Dated source observations and scoped QA evidence |
| [`resume/`](../../resume/) | Structured CV authority and generated exports |
| [`works/`](../../works/) | Generated permanent work landing pages |
| [`data/`](../../data/) | Identity reservations, cached observations, structured exports, and release controls |

## Build the PDF and HTML reader

Use Python 3.15 in the source checkout with the repository's locked
`pdf-extraction` extra to stage the existing cover and four diagrams. Set `TEMPLATE_ROOT` to
a clean [Template checkout at `87704feae0a4490ef7dad9c931d268e8c30273c2`](https://github.com/docxology/template/tree/87704feae0a4490ef7dad9c931d268e8c30273c2)
with its separate locked environment, Pandoc, pandoc-crossref, and XeLaTeX. From the
repository root, run the following.

```sh
uv sync --locked --extra pdf-extraction
project="$TEMPLATE_ROOT/projects/working/docxology"
git worktree add --detach "$project" HEAD
uv run --no-sync python "$project/code/tools/stage_manuscript_reader.py"
cd "$TEMPLATE_ROOT"
uv run --no-sync python scripts/pipeline/stage_03_render.py --project working/docxology
uv run --no-sync python scripts/pipeline/stage_04_validate.py --project working/docxology
```

For a sparse worktree, include the manuscript, staging script, and
`code/src/` Python modules. The script uses indexed paths to bind source links
to the checked-out revision and writes to a new `output/` tree. The reader
build includes all numbered sections, the supplement, citations, and the
existing explanatory diagrams. The PDF and HTML are under `output/pdf/` and
`output/web/`, and Stage 04 writes its checks under `output/reports/`.
This PDF/HTML workflow is separate from the repository's four-format native
renderer and its historical receipts below.

## Verification

From this repository root:

```bash
uv run python3 code/orchestrators/validate_manuscript.py
uv run python3 code/orchestrators/validate_manuscript.py --json
```

The read-only validator checks root-relative configuration, section labels, citation-key resolution, unresolved tokens, cross-references, and local references, including reference-style links/images. It checks bounded BibTeX entry delimiters and key inventory, rejecting unclosed entries, stray text, duplicate keys, and unresolved citations. It rejects duplicate YAML keys and non-boolean gate/render settings. It does not validate complete BibTeX field grammar, citation style, TeX rendering, external sources, or publication readiness. `--root PATH` supports disposable repository fixtures; JSON goes to stdout without creating a receipt.

The PDF uses the native `PDFRenderer.render_combined` API from the committed
docxology/template revision pinned in `config.yaml`. All formats use
[Pandoc 3.14](https://github.com/jgm/pandoc/releases/tag/3.14) and
[pandoc-crossref v0.3.26b](https://github.com/lierdakil/pandoc-crossref/releases/tag/v0.3.26b).
That crossref release reports version 0.3.26 and was built with Pandoc 3.14.
The native PDF also requires XeTeX 3.141592653-2.6-0.999998 and BibTeX 0.99e,
available in the [TeX Live 2026 binaries](https://github.com/TeX-Live/texlive-source/releases/tag/svn78399).
Provide a local template Git repository containing that commit and a qualified
Python interpreter with its dependencies. The command exports committed source
and does not import or modify the template working tree or install packages.

```bash
uv run python3 code/orchestrators/render_manuscript.py \
  --template-root /path/to/template \
  --template-python /path/to/template-environment/bin/python \
  --output-dir /path/to/new-review --json
```

The external parent must exist without symlink ancestors; existing review
directories are never overwritten. The renderer validates structure, freezes
source bytes, rejects raw body markup and undeclared images, binds repository
links to HEAD, and parses the bibliography with Pandoc. A declared deterministic
vector producer writes the native cover under staged `docs/output/figures/`.
The cover illustrates source authority, shared policy, generated views, and
release evidence without asserting quantitative results. The reviewed
`preamble.md` is an executed, hash-bound PDF input.

The native worker runs with isolated Python imports, an environment allowlist,
and a bounded process group lifetime. Trusted template code and TeX still
execute; these controls are not a network or OS sandbox. Required tools and
unresolved bibliography/reference diagnostics fail closed. The receipt binds
template source/dependency metadata, the actual external runtime, staged
transformations, source/tool/cover/output hashes, and pending human/editorial
review. The additive `production_source` field conservatively inventories every
Python file below `code/src/` and `code/orchestrators/`, including transitive
policy readers and uncommitted source. It records relative names, exact UTF-8
byte hashes, total bytes, and a deterministic inventory digest; it rechecks both
membership and bytes before publishing outputs. Missing source directories,
links, invalid UTF-8, and exceeded file/entry/byte bounds fail closed. Direct
manuscript inputs remain in `source_sha256`. This is a working source content
snapshot, not a runtime execution trace or proof that HEAD contains every
working source byte. Run from a fresh process; retain separate clean-commit,
toolchain, native-template and review evidence for release claims.
The declared body-diagram registry is integrated; arbitrary images and Mermaid require a separate reviewed producer.

HTML, EPUB3, and PowerPoint retain the Pandoc/citeproc renderer. All four formats
are manual review artifacts, excluded from normal site regeneration. PowerPoint
is an unabridged paginated review deck: cross-references and citations resolve
before a presentation-only layout packs coherent prose and list items within
subsections, with bounded figures, captions and simple table segments. Sentence
boundaries are preferred; otherwise tiny continuations are rebalanced without
dropping or summarizing any inline content. Short figure labels fit beside the images; full captions
follow on separate slides. Container anchors retain the subsection target and
remap equivalent internal links to its slide, so bibliography entries and images
reach the PPTX writer. Tables
support at most three columns, unspanned cells and no body headers or footers;
oversized indivisible text, code or unsupported blocks fail explicitly. The
indivisible-inline, table and code text bound remains 450 characters. Prose
uses a separate 600-character ceiling and a conservative nine-line envelope
at 60 characters per estimated line (narrower for lists), including gaps
between display blocks. Images, full captions, code and table segments keep
their dedicated slides. Bullet bodies reserve a 0.5-inch right inset inside
the existing placeholder to prevent measured linked/bold text wrapping beyond
its edge; OOXML text, relationships, media and non-bullet geometry are preserved.
These are input bounds for the pinned 16:9 layout,
not a guarantee of identical typography across viewers; inspect actual layout
in each requested presentation viewer. The render receipt records every bound. Native integration also checks all registered
figure embeds and the rendered bibliography entry.

Manuscript text and original figures use CC BY 4.0; archived papers, software, artwork, and
linked third-party material retain their own rights.

Run the real integration explicitly with the same template inputs:

```bash
DOCXOLOGY_TEMPLATE_ROOT=/path/to/template \
DOCXOLOGY_TEMPLATE_PYTHON=/path/to/template-environment/bin/python \
  uv run --all-extras python3 -m pytest code/tests -q -m manuscript_render
```

The default complete pytest collection includes this integration and fails if
its explicit inputs are missing. The core and browser site CI commands
explicitly deselect `manuscript_render`; they do not certify native rendering.
Successful rendering and assistant
layout inspection do not establish scientific validity, human approval, or
publication readiness. Inspect each requested format before external release.


## Body diagrams

The declared `repository-method-diagrams-v1` producer renders four explanatory
diagrams: architecture, progressive loading, evidence boundaries, and the release
path. The registry in `code/src/manuscript_figures.py` is the sole authority for
their virtual `../output/figures/*.png` source targets. Structural validation
recognizes only that exact registry/configuration; it does not claim asset creation.
Explicit rendering creates vector PDFs and offline PNG companions outside the
checkout. The native PDF uses vectors; HTML, EPUB and slides use PNG companions.
The receipt binds producer code, runtime versions and every asset hash. Unknown,
remote or arbitrary image inputs remain unsupported. Install the `pdf-extraction`
extra for the PNG rasterizer. These diagrams explain implementation contracts and
are not measurements or scientific results.

Linked list items keep complete sentences in continuation paragraphs, with short emphasized labels retained beside their opening sentence. Paragraph gaps and every indentation level are counted before packing. The generated nonbullet continuations inherit the active bullet's font level while retaining their explicit margins and nonbullet style. The original prose, inline objects, list identity and ordered starting value remain unchanged.

Actual viewer inspection also uses `slide_word_overlaps()` on extracted word rectangles: more than 40% overlap of the smaller word box is a review failure. The helper refuses malformed, nonfinite, nonpositive or unbounded geometry; isolated symbols and one-character words are outside its scope. This supplements body bounds and visual reading, and does not certify universal typography or other viewers. The retained slide 125 counterexample showed substantial word overlap inside an otherwise valid body box.

[Figure sources](figures/README.md) and [publication media](../../papers/README.md) serve different stages. Trace claims to manuscript sources when reviewing diagrams or summaries.
