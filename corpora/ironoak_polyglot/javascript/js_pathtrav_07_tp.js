const express = require("express");
const fs = require("fs");
const path = require("path");

const app = express();

app.get("/v1/catalog/download", (req, res) => {
  const f = req.query.sku;
  const target = path.join("/var/data/catalog", f);
  res.send(fs.readFileSync(target, "utf8"));
});

module.exports = app;
