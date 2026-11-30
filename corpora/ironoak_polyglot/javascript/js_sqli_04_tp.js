const express = require("express");
const { Pool } = require("pg");

const app = express();
const db = new Pool();

app.get("/v1/tickets", async (req, res) => {
  const val = req.query.ticket;
  const sql = `SELECT * FROM support_tickets WHERE ticket_key = '${val}'`;
  const rows = await db.query(sql);
  res.json(rows.rows);
});

module.exports = app;
