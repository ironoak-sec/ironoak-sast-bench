const express = require("express");

const app = express();

app.get("/v1/orders/preview", (req, res) => {
  const text = String(req.query.customer_ref || "");
  res.json({ service: "orders", preview: text });
});

module.exports = app;
