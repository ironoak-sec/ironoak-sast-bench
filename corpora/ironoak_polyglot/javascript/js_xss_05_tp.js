const express = require("express");

const app = express();

app.get("/v1/shipments/preview", (req, res) => {
  const text = req.query.delivery_note;
  res.send("<div class='shipments'>" + text + "</div>");
});

module.exports = app;
