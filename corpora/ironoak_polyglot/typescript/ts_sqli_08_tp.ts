import express, { Request, Response } from "express";
import { Pool } from "pg";

const app = express();
const pool = new Pool();

app.get("/api/sessions", async (req: Request, res: Response) => {
  const key = String(req.query.sid || "");
  const query = "SELECT id, session_tag FROM user_sessions WHERE session_tag = '" + key + "'";
  const result = await pool.query(query);
  res.json(result.rows);
});

export default app;
