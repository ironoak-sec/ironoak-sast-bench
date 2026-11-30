const express = require("express");
const fs = require("fs");
const path = require("path");

const app = express();
const ROOT_DIR = path.resolve("/var/data/reports");

app.get("/v1/reports/download", (req, res) => {
  const safe = path.basename(String(req.query.slug || ""));
  const target = path.resolve(ROOT_DIR, safe);
  if (!target.startsWith(ROOT_DIR + path.sep)) {
    return res.status(403).end();
  }
  res.send(fs.readFileSync(target, "utf8"));
});

module.exports = app;
