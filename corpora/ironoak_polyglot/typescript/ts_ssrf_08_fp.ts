import express, { Request, Response } from "express";

const app = express();
const ALLOWED: Record<string, string> = {
  primary: "https://auth.internal/v1/sessions",
  fallback: "https://auth.internal/v2/sessions",
};

app.get("/proxy/sessions", async (req: Request, res: Response) => {
  const key = String(req.query.sid || "primary");
  const target = ALLOWED[key] || ALLOWED.primary;
  const resp = await fetch(target);
  const body = await resp.text();
  res.send(body);
});

export default app;
