# `docs/` — Repository Documentation Index

Repo-level documentation beyond the [`pages/`](../pages/) content hub. Evergreen runbooks
and references live in topic subdirectories; point-in-time snapshots are archived under
[`releases/`](releases/). **Do not repeat volatile counts here** — link to
[`reports/current_counts.md`](../reports/current_counts.md) and
[`data/current-counts.json`](../data/current-counts.json) instead.

For the public research index, start at the [website](https://danielarifriedman.com/start-here.html)
or the [GitHub landing page](https://github.com/docxology/docxology/blob/main/.github/README.md). Use the [development guide](operations/development.md)
to set up the checkout and the [manuscript guide](manuscript/README.md) to verify
the index's architecture. The [paper archive](../papers/) holds individual
publication sources and their guides.

Browse [publications by year](../works/years/), [curated software](../software.html),
and [research domains](../domains.html) from the public catalog. The
[software page manifest](../data/software-project-pages-manifest.json) lists
the generated project pages. The [Art & Synergetics domain](../domain-art-synergetics.html)
links to [Art](../art.html), the [William Blake Pathway](../blake-pathway.html),
and [Synergetics](../synergetics.html).

Agents: see [`AGENTS.md`](AGENTS.md) for operational guidance (bibliography ↔ folders,
generated-layer rebuild ordering, canonical/reports). This README is the human map.

| Area | Document | What it's for |
|------|----------|---------------|
| **Architecture** | [`AGENTS.md`](AGENTS.md) | Repo structure: bibliography vs paper folders, generated discovery-layer rebuild ordering, volatile-count policy |
| **Development** | [`api/README.md`](api/README.md) · [`api/index.md`](api/index.md) | Generation/verification API reference and module entry-point index |
| **Development** | [`operations/development.md`](operations/development.md) | Source authority, thin command/shared-module boundaries, configuration ownership, and local/hosted/live evidence |
| **Operations** | [`operations/agent-interface.md`](operations/agent-interface.md) | Offline versioned JSON inspection of checkout prerequisites and authoritative generation commands |
| **Operations** | [`operations/regeneration.md`](operations/regeneration.md) | Declared local writers/checks, ordered passes, source fingerprints, interruption behavior, and release boundaries |
| **Backlog** | [`operations/backlog.md`](operations/backlog.md) | Active unfinished release, evidence, accessibility, Pages, and operating-model work; no completed history |
| **Operations** | [`operations/settle.md`](operations/settle.md) | One-command settle driver: tiered gate battery, payload/control-tail commit split, push/PR |
| **Operations** | [`operations/publication-sync.md`](operations/publication-sync.md) | GitHub + Zenodo publication intake, Zenodo-only backfill, and software-only GitHub record triage |
| **Operations** | [`operations/github-pages-artifact.md`](operations/github-pages-artifact.md) | Bounded GitHub Pages projection, CI size gate, and asset custody |
| **Operations** | [`operations/pdf-media-plane.md`](operations/pdf-media-plane.md) | Canonical paper PDFs on the separate media plane, link contract, and deferred storage/domain work |
| **Operations** | [`operations/paper-bundles.md`](operations/paper-bundles.md) | Paper folder bundles, per-folder README/AGENTS contract, media, PDF editions, social delivery, and generated counts |
| **Operations** | [`operations/asset-strategy-adr.md`](operations/asset-strategy-adr.md) | ADR: repository-vs-Pages artifact asset strategy, paper binaries, and art-gallery imagery ownership |
| **Operations** | [`operations/release-integrity.md`](operations/release-integrity.md) | Source hashes, CV privacy, Pages artifact, deployment, live verification, and report retention gates |
| **Operations** | [`operations/report-retention.md`](operations/report-retention.md) | Review-record format and provenance rules before superseded report artifacts leave the checkout |
| **Operations** | [`operations/maintenance-log.md`](operations/maintenance-log.md) | On-demand history for completed maintenance and how to trace it to changelog/report evidence |
| **Operations** | [`operations/repository-classification.md`](operations/repository-classification.md) | Complete GitHub inventory versus curated software review queue and description-quality triage |
| **Operations** | [`operations/cv-release.md`](operations/cv-release.md) | CV source-of-truth, generated outputs, privacy, reproducibility, and claim-boundary checks |
| **Operations** | [`operations/evidence-refresh.md`](operations/evidence-refresh.md) | Public-source refresh, publication-pair review, coverage exceptions, and dated claim evidence |
| **Operations** | [`operations/accessibility-qa.md`](operations/accessibility-qa.md) | Static accessibility, browser behavior, responsive, reduced-motion, forced-colors, and visual QA |
| **Operations** | [`operations/site-runtime.md`](operations/site-runtime.md) | Progressive search, bounded offline caching, transfer budgets, and mandatory browser/Lighthouse acceptance |
| **Operations** | [`operations/live-verification.md`](operations/live-verification.md) | Post-deployment route, JSON-count, Pages-status, and propagation checks |
| **SEO** | [`seo/canonical-policy.md`](seo/canonical-policy.md) | Canonical work, year and software routes, redirect policy, and sitemap rules |
| **SEO** | [`seo/gsc-followup.md`](seo/gsc-followup.md) | Google Search Console manual follow-up runbook |
| **SEO** | [`seo/scholar-inclusion.md`](seo/scholar-inclusion.md) | Scholar citation metadata and reviewed PDF placement |
| **Design** | [`design/design-system.md`](design/design-system.md) | Color/type tokens, accessibility, layout, nav source-of-truth |
| **Design** | [`design/components/`](design/components/README.md) | Local component-preview library; `/design-sync` source for the Claude Design project |
| **Design** | [`design/animations.md`](design/animations.md) | Animation system: scroll-reveal, reduced-motion policy, interaction transitions |
| **Design** | [`design/components/tts.md`](design/components/tts.md) | TTS controls: Web Speech read-aloud panel, voice/speed, paragraph highlighting |
| **Security** | [`security/security-posture.md`](security/security-posture.md) | Static-site security posture, XSS, CSP, responsible disclosure |
| **Manuscript** | [`manuscript/`](manuscript/README.md) | Source-bound repository-methods draft, local structural validation, section/evidence map, and explicit rendering/publication limitations |
| **Releases** | [`releases/2026-05-discovery-layer.md`](releases/2026-05-discovery-layer.md) | Archived 2026-05 discovery-layer snapshot |

## Conventions

- **New evergreen doc** → pick the topic directory (`operations/`, `seo/`, `design/`,
  `security/`); create a new dir only when a topic has ≥2 docs.
- **New point-in-time snapshot** → `releases/YYYY-MM-<slug>.md`; never edit an archived
  snapshot in place.
- **Cross-repo entry points:** root [`AGENTS.md`](../AGENTS.md) and
  [`GENERATED.md`](../GENERATED.md) (the exhaustive orchestrator → output rebuild matrix).
- Keep public security/transparency artifacts (`/.well-known/security.txt`, plus the warrant canary once signed) documented under [`security/`](security/).
- Keep `TODO.md` limited to unfinished work. Do not copy completed maintenance-log entries into it.

- [Backend profiling](operations/backend-profiling.md): bounded Python 3.15 timing/tracing, stable source/runtime bindings and measured optimization scope.

For publication navigation see the [repository layout](operations/README.md#repository-layout), [archive and Review contract](../works/years/README.md) and [work page owners](../works/AGENTS.md).
