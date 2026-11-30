const express = require("express");

const app = express();

app.get("/v1/shipments/preview", (req, res) => {
  const text = String(req.query.delivery_note || "");
  res.json({ service: "shipments", preview: text });
});

module.exports = app;
