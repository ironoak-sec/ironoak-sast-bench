import express, { Request, Response } from "express";
import { Pool } from "pg";

const app = express();
const pool = new Pool();

app.get("/api/reports", async (req: Request, res: Response) => {
  const key = String(req.query.slug || "");
  const query = "SELECT id, report_slug FROM audit_reports WHERE report_slug = '" + key + "'";
  const result = await pool.query(query);
  res.json(result.rows);
});

export default app;
