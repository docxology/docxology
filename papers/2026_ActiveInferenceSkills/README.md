<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Active Inference Skills

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25216383-blue)](https://doi.org/10.5281/zenodo.25216383)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026ActiveInferenceSkills263.html) · [2026 Review · 01:18:28](https://www.youtube.com/watch?v=az3BW3_ymPo&t=4708s)

## Abstract

> How can someone tell whether a model was parsed correctly, whether two inference engines agree, or whether a result can be reproduced? The paper organizes these questions into reusable skills with declared prerequisites. It shows how a reader can select a task, recover its inputs, run a comparison, and trace a claim to its supporting observation. Version 0.4.0 includes 43 skills, 56 reference modules, and 113 task profiles. The author reports that all 38 retained checks met their stated criteria. Those checks cover 31 skills and describe behavior under particular conditions. Evaluating whether the library improves learning or task completion would require separate studies.

## Keywords

`active inference` · `agent skills` · `scientific reproducibility` · `model audit`

## Methods

- **Skill selection and prerequisites** — The finder ranks task descriptions and aliases against a query. Exporting a skill also includes its prerequisites, such as validating a model before comparing inference engines.
- **Replaying a recorded check** — A reviewer recovers a specific input and source revision, checks the input digest, and compares the output and a control against the original criterion.
- **Comparing success rates** — A worked example compares equal weights per maze with equal weights per trial, then repeats the calculation with equal trial counts.

## Key Findings

- The four packs contain 43 skills and 56 reference modules.
- The author reports that all 38 retained checks passed their stated criteria. Those checks covered 31 of the 43 skills.
- In the maze example, averaging by maze gives a success rate of 65%. Pooling the individual trials gives 75% because some mazes contributed more trials.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [ActiveInferenceInstitute/aii-active-inference-skills](https://github.com/ActiveInferenceInstitute/aii-active-inference-skills)
- DOI: [10.5281/zenodo.25216383](https://doi.org/10.5281/zenodo.25216383)
- Artifact DOI: [10.5281/zenodo.25216384](https://doi.org/10.5281/zenodo.25216384)
- Zenodo record: [https://zenodo.org/records/25216384](https://zenodo.org/records/25216384)
- Verified local copy of the current edition: [active-inference-skills.pdf](https://docxology.github.io/media/papers/2026_ActiveInferenceSkills/active-inference-skills.pdf)
- Current PDF (Zenodo, version 0.4.0): [active-inference-skills.pdf](https://zenodo.org/api/records/25216384/files/active-inference-skills.pdf/content)
- Extracted text retains its own source provenance; a matching filename does not establish edition identity.
- PDF SHA-256: ff5a0977349537a26e6d11d3b97605b1b4b1171d96c5196250cbe8bc3fed8600

## Citation

> Daniel Ari Friedman (2026). *Active Inference Skills*. Zenodo. DOI: 10.5281/zenodo.25216383. URL: https://doi.org/10.5281/zenodo.25216383.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
