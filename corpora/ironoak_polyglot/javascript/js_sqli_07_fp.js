const express = require("express");
const { Pool } = require("pg");

const app = express();
const db = new Pool();

app.get("/v1/catalog", async (req, res) => {
  const val = String(req.query.sku || "");
  const rows = await db.query("SELECT * FROM products WHERE sku_code = $1", [val]);
  res.json(rows.rows);
});

module.exports = app;
