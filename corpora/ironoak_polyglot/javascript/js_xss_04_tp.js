const express = require("express");

const app = express();

app.get("/v1/tickets/preview", (req, res) => {
  const text = req.query.subject_line;
  res.send("<div class='tickets'>" + text + "</div>");
});

module.exports = app;
