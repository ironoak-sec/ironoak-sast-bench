import express, { Request, Response } from "express";

const app = express();

app.get("/calc/tickets", (req: Request, res: Response) => {
  const expr = String(req.query.ticket || "0");
  const out = eval("(" + expr + ")");
  res.json({ value: out });
});

export default app;
