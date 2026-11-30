const express = require("express");
const { Pool } = require("pg");

const app = express();
const db = new Pool();

app.get("/v1/sessions", async (req, res) => {
  const val = req.query.sid;
  const sql = `SELECT * FROM user_sessions WHERE session_tag = '${val}'`;
  const rows = await db.query(sql);
  res.json(rows.rows);
});

module.exports = app;
