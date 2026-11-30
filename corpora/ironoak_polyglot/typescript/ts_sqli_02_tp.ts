import express, { Request, Response } from "express";
import { Pool } from "pg";

const app = express();
const pool = new Pool();

app.get("/api/users", async (req: Request, res: Response) => {
  const key = String(req.query.user || "");
  const query = "SELECT id, username FROM accounts WHERE username = '" + key + "'";
  const result = await pool.query(query);
  res.json(result.rows);
});

export default app;
