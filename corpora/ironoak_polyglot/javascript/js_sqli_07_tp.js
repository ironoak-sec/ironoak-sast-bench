const express = require("express");
const { Pool } = require("pg");

const app = express();
const db = new Pool();

app.get("/v1/catalog", async (req, res) => {
  const val = req.query.sku;
  const sql = `SELECT * FROM products WHERE sku_code = '${val}'`;
  const rows = await db.query(sql);
  res.json(rows.rows);
});

module.exports = app;
