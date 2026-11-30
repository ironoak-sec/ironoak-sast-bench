const express = require("express");
const { Pool } = require("pg");

const app = express();
const db = new Pool();

app.get("/v1/invoices", async (req, res) => {
  const val = String(req.query.inv || "");
  const rows = await db.query("SELECT * FROM invoices WHERE invoice_no = $1", [val]);
  res.json(rows.rows);
});

module.exports = app;
