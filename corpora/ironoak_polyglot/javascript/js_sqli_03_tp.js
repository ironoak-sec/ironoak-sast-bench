const express = require("express");
const { Pool } = require("pg");

const app = express();
const db = new Pool();

app.get("/v1/invoices", async (req, res) => {
  const val = req.query.inv;
  const sql = `SELECT * FROM invoices WHERE invoice_no = '${val}'`;
  const rows = await db.query(sql);
  res.json(rows.rows);
});

module.exports = app;
