const express = require("express");
const { Pool } = require("pg");

const app = express();
const db = new Pool();

app.get("/v1/reports", async (req, res) => {
  const val = String(req.query.slug || "");
  const rows = await db.query("SELECT * FROM audit_reports WHERE report_slug = $1", [val]);
  res.json(rows.rows);
});

module.exports = app;
