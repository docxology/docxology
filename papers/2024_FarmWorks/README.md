<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 🛡️ FarmWorks: Decentralized AI Agents for Personalized Solutions

**Vladimir Baulin, Alex Vyatkin, Avel GUÉNIN—CARLUT, Daniel Friedman, John Bolt, Stefan Falkenstein, Parishrut Jassal, Celio Trois, Jonathan Minchin** (2024) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.13754585-blue)](https://doi.org/10.5281/zenodo.13754585)

---

[Publication page](https://danielarifriedman.com/works/Friedman2024FarmWorksDecentralizedAIAgents035.html)

## Abstract

> Project description submitted as part of application to Future of Life Institute - How to mitigate AI-driven power concentration Climate change intensifies agricultural challenges, requiring more and more advanced technological solutions. Small farmers increasingly rely on technical assistance, which is becoming centralized, dominated by large agricultural corporations and governments imposing sophisticated pre-designated solutions. As AI proliferates within these centralized solutions, diseases mitigation methods, climate credits, government subsidies, and regulations risk monopolizing farmers' activities. This tendency, amplified by AI development, threatens to undermine farmers' autonomy and limit their ability to make independent decisions, converting them into consumers of centralized technological solutions. We propose to develop FarmWorks — a platform for human-AI interaction in agriculture that enables personalized, farm-scale solutions while resisting power concentration associated with centralized AI systems. FarmWorks addresses the above challenges by providing an open source decentralized AI-powered agricultural platform that empowers individual farmers with cutting-edge technology while preserving their autonomy and promoting sustainable practices. By integrating real-time data collection, edge computing, and Active Inference models, FarmWorks enables farmers to make informed decisions tailored to their specific contexts (for example, integrating humidity data and epidemiological models to assist farmers with remediative and anticipatory treatments for mold).

## Keywords

_No keywords recorded for this work._

## Methods

- **Planned on-site sensor network (Vin-Q/ROMI) over 4G, 5G and LoRa** — WP1 proposes solar-powered sensors measuring soil and climate variables, with pilot installation in 20 Vin-Q fields in Catalonia.
- **Farm-local data processing with optional sharing of model updates only** — WP2 proposes per-farm instances where training data stays local and only model updates may be shared into a larger model.
- **Active Inference generative models built with RxInfer.jl** — WP4 plans variational/expected free energy models, including wine-grape epidemiological and intervention models, implemented in RxInfer.jl.
- **Telegram-based virtual assistant optionally using local open-source LLMs** — WP3 proposes a chat-bot interface to each farm's personalized knowledge database, with custom alerts and recommendations.
- **QR/NFC embodied permission transfer for a data-sharing social network** — WP5 proposes simple QR code or NFC exchanges to grant data access between farmers within existing networks of trust.

## Key Findings

- Proposes FarmWorks, an open-source decentralized platform for human-AI interaction in agriculture intended to resist power concentration from centralized AI.
- Argues that Active Inference models in RxInfer.jl can be more computationally efficient and interpretable than deep or reinforcement learning for decentralized settings.
- Sets as a core design principle a coherent but flexible coupling between users' self-models and FarmWorks, and between users.
- Organizes the work into six work packages over a two-year timeline with stated evaluation metrics and risk mitigations.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- DOI: [10.5281/zenodo.13754585](https://doi.org/10.5281/zenodo.13754585)
- Zenodo record: [https://zenodo.org/records/13754585](https://zenodo.org/records/13754585)
- PDF: [2024_FarmWorks.pdf](https://docxology.github.io/media/papers/2024_FarmWorks/2024_FarmWorks.pdf)
- PDF download: [FarmWorks_v1_9-12-2024.pdf](https://zenodo.org/api/records/13754586/files/FarmWorks_v1_9-12-2024.pdf/content)
- PDF SHA-256: [See Zenodo record](https://zenodo.org/records/13754585)

## Citation

> Vladimir Baulin, Alex Vyatkin, Avel GUÉNIN—CARLUT, Daniel Friedman, John Bolt, Stefan Falkenstein, Parishrut Jassal, Celio Trois, Jonathan Minchin (2024). *FarmWorks: Decentralized AI Agents for Personalized Solutions*. Zenodo. DOI: 10.5281/zenodo.13754585. URL: https://doi.org/10.5281/zenodo.13754585.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
