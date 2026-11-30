const express = require("express");
const fs = require("fs");
const path = require("path");

const app = express();

app.get("/v1/users/download", (req, res) => {
  const f = req.query.user;
  const target = path.join("/var/data/users", f);
  res.send(fs.readFileSync(target, "utf8"));
});

module.exports = app;
