const express = require("express");
const fs = require("fs");
const path = require("path");

const app = express();

app.get("/v1/webhooks/download", (req, res) => {
  const f = req.query.hook;
  const target = path.join("/var/data/webhooks", f);
  res.send(fs.readFileSync(target, "utf8"));
});

module.exports = app;
