const express = require("express");

const app = express();

app.get("/v1/catalog/preview", (req, res) => {
  const text = req.query.item_desc;
  res.send("<div class='catalog'>" + text + "</div>");
});

module.exports = app;
