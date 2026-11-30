import express, { Request, Response } from "express";
import { Pool } from "pg";

const app = express();
const pool = new Pool();

app.get("/api/invoices", async (req: Request, res: Response) => {
  const key = String(req.query.inv || "");
  const query = "SELECT id, invoice_no FROM invoices WHERE invoice_no = '" + key + "'";
  const result = await pool.query(query);
  res.json(result.rows);
});

export default app;
