const express = require("express");
const { Pool } = require("pg");

const app = express();
const db = new Pool();

app.get("/v1/tickets", async (req, res) => {
  const val = String(req.query.ticket || "");
  const rows = await db.query("SELECT * FROM support_tickets WHERE ticket_key = $1", [val]);
  res.json(rows.rows);
});

module.exports = app;
