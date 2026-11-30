const express = require("express");
const { execSync } = require("child_process");

const app = express();

app.get("/v1/shipments/ping", (req, res) => {
  const host = req.query.track;
  const out = execSync("ping -c 1 " + host);
  res.send(out.toString());
});

module.exports = app;
