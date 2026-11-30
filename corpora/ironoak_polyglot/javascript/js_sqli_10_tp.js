const express = require("express");
const { Pool } = require("pg");

const app = express();
const db = new Pool();

app.get("/v1/devices", async (req, res) => {
  const val = req.query.serial;
  const sql = `SELECT * FROM fleet_devices WHERE serial_no = '${val}'`;
  const rows = await db.query(sql);
  res.json(rows.rows);
});

module.exports = app;
