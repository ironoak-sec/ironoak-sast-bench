const express = require("express");
const fs = require("fs");
const path = require("path");

const app = express();

app.get("/v1/shipments/download", (req, res) => {
  const f = req.query.track;
  const target = path.join("/var/data/shipments", f);
  res.send(fs.readFileSync(target, "utf8"));
});

module.exports = app;
