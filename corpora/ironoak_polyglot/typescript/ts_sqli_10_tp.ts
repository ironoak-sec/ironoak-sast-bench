import express, { Request, Response } from "express";
import { Pool } from "pg";

const app = express();
const pool = new Pool();

app.get("/api/devices", async (req: Request, res: Response) => {
  const key = String(req.query.serial || "");
  const query = "SELECT id, serial_no FROM fleet_devices WHERE serial_no = '" + key + "'";
  const result = await pool.query(query);
  res.json(result.rows);
});

export default app;
