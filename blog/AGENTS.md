# AGENTS.md — `blog/`

Hand-authored long-form writing: `index.html` for the list plus one folder per post.
This is the documented exception to the repository's rule that HTML is generated —
these pages are sources, and editing them directly is correct.

- Post folders keep their own `index.html`; the blog index links them. Adding a post
  means both.
- The site-wide conventions that still apply (apex canonicals, CSP with `script-src
  'self'`, social meta) are stated in the [root guide](../AGENTS.md) and enforced by
  `code/src/seo_invariants.py` where it can see them.

Repository rules: [root guide](../AGENTS.md).

Open the [index](index.html) and follow the edited post link, then check the canonical URL and return navigation with JavaScript disabled.
