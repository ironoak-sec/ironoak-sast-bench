const crypto = require("crypto");

function hash_catalog(value) {
  return crypto.createHash("sha256").update(value).digest("hex");
}

module.exports = { hash_catalog };
