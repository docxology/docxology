<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Introduction to Biology: A Generative Approach

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.20286477-blue)](https://doi.org/10.5281/zenodo.20286477)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026IntroductionBiologyGenerativeApproach117.html) · [2026 Review · 02:01:46](https://www.youtube.com/watch?v=az3BW3_ymPo&t=7306s)

## Abstract

> Introduction to Biology: A Generative Approach is an open biology textbook with forty-four chapters, ranging from systems science and chemical foundations through cells, metabolism, genetics, microbiology, physiology, evolution, and ecology. Organized as Unit 0 plus Units I–X, the text presents biology as an evidence-grounded discipline in which mechanisms, measurements, and simple models are developed together, so readers can move between narrative explanation and the quantitative constraints that shape biological claims. Five recurring themes—evolution, information, structure and function, systems and emergence, and the cell—provide orientation across scales and align with mainstream undergraduate biology competencies; Unit 0 adds an optional systems, historical, and philosophical lens without replacing the traditional molecular-to-ecological sequence.
>
> Where the curriculum is quantitative, corresponding computations live in tested code modules organized by domain (biochemistry, cell biology, genetics, physiology, ecology, evolution, microbiology, botany, and neuroscience), and many figures and process diagrams are generated programmatically rather than supplied as static artwork alone. The edition pairs each chapter with a paper-based laboratory activity and a question bank that progresses from recall to synthesis; model answers are visible in this instructor build. Primary literature is cited inline, glossary and curriculum-mapping appendices support course design, and the manuscript is maintained as a reproducible open-science artifact (source at https://github.com/docxology/biology_textbook ; archived at DOI 10.5281/zenodo.20286478). Text is released under Creative Commons Attribution 4.0; accompanying source code under Apache-2.0.

## Keywords

`Biology`

## Methods

- **Generation from version-controlled Markdown, tested Python, and Mermaid** — The open textbook is built from Markdown manuscript sources, tested Python modules, programmatically generated figures and rendered Mermaid diagrams.
- **Python modules for models such as Michaelis-Menten and Hodgkin-Huxley** — Each quantitative model introduced in a chapter exists as a working module in the codebase, used to generate figures.
- **Manifest-driven organization from manuscript/config.yaml** — Navigation, scope tables and appendix ordering are generated from a single config.yaml manifest so they stay aligned with the rendered table of contents.
- **Five Big Ideas mapped to AAAS Vision and Change core concepts** — The book organizes recurring themes as Five Big Ideas aligned pedagogically to the Vision and Change report's five core concepts.

## Key Findings

- The book covers introductory biology in a systems unit plus Units I-X with 44 core chapters, plus optional laboratories and question banks.
- Each chapter is followed by a companion lab and a 30-item question bank in the same canonical order.
- The author positions active inference and the free energy principle as optional graduate-depth lenses, not part of the introductory canon.
- The text includes a master glossary of 225 terms with etymology and chapter cross-references, and is released under CC BY 4.0.
- The stated pedagogical philosophy is to understand biology by computing biology.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [docxology/biology_textbook](https://github.com/docxology/biology_textbook)
- GitHub release: [v1.0.0](https://github.com/docxology/biology_textbook/releases/tag/v1.0.0)
- DOI: [10.5281/zenodo.20286477](https://doi.org/10.5281/zenodo.20286477)
- Artifact DOI: [10.5281/zenodo.20286478](https://doi.org/10.5281/zenodo.20286478)
- Zenodo record: [https://zenodo.org/records/20286478](https://zenodo.org/records/20286478)
- PDF: [biology_textbook_v1_05-26-2026-compressed.pdf](https://docxology.github.io/media/papers/2026_BiologyTextbook/biology_textbook_v1_05-26-2026-compressed.pdf)
- PDF SHA-256: [See Zenodo record](https://zenodo.org/records/20286478)

## Citation

> Daniel Ari Friedman (2026). *Introduction to Biology: A Generative Approach*. Zenodo. DOI: 10.5281/zenodo.20286477. URL: https://doi.org/10.5281/zenodo.20286477.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
