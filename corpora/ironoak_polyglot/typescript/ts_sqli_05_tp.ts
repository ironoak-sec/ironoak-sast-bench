import express, { Request, Response } from "express";
import { Pool } from "pg";

const app = express();
const pool = new Pool();

app.get("/api/shipments", async (req: Request, res: Response) => {
  const key = String(req.query.track || "");
  const query = "SELECT id, tracking_id FROM shipments WHERE tracking_id = '" + key + "'";
  const result = await pool.query(query);
  res.json(result.rows);
});

export default app;
