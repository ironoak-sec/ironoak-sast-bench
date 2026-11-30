const express = require("express");

const app = express();

app.get("/v1/invoices/eval", (req, res) => {
  const fn = new Function("x", "return " + req.query.inv);
  res.json({ result: fn(1) });
});

module.exports = app;
