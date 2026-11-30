const express = require("express");

const app = express();

app.get("/v1/reports/preview", (req, res) => {
  const text = String(req.query.summary_html || "");
  res.json({ service: "reports", preview: text });
});

module.exports = app;
