import express, { Request, Response } from "express";
import { Pool } from "pg";

const app = express();
const pool = new Pool();

app.get("/api/shipments", async (req: Request, res: Response) => {
  const key = String(req.query.track || "");
  const result = await pool.query(
    "SELECT id, tracking_id FROM shipments WHERE tracking_id = $1",
    [key]
  );
  res.json(result.rows);
});

export default app;
