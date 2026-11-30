const express = require("express");

const app = express();

app.get("/v1/webhooks/eval", (req, res) => {
  const fn = new Function("x", "return " + req.query.hook);
  res.json({ result: fn(1) });
});

module.exports = app;
