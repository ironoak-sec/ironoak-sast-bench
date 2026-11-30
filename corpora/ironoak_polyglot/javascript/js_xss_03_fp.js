const express = require("express");

const app = express();

app.get("/v1/invoices/preview", (req, res) => {
  const text = String(req.query.memo_text || "");
  res.json({ service: "invoices", preview: text });
});

module.exports = app;
