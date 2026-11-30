const express = require("express");
const fs = require("fs");
const path = require("path");

const app = express();

app.get("/v1/devices/download", (req, res) => {
  const f = req.query.serial;
  const target = path.join("/var/data/devices", f);
  res.send(fs.readFileSync(target, "utf8"));
});

module.exports = app;
