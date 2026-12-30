<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🛡️ CogSecSkills: Multiharness Agentic Skills for Cognitive Security

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.21513316-blue)](https://doi.org/10.5281/zenodo.21513316)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026CogSecSkillsMultiharnessAgenticSkills174.html) · [2026 Review · 02:58:44](https://www.youtube.com/watch?v=az3BW3_ymPo&t=10724s)

## Abstract

> A defensive, educational, harness-neutral library of 156 agentic tool-use skills for Cognitive Security and analytic tradecraft (Structured Analytic Techniques, source verification, deception detection, critical review), with configured structural adapters for Claude Code, Codex, and Hermes, with a registry, an AGEINT educational upstream, and machine-checkable conformance.

## Keywords

`cognitive security` · `structured analytic techniques` · `agentic AI` · `intelligence analysis` · `OSINT` · `counterintelligence` · `multiharness skills`

## Methods

- **Plan/Build/Teach architecture: registry, definitions, skills tree** — Separates a catalog registry, canonical per-skill definitions, a harness-facing skills tree, and the AGEINT educational upstream.
- **Harness-neutral skill contract over a closed set of eight tool verbs** — Each skill may use only neutral verbs (read, search, write, exec, reason, web, delegate, ask), bound per harness through adapters.
- **Deterministic rendering into Claude, Codex, and Hermes adapters** — Renders each canonical definition into a spec, skill description, workflow, and one adapter per configured harness.
- **Automated anti-boilerplate per-skill quality audit** — Requires a skill-specific quality bundle and rejects generic or reused negative controls, rubrics, evidence and privacy entries.
- **Evidence ladder: 157 scenario fixtures and per-skill worked examples** — The tagged source candidate records 157 curated scenarios across 156 skills and one authored worked example per skill.

## Key Findings

- The current registry reports 156 implemented skills across seven taxonomy groups.
- The local quality gate checks group-aware defensive boundaries and skill-specific governance entries for all 156 skills.
- The worked-example gate verifies coverage of all 156 skills. The authored examples specify expected answers.
- The author states the evidence is local conformance only and does not establish operational effectiveness, adversary coverage, user outcomes, or superiority over other libraries.
- The deterministic gates do not show that a live runtime will select the same skill, use tools correctly, or answer well in the field.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [docxology/CogSecSkills](https://github.com/docxology/CogSecSkills)
- GitHub release: [v1.10.0](https://github.com/docxology/CogSecSkills/releases/tag/v1.10.0)
- DOI: [10.5281/zenodo.21513316](https://doi.org/10.5281/zenodo.21513316)
- Zenodo record: [https://zenodo.org/records/21513316](https://zenodo.org/records/21513316)
- PDF: [CogSecSkills-v1.10.0.pdf](CogSecSkills-v1.10.0.pdf)
- PDF: [Friedman_2026_Cogsecskills_1a99a2e4.pdf](https://docxology.github.io/media/papers/2026_CogSecSkills/Friedman_2026_Cogsecskills_1a99a2e4.pdf)
- PDF SHA-256: dd5f1c86dc48bd67b850b480a9ee8a61e886a1cbc31ebe03844ac4a4dddcee26

## Citation

> Daniel Ari Friedman (2026). *CogSecSkills: Multiharness Agentic Skills for Cognitive Security*. Zenodo. DOI: 10.5281/zenodo.21513316. URL: https://doi.org/10.5281/zenodo.21513316.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
