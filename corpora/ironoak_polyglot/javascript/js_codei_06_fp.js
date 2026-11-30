const express = require("express");

const app = express();
const OPS = { double: (x) => x * 2, inc: (x) => x + 1 };

app.get("/v1/reports/eval", (req, res) => {
  const op = OPS[String(req.query.slug || "inc")] || OPS.inc;
  res.json({ result: op(1) });
});

module.exports = app;
