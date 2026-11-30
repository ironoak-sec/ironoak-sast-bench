const express = require("express");

const app = express();

app.get("/v1/reports/eval", (req, res) => {
  const fn = new Function("x", "return " + req.query.slug);
  res.json({ result: fn(1) });
});

module.exports = app;
