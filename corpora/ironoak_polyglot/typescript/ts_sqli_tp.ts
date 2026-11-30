import express, { Request, Response } from "express";
import { Pool } from "pg";
const app = express(); const pool = new Pool();
app.get("/orders", async (req: Request, res: Response) => {
  const r = await pool.query("SELECT * FROM orders WHERE code = '" + String(req.query.code || "") + "'");
  res.json(r.rows);
});
export default app;
