const express = require("express");
const { Pool } = require("pg");

const app = express();
const db = new Pool();

app.get("/v1/users", async (req, res) => {
  const val = String(req.query.user || "");
  const rows = await db.query("SELECT * FROM accounts WHERE username = $1", [val]);
  res.json(rows.rows);
});

module.exports = app;
