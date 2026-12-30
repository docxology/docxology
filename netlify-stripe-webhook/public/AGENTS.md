# AGENTS.md — `netlify-stripe-webhook/public/`

The service's public static page (`index.html`) — what a browser sees if it visits the
webhook service's own hostname. It is not part of the main site.

- Hand-maintained; no generator writes it.
- Nothing tests it and it is not in the main site's validation scope.

Repository rules: [root guide](../../AGENTS.md).

Open the public entry point after deployment and inspect its content. Keep all credentials in the service environment.
