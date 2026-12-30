# AGENTS.md — `js/`

The site's front-end JavaScript modules: the shared interactive layer
(`interactive.js`, `menu-esc.js`, `nav-toggle.js`), text-to-speech
(`tts-controls.js`), and the page runtimes (`publications.js`, `art-gallery.js`,
`collections.js`, and the rest). Hand-maintained; there is no bundler or build step.

- CSP is `script-src 'self'`: no inline event handlers and no inline script blocks.
  Behavior belongs in these modules, wired through `data-*` attributes.
- These files are loaded by generated pages, so a breaking change reaches many pages at
  once; check the page that loads a module before changing its contract.
- The [browser workflow](../.github/workflows/browser-qa.yml) runs Playwright
  interaction tests in Chromium, including [publication filters and reading
  lists](../code/tests/test_research_tools_browser.py). Follow the
  [browser validation instructions](../docs/operations/site-runtime.md#declared-browser-and-lighthouse-checks)
  to reproduce them. Record [manual visual review](../docs/operations/accessibility-qa.md)
  separately from automated checks and screenshots.

Repository rules: [root guide](../AGENTS.md).

Verify year navigation and publication actions with scripts disabled before testing enhancements. Keep [the shared navigation](nav-toggle.js) keyboard accessible.
