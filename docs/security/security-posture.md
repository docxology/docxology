# Security posture — danielarifriedman.com

Static GitHub Pages site for a public research profile. No authentication, no server-side execution, no user-submitted content stored on-site.

## Scope

| Asset | Exposure |
| --- | --- |
| HTML/CSS/JS | Public read-only |
| `data/*.json`, `search-index.json` | Intentional public exports |
| Client-side search / publications filters | Browser-only; no backend |
| Fonts | Same-origin/system fallbacks; no runtime font provider |
| Outbound links | DOI, Scholar, GitHub, social profiles |

## Responsible disclosure

RFC 9116 `security.txt` is published at both [`/.well-known/security.txt`](../../.well-known/security.txt) (canonical) and [`/security.txt`](../../security.txt) (root mirror) — contact `Daniel@ActiveInference.Institute`, policy via GitHub issue chooser. Both carry a `Canary:` pointer to `/canary.txt`; keep `Expires:` aligned to the quarterly canary cadence. An `Encryption:` field is deliberately omitted until a real PGP public key is published at `/.well-known/pgp-key.txt` — add the field back only once that file actually exists, so the RFC 9116 metadata never points to a dead reference.

## Warrant canary

A warrant canary (`canary.txt`, dead-man's-switch, quarterly re-sign) affirms no secret legal process / duress / state compulsion. **It is a personal attestation: only the operator fills the live freshness anchors and PGP-clearsigns it** — it is published only when signed (an unsigned canary is intentionally withheld). The current `canary.txt` has its freshness anchors filled in but is **not yet PGP-signed** (fingerprint and signature block are still placeholders); do not treat it as a valid attestation until the operator clearsigns it. The `Encryption:` field in `security.txt` should be added once `.well-known/pgp-key.txt` lands.

## Client-side XSS

Search and publications UIs build HTML from `search-index.json` / `data/works.json`. All dynamic text passes through `esc()` in [`js/search-utils.js`](../../js/search-utils.js) and [`js/publications.js`](../../js/publications.js). Prefer keeping escape logic centralized; do not add unescaped `innerHTML` from index data.

## Content Security Policy

A CSP meta tag is deployed on all indexable HTML pages:

```html
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; font-src 'self'; img-src 'self' data: https:; connect-src 'self'; frame-src https://www.youtube-nocookie.com; base-uri 'self'; form-action 'self';">
```

`script-src 'self'` blocks all inline event handlers (`onclick=`, `onchange=`, etc.) and executable inline scripts. JSON-LD remains inline because it is data, not executable JavaScript. All event wiring goes through `addEventListener` in the external JS files (`js/interactive.js`, `js/tts-controls.js`, `js/menu-esc.js`, `js/publications.js`, plus the per-page modules `js/art-gallery.js`, `js/videos-page.js`, `js/search-page.js`, `js/repo-inventory.js`, `js/index-page.js`). The `style-src 'unsafe-inline'` exception is needed for per-page `<style>` blocks and inline display rules. `frame-src` permits only privacy-preserving YouTube embeds.

**History (2026-07-15):** the original CSP rollout shipped while art.html, videos.html, search.html, repositories.html, repositories-forks.html, and index.html still carried inline `<script>` blocks, and while nine pages used the inline `onload="this.media='all'"` font trick — the CSP silently disabled all of them (the /art gallery rendered zero artworks). Every inline script is now externalized; font media-swap runs CSP-safely from `js/interactive.js` via `data-media-swap`. Any new page-level JS must ship as an external file under `js/` — an inline `<script>` will be silently blocked in production.

The `code/orchestrators/deploy_seo_security.py` script idempotently adds or normalizes the CSP/referrer meta tags (plus `rel="me"` and `hreflang` links) across public HTML pages. GitHub Pages does not expose a project-level mechanism for custom response headers, so these meta policies are the strongest repository-controlled enforcement layer. Use `data-*` attributes with `addEventListener` in `interactive.js` for new behavior; the accessibility gate rejects inline handlers.

GitHub Pages cannot set custom response headers for this repository. The CSP and
referrer policy above are meta-policy controls emitted in the document and are
validated as deployment invariants; they are not equivalent to response headers
at the edge. A future host with header control may strengthen this boundary.

**Clickjacking protection is not currently in force, and cannot be from this
host.** It requires a `frame-ancestors` directive in an HTTP *response header*
(or `X-Frame-Options`), and neither can be delivered from a document. Until
2026-07-29 the meta policy declared `frame-ancestors 'none'`, which the CSP spec
requires user agents to ignore in a `<meta>` element: it protected nothing while
making Chromium log a console error on all ~1540 pages. That noise had a cost —
`browser_qa.py` was taught to filter console errors to accommodate it, which
weakened the gate for every other error. The directive is now removed, the
filter with it, and `code/tests/test_seo_invariants.py` fails if any tracked
page reintroduces a header-only directive (`frame-ancestors`, `report-uri`,
`sandbox`) into a meta policy.

Restoring framing protection means putting a header-capable edge in front of the
site (Cloudflare, Netlify, or any reverse proxy) and setting
`Content-Security-Policy: frame-ancestors 'none'` there. Adding a `_headers`
file to this repository would not achieve it — GitHub Pages ignores that file,
and shipping one would assert a control that is not actually enforced.

No browser console or page error is accepted by the QA gate.

## Supply chain

- No npm runtime on the live site today (vanilla JS + static assets).
- If bundling React artifacts under `code/artifacts/`, pin dependencies and run `npm audit` before copying bundles to `js/`.
- The site uses system font fallbacks and carries no runtime Google Fonts dependency.

### Dependency advisory monitor — Pillow GHSA-rr9w-vmjp-9cg9 (observed 2026-12-23)

- **Status:** GitHub Dependabot alert #8 is open: medium severity, "Pillow: ImageMath integer division and modulo can trigger a hardware exception", vulnerable range `<= 13.0.0`, **no first patched version** published (GitHub advisory published 2026-12-22; PyPI latest release and `uv.lock` pin are 13.0.0). Dependabot's update job failed with `security_update_not_found`; there is no fixed release to adopt yet.
- **Current constraint:** `pyproject.toml` declares `pillow>=13.0.0`; `uv.lock` pins `pillow==13.0.0`; `[tool.uv] no-build-package` requires prebuilt Pillow wheels for Python 3.15 platforms.
- **Exposure boundary:** Pillow is a build/generation-time dependency (`generate_og_images.py`, `build_work_covers.py`, `build_software_project_pages.py`, `build_work_figures.py`, `visual_qa.py`, `sync_flickr_artworks.py`, `work_visuals.py`, `paper_media.py`, `paper_gallery.py`); it is not shipped in the static client/Pages runtime. The vulnerable ImageMath integer division/modulo paths are not invoked by repository build code, but the dependency remains in scope until patched.
- **Monitor trigger:** recheck Dependabot alert #8, the GitHub advisory, and PyPI releases at least weekly and before dependency/release changes. Do not pin a nonexistent version, ignore the advisory, or widen build settings to make the alert disappear.
- **When a patched release exists:** once a fixed release with wheels for Python 3.15 on macOS/Linux is available, raise the `pyproject.toml` floor to `pillow>=<patched>`, regenerate `uv.lock` (Dependabot or `uv lock --upgrade-package pillow`), confirm the resolved wheel/hash and `PIL.__version__`, and land the payload with its Pages manifest/control tail. Confirm the Dependabot alert closes and record the receipt.
- **Test plan after bump:** run `uv sync --locked --all-extras --group lint`; verify `PIL.__version__`; run Pillow-backed focused tests (`code/tests/test_work_visuals.py`, `test_paper_media.py`, `test_paper_artifacts.py`, `test_software_project_pages.py`, `test_updates_layout_browser.py`); run `regenerate_all.py --validate` and compare generated covers/OG/media bytes; run core pytest `-m "not browser and not manuscript_render" -n 4 --dist loadfile`; then run the normal post-deploy browser, visual-QA, Lighthouse and live-verification gates. Review any generated-image byte drift explicitly before committing; never hand-edit generated images.

## External links

Use `rel="noopener"` (and `noreferrer` when appropriate) on `target="_blank"` anchors. Publications and work pages already follow this pattern.

## Secrets

Do not commit API keys, tokens, or private paths. Public JSON exports must not embed credentials.

## Assessment report

See [`reports/web_assessment_2026-05-26.md`](../../reports/web_assessment_2026-05-26.md) for the 2026-05-26 static review summary.
