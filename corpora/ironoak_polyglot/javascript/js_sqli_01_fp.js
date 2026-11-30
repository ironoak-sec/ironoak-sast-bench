const express = require("express");
const { Pool } = require("pg");

const app = express();
const db = new Pool();

app.get("/v1/orders", async (req, res) => {
  const val = String(req.query.code || "");
  const rows = await db.query("SELECT * FROM orders WHERE order_code = $1", [val]);
  res.json(rows.rows);
});

module.exports = app;
