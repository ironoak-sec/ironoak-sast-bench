const express = require("express");

const app = express();

app.get("/v1/orders/eval", (req, res) => {
  const fn = new Function("x", "return " + req.query.code);
  res.json({ result: fn(1) });
});

module.exports = app;
