# Accessibility, browser, and visual QA

Run static checks after any HTML/CSS/JavaScript change and dynamic checks after
interactive-layer changes:

```bash
uv sync --locked --extra browser-qa
uv run --no-sync python3 code/orchestrators/accessibility_audit.py --check
uv run --no-sync playwright install chromium
uv run --no-sync python3 code/orchestrators/browser_smoke.py
uv run --no-sync python3 code/orchestrators/browser_qa.py
uv run --no-sync python3 code/orchestrators/browser_qa.py --check
uv run --no-sync python3 code/orchestrators/visual_qa.py
```

The progressive suite covers no-JavaScript fallbacks, keyboard and Escape
behavior, filter/sort state, lightbox focus restoration, reduced motion,
forced-colors, 320px layout, YouTube iframe policy, console errors, and CSP
warnings. The known meta-CSP `frame-ancestors` limitation is retained as a
warning because GitHub Pages does not provide response-header control; other
console or page errors fail the report.

Check generated work and paper pages with a long title at 320 and 412 pixels,
with and without JavaScript. The breadcrumb stays in the page flow below the
masthead so it can wrap without covering the heading or byline. Verify the
desktop view as well, and confirm that the mobile menu can still open over the
page and return focus when it closes. On a route addition, follow the native
links from the bibliography to a year archive and from the software catalog
to a project profile with JavaScript disabled. Check the visible first and
latest dates, source links, keyboard focus, and layout on a narrow viewport.

Check long update entries for horizontal overflow on mobile. Keep multiple
links in an export card as separate anchors inside a non-link container so
both remain reachable. Review evidence card headings against the card surface
in both color themes.

Focused startup tests additionally cover complete-catalog sorting before row
batching, focus on the first added publication/gallery item, malformed catalog
and detail responses, preservation of native artwork links, finite image
fallback attempts, and stale selection responses. The optional hero canvas is
tested through a fixture that opts into the module: reduced motion must remain
static, and hidden/offscreen states must stop its frame loop. The current
homepage does not opt in, so that fixture establishes the module contract rather
than a homepage effect or performance measurement.

Check screenshots at representative desktop, mobile, high-zoom, and print
states. Preserve intrinsic image dimensions, meaningful alt text, lazy loading,
transcript links, and non-JavaScript content when changing gallery or video
components. A deployment attestation additionally requires an explicit visual
review record. Capture first, inspect those exact post-deploy PNGs, then record
the review without recapturing them:

```bash
uv run --no-sync python3 code/orchestrators/visual_qa.py
# Inspect reports/visual-qa/<date>/*.png.
uv run --no-sync python3 code/orchestrators/visual_qa.py \
  --approve-existing --reviewed-by "Reviewer name"
```

Approval verifies the existing screenshot hashes and coverage before changing
only the review record; `--reviewed-by` cannot stamp a new capture directly.

Landing new dated QA receipts: commit the receipt together with the binder
re-render (`data/agent-index.json` resolves tracked receipts — see
[settle.md](settle.md) Notes, binder ordering).
