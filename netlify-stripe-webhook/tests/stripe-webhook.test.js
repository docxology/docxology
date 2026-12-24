const test = require("node:test");
const assert = require("node:assert/strict");
const crypto = require("node:crypto");
const { handler } = require("../netlify/functions/stripe-webhook.js");

const SECRET = "whsec_test_secret";
const BODY = JSON.stringify({
  id: "evt_test",
  type: "checkout.session.completed",
  data: { object: { id: "cs_test" } },
});

function signature(timestamp, secret) {
  return crypto
    .createHmac("sha256", secret)
    .update(`${timestamp}.${BODY}`)
    .digest("hex");
}

function request(signatureHeader, body = BODY) {
  return {
    httpMethod: "POST",
    headers: signatureHeader ? { "stripe-signature": signatureHeader } : {},
    body,
    isBase64Encoded: false,
  };
}

test.beforeEach(() => {
  process.env.STRIPE_WEBHOOK_SECRET = SECRET;
});

test("accepts a single valid v1 signature", async () => {
  const now = Math.floor(Date.now() / 1000);
  const response = await handler(
    request(`t=${now},v1=${signature(now, SECRET)}`)
  );
  assert.equal(response.statusCode, 200);
});

test("accepts when any v1 matches, current first", async () => {
  const now = Math.floor(Date.now() / 1000);
  const current = signature(now, SECRET);
  const superseded = signature(now, "whsec_superseded");
  const response = await handler(
    request(`t=${now},v1=${current},v1=${superseded}`)
  );
  assert.equal(response.statusCode, 200);
});

test("accepts when any v1 matches, current last", async () => {
  const now = Math.floor(Date.now() / 1000);
  const current = signature(now, SECRET);
  const superseded = signature(now, "whsec_superseded");
  const response = await handler(
    request(`t=${now},v1=${superseded},v1=${current}`)
  );
  assert.equal(response.statusCode, 200);
});

test("rejects an invalid signature", async () => {
  const now = Math.floor(Date.now() / 1000);
  const response = await handler(
    request(`t=${now},v1=${"0".repeat(64)}`)
  );
  assert.equal(response.statusCode, 400);
});

test("rejects a timestamp outside the tolerance window", async () => {
  const stale = Math.floor(Date.now() / 1000) - 301;
  const response = await handler(
    request(`t=${stale},v1=${signature(stale, SECRET)}`)
  );
  assert.equal(response.statusCode, 400);
});

test("rejects a non-numeric timestamp", async () => {
  const response = await handler(
    request(`t=not-a-number,v1=${"0".repeat(64)}`)
  );
  assert.equal(response.statusCode, 400);
});

test("rejects a missing signature header", async () => {
  const response = await handler(request(null));
  assert.equal(response.statusCode, 400);
});
