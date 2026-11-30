const crypto = require("crypto");

function hash_devices(value) {
  return crypto.createHash("sha1").update(value).digest("hex");
}

module.exports = { hash_devices };
