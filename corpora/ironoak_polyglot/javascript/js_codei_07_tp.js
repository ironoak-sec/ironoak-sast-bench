const express = require("express");

const app = express();

app.get("/v1/catalog/eval", (req, res) => {
  const fn = new Function("x", "return " + req.query.sku);
  res.json({ result: fn(1) });
});

module.exports = app;
