import express, { Request, Response } from "express";
import { Pool } from "pg";

const app = express();
const pool = new Pool();

export async function loadItem(req: Request, res: Response) {
  const id = Number.parseInt(String(req.query.id || ""), 10);
  if (!Number.isFinite(id)) {
    res.status(400).end();
    return;
  }
  const result = await pool.query(`SELECT * FROM items WHERE id = ${id}`);
  res.json(result.rows);
}

app.get("/items", loadItem);
export default app;
