"""Regression coverage for the Stripe webhook signature contract."""

import shutil
import subprocess
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[2]
HANDLER = ROOT / "netlify-stripe-webhook/netlify/functions/stripe-webhook.js"


def test_signature_accepts_any_matching_v1_during_secret_rotation():
    node = shutil.which("node")
    if node is None:
        pytest.skip("Node.js is unavailable")

    script = r"""
const assert = require("assert");
const crypto = require("crypto");
const { handler } = require(process.argv[1]);

const now = Math.floor(Date.now() / 1000);
const body = JSON.stringify({
  id: "evt_test",
  type: "checkout.session.completed",
  data: { object: { id: "cs_test" } },
});
const current = "whsec_NEW";
const old = "whsec_OLD";
process.env.STRIPE_WEBHOOK_SECRET = current;

function sign(secret, timestamp = now) {
  return crypto.createHmac("sha256", secret).update(`${timestamp}.${body}`).digest("hex");
}

async function call(signature) {
  return handler({
    httpMethod: "POST",
    headers: { "stripe-signature": signature },
    body,
    isBase64Encoded: false,
  });
}

(async () => {
  const currentSignature = sign(current);
  const oldSignature = sign(old);
  for (const signature of [
    `t=${now},v1=${currentSignature}`,
    `t=${now},v1=${currentSignature},v1=${oldSignature}`,
    `t=${now},v1=${oldSignature},v1=${currentSignature}`,
  ]) {
    assert.equal((await call(signature)).statusCode, 200);
  }
  assert.equal((await call(`t=${now},v1=${sign("whsec_WRONG")}`)).statusCode, 400);
  assert.equal((await call(`t=${now - 301},v1=${currentSignature}`)).statusCode, 400);
  assert.equal((await call(`t=NaN,v1=${currentSignature}`)).statusCode, 400);
})().catch((error) => {
  console.error(error);
  process.exit(1);
});
"""

    result = subprocess.run(
        [node, "-e", script, str(HANDLER)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert result.returncode == 0, result.stderr
