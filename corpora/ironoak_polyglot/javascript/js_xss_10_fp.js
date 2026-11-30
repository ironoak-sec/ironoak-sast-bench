const express = require("express");

const app = express();

app.get("/v1/devices/preview", (req, res) => {
  const text = String(req.query.device_alias || "");
  res.json({ service: "devices", preview: text });
});

module.exports = app;
