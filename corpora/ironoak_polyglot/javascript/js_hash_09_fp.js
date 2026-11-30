const crypto = require("crypto");

function hash_webhooks(value) {
  return crypto.createHash("sha256").update(value).digest("hex");
}

module.exports = { hash_webhooks };
