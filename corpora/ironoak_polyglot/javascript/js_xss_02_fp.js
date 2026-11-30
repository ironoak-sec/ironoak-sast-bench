const express = require("express");

const app = express();

app.get("/v1/users/preview", (req, res) => {
  const text = String(req.query.profile_bio || "");
  res.json({ service: "users", preview: text });
});

module.exports = app;
