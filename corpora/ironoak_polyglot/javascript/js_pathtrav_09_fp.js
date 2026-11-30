const express = require("express");
const fs = require("fs");
const path = require("path");

const app = express();
const ROOT_DIR = path.resolve("/var/data/webhooks");

app.get("/v1/webhooks/download", (req, res) => {
  const safe = path.basename(String(req.query.hook || ""));
  const target = path.resolve(ROOT_DIR, safe);
  if (!target.startsWith(ROOT_DIR + path.sep)) {
    return res.status(403).end();
  }
  res.send(fs.readFileSync(target, "utf8"));
});

module.exports = app;
