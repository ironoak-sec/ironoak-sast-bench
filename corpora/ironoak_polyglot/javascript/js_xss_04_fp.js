const express = require("express");

const app = express();

app.get("/v1/tickets/preview", (req, res) => {
  const text = String(req.query.subject_line || "");
  res.json({ service: "tickets", preview: text });
});

module.exports = app;
