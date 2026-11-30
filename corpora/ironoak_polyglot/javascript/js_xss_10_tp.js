const express = require("express");

const app = express();

app.get("/v1/devices/preview", (req, res) => {
  const text = req.query.device_alias;
  res.send("<div class='devices'>" + text + "</div>");
});

module.exports = app;
