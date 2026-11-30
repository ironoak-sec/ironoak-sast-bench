import express, { Request, Response } from "express";

const app = express();

app.get("/calc/users", (req: Request, res: Response) => {
  const expr = String(req.query.user || "0");
  const out = eval("(" + expr + ")");
  res.json({ value: out });
});

export default app;
