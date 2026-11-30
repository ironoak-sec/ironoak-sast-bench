const express = require("express");

const app = express();

app.get("/v1/invoices/preview", (req, res) => {
  const text = req.query.memo_text;
  res.send("<div class='invoices'>" + text + "</div>");
});

module.exports = app;
