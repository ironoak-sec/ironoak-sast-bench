const express = require("express");
const { execFileSync } = require("child_process");

const app = express();

app.get("/v1/shipments/ping", (req, res) => {
  const host = String(req.query.track || "");
  if (!/^[a-zA-Z0-9.-]+$/.test(host)) {
    return res.status(400).send("invalid");
  }
  const out = execFileSync("/sbin/ping", ["-c", "1", host], { shell: false });
  res.send(out.toString());
});

module.exports = app;
