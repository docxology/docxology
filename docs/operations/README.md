# Operations

Start with [`development.md`](development.md) for source authority, architecture,
configuration, and verification boundaries. The detailed runbooks are indexed
in [`../README.md`](../README.md).

- Rebuild local projections: [`regeneration.md`](regeneration.md).
- Gate and land changes: [`settle.md`](settle.md).
- Intake and review publication data: [`publication-sync.md`](publication-sync.md).
- Refresh sources without promoting unverified claims: [`evidence-refresh.md`](evidence-refresh.md).
- Check browser behavior and visuals: [`accessibility-qa.md`](accessibility-qa.md) and [`site-runtime.md`](site-runtime.md).
- Publish a bounded artifact and inspect exact candidate evidence: [`github-pages-artifact.md`](github-pages-artifact.md), [`live-verification.md`](live-verification.md), and [`release-integrity.md`](release-integrity.md).

Follow [`AGENTS.md`](AGENTS.md) and the root repository instructions. Dated
completed history belongs in [`maintenance-log.md`](maintenance-log.md) or
release snapshots; active unfinished work belongs in [`backlog.md`](backlog.md).

See [the publication timeline](../../works/years/README.md) for the Review release source and page-level checks.

## Repository layout

| Start here | What belongs here | How to make a change |
| --- | --- | --- |
| [Site root](../../README.md) | Public HTML routes, social previews, discovery files, downloads and hosting configuration | Check [generated ownership](../../GENERATED.md) and incoming URLs before moving a file. |
| [Catalogs](../../pages/README.md) and [papers](../../papers/README.md) | Bibliography rows, software records, paper metadata and source material | Correct the source and follow [publication sync](publication-sync.md). |
| [Data](../../data/README.md) | Reviewed registries, release timelines and generated exports | Identify which files are inputs before regenerating exports. |
| [Code](../../code/README.md) | Shared logic, templates, entry points and tests | Register dependencies in [the generation plan](../../code/src/generation_plan.py) and check affected outputs. |
| [Works](../../works/README.md) and [years](../../works/years/README.md) | Published pages keyed by permanent citation key or calendar year | Regenerate from the catalog. Preserve inbound links, version anchors and timestamps. |
| [Reports](../../reports/README.md) | Dated verification results and release evidence | Follow the owning check and preserve its recorded revision. |

The Pages [artifact builder](../../code/orchestrators/build_pages_artifact.py) selects files for deployment. Keep shared source modules, data and operating guides in their respective folders. A file move at the site root can also change a public URL or a build entry point.
