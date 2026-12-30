<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🧠 Generative Research Teams: Active Inference Compositions for Research and Meta-Science

**Daniel Friedman, Jakub Smékal** (2023) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.8164666-blue)](https://doi.org/10.5281/zenodo.8164666)

---

[Publication page](https://danielarifriedman.com/works/Friedman2023GenerativeResearchTeamsActive057.html)

## Abstract

> The Generative Research Team (GRT) is a synthesis of human, computational, and informational entities that employs Active Inference, systems engineering, and cognitive security to explore research topics. Roles within the GRT are modular and composable, allowing for flexible resource and attention allocation. The GRT can be designed to address various areas of concern such as Research, Peer Review, Funding, Communication, Cryptography, and more, using implementations that blend human and computational capacities. Tools like Active Blockference and cadCAD, along with Cognitive Security concepts like Narrative Information Management (NIM) and Verifiable Information Ecosystem (VIE), ensure situational awareness and reliability in research trajectories. Here we provide both a worked and a sketched example of a GRT with specific roles and functions. Through collaborative environments, innovation, resilient architectures, and meta-prompting, the GRT adapts to unexpected changes. Effective communication strategies facilitate wide dissemination of research findings. The primary novel contributions here include the exploration of augmented architectures, the integration of Active Inference as a cognitive kernel into GRTs with shared intelligence, and the application of cognitive models for enhanced research processes. Additionally lists of related work and tools are provided, reflecting some of the contemporary work in this space. In the future, advanced GRT will be able to navigate uncertain landscapes and produce impactful outcomes. Today we are using GRT to study Active Inference; tomorrow we will use Active Inference to study GRT.

## Keywords

`Active Inference` · `Generative Model` · `Generative Research Team` · `Cognitive Modeling` · `Large Language Models` · `Autonomous Agents` · `Research Team` · `Open Science` · `Decentralized Science`

## Methods

- **Two-agent AutoGPT literature-review GRT (Professor Karl, RA Joe)** — A worked example built on open-source AutoGPT runs two LLM agents that forage for Active Inference literature and write a report.
- **Shared-folder file protocol for asynchronous agent coordination** — Agents communicated through text files (project description, requests.txt, research_data.txt, report.txt) in a shared folder.
- **LangChain tools with FAISS vector memory per agent** — Setup code gives each agent file read/write, CSV and webpage-QA tools (plus DuckDuckGo search for the assistant) and FAISS-backed OpenAI-embedding memory.
- **Sketched eight-role GRT for a project proposal using AEOS** — A larger GRT is sketched with roles such as Research Director, Statistical Modeler and Grant Forager, using AEOS Active/Informational Entities.
- **Active Blockference and cadCAD as implementation layer** — GRT work is hosted in Active Blockference, which combines Active Inference modeling with the cadCAD complex systems framework.

## Key Findings

- The authors found it preferable to split browsing/gathering and curation across two agents rather than one agent doing all tasks.
- In the worked example the agents executed tasks such as literature review on active inference, summarizing key points, and preparing a report; the authors note the approach is currently limited.
- Proposes that GRT roles be flexible: any role may be non-existent, singular, plural, or autonomous (e.g. DeSci DAOs).
- Cognitive security concepts (NIM, VIE) are currently integrated only via meta-prompts, with fuller implementation left to future work.
- States the primary contributions as augmented architectures, Active Inference as a cognitive kernel in GRTs, and cognitive models for research processes.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- DOI: [10.5281/zenodo.8164666](https://doi.org/10.5281/zenodo.8164666)
- Zenodo record: [https://zenodo.org/records/8164666](https://zenodo.org/records/8164666)
- PDF: [2023_GenerativeResearchTeams.pdf](https://docxology.github.io/media/papers/2023_GenerativeResearchTeams/2023_GenerativeResearchTeams.pdf)
- PDF download: [GenerativeResearchTeams_7_19_2023.pdf](https://zenodo.org/api/records/8164667/files/GenerativeResearchTeams_7_19_2023.pdf/content)
- PDF SHA-256: [See Zenodo record](https://zenodo.org/records/8164666)

## Citation

> Daniel Friedman, Jakub Smékal (2023). *Generative Research Teams: Active Inference Compositions for Research and Meta-Science*. Zenodo. DOI: 10.5281/zenodo.8164666. URL: https://doi.org/10.5281/zenodo.8164666.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
