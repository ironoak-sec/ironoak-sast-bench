const express = require("express");
const { Pool } = require("pg");

const app = express();
const db = new Pool();

app.get("/v1/sessions", async (req, res) => {
  const val = String(req.query.sid || "");
  const rows = await db.query("SELECT * FROM user_sessions WHERE session_tag = $1", [val]);
  res.json(rows.rows);
});

module.exports = app;
