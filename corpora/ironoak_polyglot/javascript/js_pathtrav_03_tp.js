const express = require("express");
const fs = require("fs");
const path = require("path");

const app = express();

app.get("/v1/invoices/download", (req, res) => {
  const f = req.query.inv;
  const target = path.join("/var/data/invoices", f);
  res.send(fs.readFileSync(target, "utf8"));
});

module.exports = app;
