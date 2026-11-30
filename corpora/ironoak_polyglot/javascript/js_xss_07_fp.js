const express = require("express");

const app = express();

app.get("/v1/catalog/preview", (req, res) => {
  const text = String(req.query.item_desc || "");
  res.json({ service: "catalog", preview: text });
});

module.exports = app;
