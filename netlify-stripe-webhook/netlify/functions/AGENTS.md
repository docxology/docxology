# AGENTS.md — `netlify-stripe-webhook/netlify/functions/`

The webhook handler (`stripe-webhook.js`): the code that receives Stripe events for the
service.

Verify signing and error handling before deploying. Keep signing material in Netlify configuration and out of source and logs. Follow [repository rules](../../../AGENTS.md).

Run `node --test netlify-stripe-webhook/tests/stripe-webhook.test.js` from the repository root. Review [the test cases](../../tests/stripe-webhook.test.js) for handling of invalid requests.
