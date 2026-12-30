# AGENTS.md — `docs/design/components/`

Local component-preview library for danielarifriedman.com — the **local** side of a
`/design-sync` with the Claude Design project **"danielarifriedman.com Design System"**.

## Rules

- Each `*.html` is a standalone preview. Inline the relevant tokens and effective
  component rules from [`../../../style.css`](../../../style.css), including later
  overrides and the applicable breakpoint. The preview should open without a
  runtime stylesheet, script, or font request.
- Match the preview markup to the owning source. Shared navigation comes from
  [`site_nav.py`](../../../code/src/site_nav.py), and publication controls come from
  the [publications template](../../../code/templates/publications.html.tmpl).
  Document any no-script behavior displayed in the specimen.
- The **first line** must be `<!-- @dsCard group="…" title="…" -->` — the Design System pane
  builds its card index from this marker.
- Tokens are mirrored from `style.css`; when those change, update the affected preview here,
  then re-sync that component. Sync is **incremental** (one component at a time), never a
  wholesale replace. Never hand-edit the remote project — edit here and push.
- See [`README.md`](README.md) for the card inventory and
  [`../design-system.md`](../design-system.md) for the canonical token table.

For a repeated card action, keep its accessible name specific to the item. Check keyboard focus and wrapping against the [button preview](components-buttons.html).
