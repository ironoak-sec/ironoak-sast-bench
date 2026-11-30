const express = require("express");
const { Pool } = require("pg");

const app = express();
const db = new Pool();

app.get("/v1/devices", async (req, res) => {
  const val = String(req.query.serial || "");
  const rows = await db.query("SELECT * FROM fleet_devices WHERE serial_no = $1", [val]);
  res.json(rows.rows);
});

module.exports = app;
