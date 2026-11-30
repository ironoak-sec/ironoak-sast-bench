import express, { Request, Response } from "express";
import { Pool } from "pg";

const app = express();
const pool = new Pool();

app.get("/api/tickets", async (req: Request, res: Response) => {
  const key = String(req.query.ticket || "");
  const result = await pool.query(
    "SELECT id, ticket_key FROM support_tickets WHERE ticket_key = $1",
    [key]
  );
  res.json(result.rows);
});

export default app;
