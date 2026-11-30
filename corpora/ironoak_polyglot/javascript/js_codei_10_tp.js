const express = require("express");

const app = express();

app.get("/v1/devices/eval", (req, res) => {
  const fn = new Function("x", "return " + req.query.serial);
  res.json({ result: fn(1) });
});

module.exports = app;
