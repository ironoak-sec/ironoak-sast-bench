const express = require("express");
const { Pool } = require("pg");

const app = express();
const db = new Pool();

app.get("/v1/shipments", async (req, res) => {
  const val = req.query.track;
  const sql = `SELECT * FROM shipments WHERE tracking_id = '${val}'`;
  const rows = await db.query(sql);
  res.json(rows.rows);
});

module.exports = app;
