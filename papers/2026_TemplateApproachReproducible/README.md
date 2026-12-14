<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 A template/ approach to Reproducible Generative Research

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.20419007-blue)](https://doi.org/10.5281/zenodo.20419007)

---

## Abstract

> The reproducibility problem in computational research is partly structural: research artifacts are often distributed across editors, notebooks, scripts, and manual publication steps without a shared mechanism that keeps code, data, and manuscript synchronized. Existing tools address important parts of this lifecycle: workflow managers orchestrate computation, literate-programming systems render documents, and data-versioning tools track artifacts. template/ combines those concerns with test and provenance gates by applying Infrastructure as Code to the research lifecycle. Its Two-Layer Architecture separates 31 infrastructure subdirectories (28 importable Python packages, ~1393 modules, validated by ~13,198 tests) from self-contained project workspaces. A YAML-declared pipeline (17 stages; 10 in a default full run) coordinates environment checks, test execution, analysis, Pandoc/XeLaTeX rendering, SHA-256 hashing with optional steganographic watermarking, structural validation, and optional LLM review. The declared quality floors—90% for project source and 60% for infrastructure source—are injected from executable configuration rather than copied into the manuscript. Documentation Duality equips repository directories with human-facing README.md and agent-facing AGENTS.md files; skill-enabled infrastructure packages additionally expose structured SKILL.md descriptors so agents can discover supported capabilities from versioned interfaces.
>
> The generated public exemplar roster (templates/template_active_inference, templates/template_advanced_literature_review, templates/template_autopoiesis, templates/template_autoresearch_project, templates/template_autoscientists, templates/template_code_project, templates/template_data_descriptor, templates/template_eda_notebook, templates/template_experiment_tree, templates/template_formal, templates/template_gold_refinement, templates/template_literature_meta_analysis, templates/template_madlib, templates/template_methods_paper, templates/template_newspaper, templates/template_pitch_deck, templates/template_pools_rules_tools, templates/template_prose_project, templates/template_redacted_report, templates/template_registered_report, templates/template_search_project, templates/template_sia, templates/template_storybook, templates/template_template, templates/template_textbook) supplies heterogeneous control-positive layouts, including optimization (template_code_project, 260 discovered tests), prose (template_prose_project, 165 discovered tests), and AutoResearch readiness (template_autoresearch_project, 313 discovered tests). Each declares the same 90% project-source floor and consumes the shared pipeline without project-to-project imports. This manuscript adds a reflexive artifact: template_template (155 discovered tests) follows the same analysis and render path while injecting repository counters and figures from live introspection. The result is a self-documenting build whose quantitative repository claims are generated artifacts, whose manuscript claims are checked against an evidence registry, and whose output can be validated and optionally watermarked. A versioned comparative matrix situates template/ against peer tools across the capabilities reported in the Results section. Code is released under the Apache License 2.0 at github.com/docxology/template; the work remains open-ended.

## Keywords

`reproducible research` · `infrastructure-as-code` · `steganography` · `cryptographic provenance` · `LaTeX rendering` · `modular infrastructure` · `publication integrity` · `zero-mock testing` · `thin orchestrator` · `two-layer architecture` · `FAIR4RS` · `research software engineering`

## Methods

- **Two-Layer Architecture separating shared infrastructure from project workspaces** — Describes a repository design where N independent research projects share infrastructure packages without coupling to each other.
- **YAML-declared 12-stage build DAG from tests through Pandoc/XeLaTeX rendering** — Specifies the pipeline in pipeline.yaml; default full runs use 10 stages and --core-only runs 8.
- **Zero-Mock testing policy with 90% project and 60% infrastructure coverage gates** — Tests use real filesystem operations and subprocess calls rather than mocks, with coverage thresholds enforced by the pipeline.
- **Feature comparison against nine peer tools across fourteen dimensions** — Compares template/ with workflow managers, literate-programming systems, DVC, Overleaf and OpenAI Prism on enforcement features.
- **Multi-project pipeline runs measuring coverage, timing, integrity and watermarking** — Exemplar projects were run through the core pipeline on an Apple Silicon workstation, recording tests passed, durations and steganography timings.

## Key Findings

- Reports 100% pipeline completion for the sampled multi-project runs, with timings described as illustrative.
- The manuscript was itself produced by the pipeline it describes, with metrics injected from repository introspection.
- The comparative analysis positions template/ as integrating fourteen distinctive enforcement capabilities in one repository.
- States that the provenance layer offers SHA-256 tamper detection but not cryptographic non-repudiation, since it lacks private-key signatures.
- Acknowledges the pipeline is single-machine, without native distributed execution, where Snakemake, Nextflow and CWL are superior.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [docxology/template_template](https://github.com/docxology/template_template)
- GitHub release: [v2.0.0](https://github.com/docxology/template_template/releases/tag/v2.0.0)
- DOI: [10.5281/zenodo.20419007](https://doi.org/10.5281/zenodo.20419007)
- Zenodo record: [https://zenodo.org/records/20419007](https://zenodo.org/records/20419007)
- Historical local PDF: [Friedman_2026_Template_535bd809.pdf](https://docxology.github.io/media/papers/2026_TemplateApproachReproducible/Friedman_2026_Template_535bd809.pdf)
- Historical local PDF: [Friedman_2026_Template_57199c03.pdf](https://docxology.github.io/media/papers/2026_TemplateApproachReproducible/Friedman_2026_Template_57199c03.pdf)
- Historical local PDF: [Friedman_2026_Template_b9bc5cf3.pdf](https://docxology.github.io/media/papers/2026_TemplateApproachReproducible/Friedman_2026_Template_b9bc5cf3.pdf)
- Current PDF (Zenodo, version 2.0.0): [Friedman_2026_Template_ca30ec30.pdf](https://zenodo.org/api/records/24987671/files/Friedman_2026_Template_ca30ec30.pdf/content)
- Local PDFs remain preserved historical archives.
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: ca30ec301ff7026bde57f88b384f7483774520e092039cf83208b360113eebe0

## Citation

> Daniel Ari Friedman (2026). *A template/ approach to Reproducible Generative Research*. Zenodo. DOI: 10.5281/zenodo.20419007. URL: https://doi.org/10.5281/zenodo.20419007.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Generated from `metadata.json`; edit the metadata source, then run `regenerate_docs.py --apply`._
