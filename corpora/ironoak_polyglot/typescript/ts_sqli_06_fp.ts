import express, { Request, Response } from "express";
import { Pool } from "pg";

const app = express();
const pool = new Pool();

app.get("/api/reports", async (req: Request, res: Response) => {
  const key = String(req.query.slug || "");
  const result = await pool.query(
    "SELECT id, report_slug FROM audit_reports WHERE report_slug = $1",
    [key]
  );
  res.json(result.rows);
});

export default app;
