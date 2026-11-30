const express = require("express");
const { Pool } = require("pg");

const app = express();
const db = new Pool();

app.get("/v1/reports", async (req, res) => {
  const val = req.query.slug;
  const sql = `SELECT * FROM audit_reports WHERE report_slug = '${val}'`;
  const rows = await db.query(sql);
  res.json(rows.rows);
});

module.exports = app;
