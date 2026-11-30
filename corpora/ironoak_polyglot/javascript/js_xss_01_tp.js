const express = require("express");

const app = express();

app.get("/v1/orders/preview", (req, res) => {
  const text = req.query.customer_ref;
  res.send("<div class='orders'>" + text + "</div>");
});

module.exports = app;
