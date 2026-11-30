import express, { Request, Response } from "express";
import { Pool } from "pg";

const app = express();
const pool = new Pool();

app.get("/api/sessions", async (req: Request, res: Response) => {
  const key = String(req.query.sid || "");
  const result = await pool.query(
    "SELECT id, session_tag FROM user_sessions WHERE session_tag = $1",
    [key]
  );
  res.json(result.rows);
});

export default app;
