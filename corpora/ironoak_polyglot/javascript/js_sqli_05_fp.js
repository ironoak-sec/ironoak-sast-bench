const express = require("express");
const { Pool } = require("pg");

const app = express();
const db = new Pool();

app.get("/v1/shipments", async (req, res) => {
  const val = String(req.query.track || "");
  const rows = await db.query("SELECT * FROM shipments WHERE tracking_id = $1", [val]);
  res.json(rows.rows);
});

module.exports = app;
