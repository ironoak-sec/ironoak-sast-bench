const express = require("express");
const { Pool } = require("pg");

const app = express();
const db = new Pool();

app.get("/v1/webhooks", async (req, res) => {
  const val = req.query.hook;
  const sql = `SELECT * FROM webhook_logs WHERE hook_name = '${val}'`;
  const rows = await db.query(sql);
  res.json(rows.rows);
});

module.exports = app;
