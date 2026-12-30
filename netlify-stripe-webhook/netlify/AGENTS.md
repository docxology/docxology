# AGENTS.md — `netlify-stripe-webhook/netlify/`

The Netlify side of the webhook service: `functions/` holds the deployed handler(s).
Configuration for the site is the service's `../netlify.toml`.

- Deploys happen from Netlify, not from this repository's CI: a merged change here is
  not a deployed change until Netlify builds it.
- The [validation workflow](../../.github/workflows/validate.yml) exercises the handler with Node.

Repository rules: [root guide](../../AGENTS.md).

Verify the configured functions directory in [netlify.toml](../netlify.toml) and follow [the service runbook](../README.md) for deployment.
