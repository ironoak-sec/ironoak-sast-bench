const express = require("express");

const app = express();
const OPS = { double: (x) => x * 2, inc: (x) => x + 1 };

app.get("/v1/sessions/eval", (req, res) => {
  const op = OPS[String(req.query.sid || "inc")] || OPS.inc;
  res.json({ result: op(1) });
});

module.exports = app;
