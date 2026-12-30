# AGENTS.md — `netlify-stripe-webhook/`

The repository's only server-side component: a small Netlify service that receives
Stripe webhook events. The public site stays static GitHub Pages by design — no
server-side execution there — so this service exists separately, with its own
`netlify.toml`, function, and public page.

- Its secrets (the Stripe signing material) live in Netlify's configuration, never in
  the repository; nothing here should need a credential to be read.
- The service [runbook](README.md) covers deployment and local checks.

Repository rules: [root guide](../AGENTS.md).

Reproduce the [handler tests](tests/stripe-webhook.test.js) locally. Distinguish a passing test from evidence of a Netlify deployment.
