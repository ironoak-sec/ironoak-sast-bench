const express = require("express");
const fs = require("fs");
const path = require("path");

const app = express();

app.get("/v1/orders/download", (req, res) => {
  const f = req.query.code;
  const target = path.join("/var/data/orders", f);
  res.send(fs.readFileSync(target, "utf8"));
});

module.exports = app;
