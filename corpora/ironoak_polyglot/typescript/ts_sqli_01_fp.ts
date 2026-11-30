import express, { Request, Response } from "express";
import { Pool } from "pg";

const app = express();
const pool = new Pool();

app.get("/api/orders", async (req: Request, res: Response) => {
  const key = String(req.query.code || "");
  const result = await pool.query(
    "SELECT id, order_code FROM orders WHERE order_code = $1",
    [key]
  );
  res.json(result.rows);
});

export default app;
