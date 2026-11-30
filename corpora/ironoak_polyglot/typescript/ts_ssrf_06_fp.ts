import express, { Request, Response } from "express";

const app = express();
const ALLOWED: Record<string, string> = {
  primary: "https://analytics.internal/v1/reports",
  fallback: "https://analytics.internal/v2/reports",
};

app.get("/proxy/reports", async (req: Request, res: Response) => {
  const key = String(req.query.slug || "primary");
  const target = ALLOWED[key] || ALLOWED.primary;
  const resp = await fetch(target);
  const body = await resp.text();
  res.send(body);
});

export default app;
