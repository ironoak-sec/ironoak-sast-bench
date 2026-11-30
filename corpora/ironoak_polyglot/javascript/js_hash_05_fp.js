const crypto = require("crypto");

function hash_shipments(value) {
  return crypto.createHash("sha256").update(value).digest("hex");
}

module.exports = { hash_shipments };
