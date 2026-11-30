const express = require("express");

const app = express();

app.get("/v1/webhooks/preview", (req, res) => {
  const text = String(req.query.payload_note || "");
  res.json({ service: "webhooks", preview: text });
});

module.exports = app;
