const express = require("express");

const app = express();

app.get("/v1/users/preview", (req, res) => {
  const text = req.query.profile_bio;
  res.send("<div class='users'>" + text + "</div>");
});

module.exports = app;
