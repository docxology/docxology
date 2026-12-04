# Design system — danielarifriedman.com

Extracted from [`style.css`](../../style.css). Generated pages and new UI should reuse these tokens rather than introducing parallel palettes.

## Principles

- Editorial dark theme: warm neutrals, **red accent** for links and focus, gold/silver as secondary highlights, restrained motion (`prefers-reduced-motion` honored).
- Body copy uses the **Inter / system-UI** stack; display headings use the system serif fallback stack.
- Avoid generic “AI landing page” patterns (centered hero stacks, purple gradients, uniform pill buttons everywhere).

## Color tokens (`:root`)

Values below are the source of truth in [`style.css`](../../style.css) `:root`; the interactive swatches in [`components/foundations-colors.html`](components/foundations-colors.html) mirror them.

| Token | Role | Value |
| --- | --- | --- |
| `--bg-primary` | Page background | `#0a0908` |
| `--bg-secondary` | Secondary surfaces | `#100e0c` |
| `--bg-card` | Cards, panels | `rgba(20,18,16,0.96)` |
| `--bg-glass` | Subtle glass overlays | `rgba(255,252,245,0.028)` |
| `--text-primary` | Primary copy | `#f4f1ea` |
| `--text-secondary` | Supporting copy | `#cfc9bd` |
| `--text-muted` | Meta, captions | `#9a958a` |
| `--red` / `--red-bright` / `--red-pure` | Links, focus, entomology accent | `#e23b2e` / `#ff4133` / `#f1463a` |
| `--red-glow` | Red overlay/glow | `rgba(226,59,46,0.16)` |
| `--gold` / `--gold-bright` | Accents, hover, highlights | `#e8e2d4` / `#ffffff` |
| `--gold-glow` | Gold overlay/glow | `rgba(232,226,212,0.13)` |
| `--silver` / `--silver-bright` | Secondary highlights | `#b8b3a8` / `#f2efe8` |
| `--border` / `--border-hover` | Dividers, hover states | `rgba(244,241,234,0.18)` / `rgba(241,70,58,0.6)` |
| `--paper-line` / `--paper-soft` | Newspaper-style rules, subtle overlays | `rgba(244,241,234,0.2)` / `rgba(244,241,234,0.05)` |
| `--radius` | Default corner radius | `3px` |

Hero artwork is tokenized as `--art-a` … `--art-e` (`assets/hero-art/*.webp`).

The homepage composition lives in [`css/home.css`](../../css/home.css), using
these shared tokens for its masthead, reading paths, profile disclosure, and
Curio Cards. The three card tiles display complete numbered images with their
original 3:4 proportions. Sources, exact image hashes, and artwork rights are
recorded in [`assets/curio-cards/`](../../assets/curio-cards/README.md).

The homepage overrides its decorative `--art-a` … `--art-e` values to `none`
and removes generic card pseudo-image layers. This suppression is scoped to
`.home-page`; it reduces eager background downloads while keeping the actual
Curio artwork intact and leaving other pages' shared artwork tokens available.
The publications template similarly suppresses only its `.publications-page`
artwork tokens, preserving gradients, borders, and catalog content. Maintain
this generated-page rule in
[`code/templates/publications.html.tmpl`](../../code/templates/publications.html.tmpl).

## Typography

- **Body:** `'Inter', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif` (`font-size: 17px`); no runtime font provider is required
- **Display (h1, hero, section headings):** `Georgia, 'Times New Roman', serif` fallback stack
- The quoted Inter/Playfair names are optional local-font matches; they are not fetched from Google Fonts. This keeps the CSP `font-src 'self'` policy honest and preserves readable system fallbacks offline.
- **Scale:** clamp-based hero headings; body `line-height: 1.78`

## Accessibility

- Skip link (`.skip-link`) on main templates
- `:focus-visible` outline — 2px red (`--red-pure`), 3px offset
- `@media (prefers-reduced-motion: reduce)` collapses animations
- Table captions and `aria-live` on filter result counts (publications, search)
- Mobile menu button carries `aria-expanded` (toggled on open/close), a ≥44px touch
  target, and an Esc-to-close handler (`site_nav.MENU_ESC_SCRIPT`)
- At mobile widths, navigation remains in normal flow without JavaScript.
  Collapsing it is enabled only after the menu handler is successfully wired.
- Keyboard-shortcut dialogs contain Tab/Shift-Tab focus and return focus to
  the invoking control on Escape/close. Section-copy controls show success
  only after the clipboard write resolves; failures retain real anchor navigation.
- The shared reading-progress widget sits within the main landmark and keeps
  its announced value between 0 and 100. The video introduction uses a header
  landmark instead of leaving its visible content outside landmarks.
- Crowded video dates form non-overlapping numbered groups. Native dialogs
  disclose each original title, upload date, and video-page link, contain focus,
  and restore it on close. Single-video tiles retain native links. Mobile year
  jumps target visible filtered list entries and respect reduced motion; custom
  dialog surfaces and focus outlines also support forced colors.
- Heading hierarchy: one `<h1>` per page, no skipped levels; all form controls labelled
- Enforced by [`code/orchestrators/accessibility_audit.py`](../../code/orchestrators/accessibility_audit.py)
  (`single_h1`, `no_heading_skips`, `form_controls_labelled`, skip-link, focus-visible,
  reduced-motion, img-alt, button labels) — runs inside `validate_repo.py`

## Layout components

- Research tools extend these tokens through
  [`research-tools.css`](../../css/research-tools.css). The
  [research design contract](research-exploration.md) defines ordered reading rows,
  trail steps, bounded graph neighborhoods with complete list alternatives,
  and labelled numerical controls. Native focus, 44px controls, wrapping and
  document-owned scrolling apply at every breakpoint. See the
  [operation and source contract](../operations/research-tools.md).

- Fixed nav — **64px** in the base theme, **74px** in the newspaper override layer — with
  an accessible mobile toggle (`.menu-btn` + `aria-expanded`, `.nav-links.open`)
- `.page-hero` / `.section` / `.section-alt` rhythm
- `.btn`, `.btn-gold`, `.btn-outline` for CTAs
- Work and paper-folder pages share the stylesheet's editorial hero, readable
  overview, source actions, summary, and download-list rules. Source actions
  use `.work-actions` groups so they do not inherit the fixed site-navigation
  layout. Filenames and citation identifiers wrap on small screens. A real
  browser regression checks download bytes, exact citation copying, 320px
  layout, enlarged text, and serious/critical accessibility violations.
- The publication table shows first publication and latest documented update
  in separate sortable columns. Dates keep their source precision, and an
  em dash marks a missing date. Server-rendered links reach the year archive
  and canonical work pages before optional abstract or keyword search loads.
- Work-page dates and figure previews use the same static layout as the
  citation links. Each work gallery limits its lazy previews and links the
  archived figures and their edition provenance where recorded.
- Curated software cards lead to project pages with companion works and source
  links. Project figures carry captions, source links, and attribution when the
  preview is hosted here.
- The artwork grid filters and sorts the complete compact catalog, renders
  48-item batches, and focuses the first newly revealed tile on “Show more.”
  Reused source tiles keep their images and canonical artwork-page hrefs even
  when titles repeat. Description and lightbox metadata load on demand; failures
  preserve compact matches and native page access with retryable detail loading.
- **TTS controls** (added 2026-07-05): floating toggle + panel; [`design/components/tts.md`](components/tts.md)
- **Interactive:** reading progress bar, scroll-to-top, keyboard shortcuts overlay, search autocomplete, section anchor links ([`design/animations.md`](animations.md))
- Search autocomplete shares the compact core request. The dedicated search
  page first browses a preview of up to 40 entries with complete type counts;
  queries and scoped browsing load the full core. Work/video text segments load
  only when the query needs them, other entry text remains in the core, and
  partial-search failures expose retry. Late responses preserve the current
  controls. Autocomplete does not overlay the page's own full result controls.

The 2026-10-02 focused accessibility checks covered real catalog completeness,
target geometry, contrast, focus, mobile navigation, reduced motion, forced
colors, and no-JavaScript access. A local Lighthouse observation reached
100 accessibility on the video page. Automated checks and local scores do not
constitute human visual sign-off or establish hosted/live acceptance; retain
those evidence stages separately as described in
[`site-runtime.md`](../operations/site-runtime.md).

## Stylesheet structure

`style.css` is a single file with a deliberate **two-layer cascade**, not a duplicate:

- **Base theme** (~L44–432): the gold/serif "broadsheet" design system.
- **Newspaper override layer** (~L434+): re-declares the same selectors (`nav`,
  `.nav-logo`, `.hero`, `.section`, `footer`, …) with **different values** (black bg,
  Inter, double rules) and wins by cascade order.

The two layers look like duplication but are **not** — ~33 selectors are intentional
per-property overrides. Do **not** "dedup" by deleting either copy; it would change
production rendering. (Only genuinely-dead duplicate rules have been removed.)

## Navigation source of truth

Shared HTML nav: [`code/src/site_nav.py`](../../code/src/site_nav.py).

- **Work pages:** `render_nav(active=..., depth=1)` — regenerate with `python3 code/orchestrators/build_work_pages.py`
- **Domain pages:** `render_nav_domain(active="domains")` — regenerate with `python3 code/orchestrators/build_domain_pages.py`

Keep relative nav links correct at each page depth, including `works/years/`
and individual software project pages. Edit publications navigation in its
[template](../../code/templates/publications.html.tmpl), then regenerate the
page. Follow the [canonical URL policy](../seo/canonical-policy.md).

## Component library (local + Claude Design sync)

A self-contained preview library mirrors these tokens and components in
[`components/`](components/) — one standalone `*.html` per component, each carrying a
first-line `<!-- @dsCard group="…" -->` marker. It is the **local** side of a `/design-sync`
with the Claude Design project **"danielarifriedman.com Design System"**.

- Foundations: color tokens, type scale, radius/spacing.
- Components: buttons, navigation, content cards, domain pills + type badges, publication table.
- Sync is **incremental** — one component at a time, never a wholesale replace. Edit the
  preview here when `style.css` tokens change, then push it; never hand-edit the remote project.

## Future refresh (Claude Design / Webdesign)

Optional hero/nav refresh via Claude Design should:

1. Read this token table and the [`components/`](components/) previews first.
2. Scope to index + publications shells only.
3. Preserve bibliography copy and machine-readable head metadata.
4. Re-run visual QA (`code/orchestrators/visual_qa.py`) after integration.
