const express = require("express");

const app = express();

app.get("/v1/sessions/preview", (req, res) => {
  const text = req.query.client_label;
  res.send("<div class='sessions'>" + text + "</div>");
});

module.exports = app;
