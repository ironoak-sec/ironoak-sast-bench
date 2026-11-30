import express, { Request, Response } from "express";
import { Pool } from "pg";

const app = express();
const pool = new Pool();

app.get("/api/catalog", async (req: Request, res: Response) => {
  const key = String(req.query.sku || "");
  const result = await pool.query(
    "SELECT id, sku_code FROM products WHERE sku_code = $1",
    [key]
  );
  res.json(result.rows);
});

export default app;
