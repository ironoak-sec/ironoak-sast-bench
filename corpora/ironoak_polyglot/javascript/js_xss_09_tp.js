const express = require("express");

const app = express();

app.get("/v1/webhooks/preview", (req, res) => {
  const text = req.query.payload_note;
  res.send("<div class='webhooks'>" + text + "</div>");
});

module.exports = app;
