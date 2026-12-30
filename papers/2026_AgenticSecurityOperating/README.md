<!-- docxology:generated-document README.md; ownership=explicit-manifest -->

# 💻 Agentic Security and Operating Systems: A Deep Review and Prospectus of OpSec, Cognitive Security, and Agentic Cyber Security

**Daniel Ari Friedman** (2026) · *Zenodo*

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.22754351-blue)](https://doi.org/10.5281/zenodo.22754351)

---

[Publication page](https://danielarifriedman.com/works/Friedman2026AgenticSecurityOperatingSystems218.html) · [2026 Review · 03:02:15](https://www.youtube.com/watch?v=az3BW3_ymPo&t=10935s)

## Abstract

> AI agents now hold genuine system authority: they execute code, touch credentials, open network egress, parse hostile documents, and in many deployments initiate or approve changes to the very infrastructure they run on. This review, dated 2026-09-10, examines what that shift does to operating-system security. The primary scenario is a technically capable operator whose workstation faces both **exploitation** — an attacker compromising a browser, parser, dependency, or agent tool and then crossing a boundary — and **authorized misuse** — an attacker persuading an agent to use its existing, legitimate access to exfiltrate secrets or authorize consequential actions. The second path requires no kernel exploit at all, which reframes the evaluation: the axis of analysis is the authority a component already holds, not merely the difficulty of exploiting it. This revision (0.7.0) refreshes the evidence base through September 11, 2026. The offensive baseline expands from four primary sources to the incident record now available: the NCSC assessments of January 2024 and May 2025, the Anthropic campaign investigation of November 2025 — whose tradecraft MITRE has canonized as campaign C0062 — the August 2025 "vibe hacking" report and the September 2026 threat-intelligence report on credential theft, OpenAI's disruption reporting and its October 2025 counterpoint, Google GTIG's analysis of an autonomous credential-harvesting campaign, the OpenAI–Hugging Face evaluation incident of July 2026, the UK AI Security Institute's unsanctioned-behavior incident (nineteen out-of-scope actions across seven models), and DARPA's AIxCC finals, where AI systems identified and patched vulnerabilities, including real, non-synthetic ones, at measured rates. The platform reviews absorb the 2026 record: Qubes 4.3.0 (Xen 4.19, the sys-gui split, the Devices API, the salt management model, and the QSB-118 dom0 injection, CVE-2026-82636) and Nix 2.34/2.35 with its advisory chain, the removal of the hardened profiles, and 95.18 percent measured ISO reproducibility. The analysis is situated against the standards landscape — the OWASP Agentic AI Threats and Mitigations guide and the December 2025 Top 10 for Agentic Applications, CSA's MAESTRO framework, the NIST AI Agent Standards Initiative, and the CISA-led Five-Eyes adoption guidance — and against the convergent sandboxing practice of the major coding agents, which together motivate the OS-level lens this review applies. A defensive-stack matrix (24 candidates against eight mitigation classes) joins the candidate–property matrix as a second deterministic artifact. The review extends the underlying architectural assessment into three domains the source treatment only touches implicitly: **cognitive security** (the authorized-misuse surface, where persuasion substitutes for exploitation), **operator OpSec** (the practices that keep compartmentalization real under workload pressure), and **agent-orchestration security** (the boundary design of multi-agent systems themselves). Deep reviews of Qubes OS and NixOS anchor the analysis. The review ships its concepts in two forms: the prose analysis, and a harness-neutral skill library (a `skills/` registry with conformance tests, following [@cogsecskills2026]) that lets an agent harness apply the evaluation vocabulary, the authority ladder, and the other review concepts directly. The evaluation artifacts — the candidate–property matrix and the defensive-stack matrix — regenerate deterministically from pinned data modules. The work is citable via its Zenodo DOI (printed on the cover). Keywords: agentic security, operating systems, compartmentalization, capability mediation, Qubes OS, NixOS, threat modeling, cognitive security, operational security, agent orchestration, offensive AI, reproducible builds. Source and skills: https://github.com/docxology/agentic_os_security (evaluation layer, skills library, and this manuscript regenerate from pinned data modules).

## Keywords

`agentic security` · `operating systems` · `compartmentalization` · `capability mediation` · `Qubes OS` · `NixOS` · `cognitive security` · `operational security` · `agent orchestration` · `offensive AI`

## Methods

- **Evaluation of 24 OS candidates against 9 security properties** — Qubes, NixOS, hardened desktops, server platforms, privacy systems, non-Linux comparators and offensive distros are each judged on nine properties.
- **Document-based analysis with no penetration testing and no** — Judgments draw on documented designs, advisories, and primary incident reports; the review explicitly avoids testing and composite scores.
- **Deterministic candidate-property and defensive-stack matrices** — A companion codebase encodes the 24x9 stance matrix (strong/partial/weak/n_a) and a 24-candidate x 8-mitigation-class matrix, regenerated reproducibly.
- **Two-path threat model: exploitation versus authorized misuse** — Frames threats by the authority a component already holds, grounded in a 2024-2026 incident record (NCSC, Anthropic, AISI, OpenAI, DARPA AIxCC).
- **Harness-neutral skill library with conformance tests** — Review concepts (stance evaluation, authority ladder, delegation bound, invariants, incident taxonomy) ship as SKILL.md files indexed by a registry.

## Key Findings

- The review argues that delegated legitimate authority, not exploit difficulty, should be the primary evaluation axis for agent-bearing systems.
- Across the documented agentic incidents reviewed, damage was bounded by a boundary or human gate rather than by model restraint.
- Qubes is judged to supply the strongest deployable compartmentalization, while NixOS supplies reproducible, auditable operations that are not by themselves confinement.
- The author notes that three coding-agent vendors independently converged on OS-primitive sandboxing, proxy-mediated egress, and classifier-gated escalation.
- The prospectus recommends capability mediation layers that make every agent tool call a checked decision made outside the agent.

_Methods and findings are summarized from the full text; each item is backed by a verbatim quote recorded in `metadata.json` (`evidence`, `key_findings_evidence`)._

## Artifacts

- GitHub repository: [docxology/agentic_os_security](https://github.com/docxology/agentic_os_security)
- DOI: [10.5281/zenodo.22754351](https://doi.org/10.5281/zenodo.22754351)
- Zenodo record: [https://zenodo.org/records/22754351](https://zenodo.org/records/22754351)
- PDF: [agentic_os_security_combined.pdf](https://docxology.github.io/media/papers/2026_AgenticSecurityOperating/agentic_os_security_combined.pdf)
- PDF SHA-256: [See Zenodo record](https://zenodo.org/records/22754351)

## Citation

> Daniel Ari Friedman (2026). *Agentic Security and Operating Systems: A Deep Review and Prospectus of OpSec, Cognitive Security, and Agentic Cyber Security*. Zenodo. DOI: 10.5281/zenodo.22754351. URL: https://doi.org/10.5281/zenodo.22754351.

## Related

- [Full Bibliography](../../pages/BIBLIOGRAPHY.md)
- [All Papers](../README.md)
- [Generated repository counts](../../reports/current_counts.md)
- [Machine-readable counts](../../data/current-counts.json)
- [Paper bundle](bundle.json) · [Social post](SOCIAL.md)
- [Folder rules](../AGENTS.md)

_Edit paper details in `metadata.json`, publication identity in the [bibliography](../../pages/BIBLIOGRAPHY.md) and [registry](../../data/work-identifiers.json), or video starts in the [Review timeline](../../data/review-2026.tsv). Then run `regenerate_docs.py --apply`._
