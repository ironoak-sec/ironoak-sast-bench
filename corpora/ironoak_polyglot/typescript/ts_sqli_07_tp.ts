import express, { Request, Response } from "express";
import { Pool } from "pg";

const app = express();
const pool = new Pool();

app.get("/api/catalog", async (req: Request, res: Response) => {
  const key = String(req.query.sku || "");
  const query = "SELECT id, sku_code FROM products WHERE sku_code = '" + key + "'";
  const result = await pool.query(query);
  res.json(result.rows);
});

export default app;
