const express = require("express");

const app = express();

app.get("/v1/sessions/preview", (req, res) => {
  const text = String(req.query.client_label || "");
  res.json({ service: "sessions", preview: text });
});

module.exports = app;
