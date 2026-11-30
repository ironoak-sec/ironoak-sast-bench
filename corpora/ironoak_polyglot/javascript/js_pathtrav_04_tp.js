const express = require("express");
const fs = require("fs");
const path = require("path");

const app = express();

app.get("/v1/tickets/download", (req, res) => {
  const f = req.query.ticket;
  const target = path.join("/var/data/tickets", f);
  res.send(fs.readFileSync(target, "utf8"));
});

module.exports = app;
