const express = require("express");
const { Pool } = require("pg");

const app = express();
const db = new Pool();

app.get("/v1/webhooks", async (req, res) => {
  const val = String(req.query.hook || "");
  const rows = await db.query("SELECT * FROM webhook_logs WHERE hook_name = $1", [val]);
  res.json(rows.rows);
});

module.exports = app;
