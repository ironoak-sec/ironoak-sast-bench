const express = require("express");
const fs = require("fs");
const path = require("path");

const app = express();

app.get("/v1/sessions/download", (req, res) => {
  const f = req.query.sid;
  const target = path.join("/var/data/sessions", f);
  res.send(fs.readFileSync(target, "utf8"));
});

module.exports = app;
