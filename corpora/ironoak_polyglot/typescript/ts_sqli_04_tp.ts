import express, { Request, Response } from "express";
import { Pool } from "pg";

const app = express();
const pool = new Pool();

app.get("/api/tickets", async (req: Request, res: Response) => {
  const key = String(req.query.ticket || "");
  const query = "SELECT id, ticket_key FROM support_tickets WHERE ticket_key = '" + key + "'";
  const result = await pool.query(query);
  res.json(result.rows);
});

export default app;
