const express = require("express");
const fs = require("fs");
const path = require("path");

const app = express();

app.get("/v1/reports/download", (req, res) => {
  const f = req.query.slug;
  const target = path.join("/var/data/reports", f);
  res.send(fs.readFileSync(target, "utf8"));
});

module.exports = app;
