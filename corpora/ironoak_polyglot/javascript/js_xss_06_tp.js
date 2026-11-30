const express = require("express");

const app = express();

app.get("/v1/reports/preview", (req, res) => {
  const text = req.query.summary_html;
  res.send("<div class='reports'>" + text + "</div>");
});

module.exports = app;
