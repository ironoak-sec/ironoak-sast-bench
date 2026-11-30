import express, { Request, Response } from "express";
import { Pool } from "pg";

const app = express();
const pool = new Pool();

app.get("/api/webhooks", async (req: Request, res: Response) => {
  const key = String(req.query.hook || "");
  const query = "SELECT id, hook_name FROM webhook_logs WHERE hook_name = '" + key + "'";
  const result = await pool.query(query);
  res.json(result.rows);
});

export default app;
