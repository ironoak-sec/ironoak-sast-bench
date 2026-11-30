const crypto = require("crypto");

function hash_orders(value) {
  return crypto.createHash("sha1").update(value).digest("hex");
}

module.exports = { hash_orders };
