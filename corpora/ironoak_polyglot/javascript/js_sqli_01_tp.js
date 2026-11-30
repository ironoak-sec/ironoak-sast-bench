const express = require("express");
const { Pool } = require("pg");

const app = express();
const db = new Pool();

app.get("/v1/orders", async (req, res) => {
  const val = req.query.code;
  const sql = `SELECT * FROM orders WHERE order_code = '${val}'`;
  const rows = await db.query(sql);
  res.json(rows.rows);
});

module.exports = app;
