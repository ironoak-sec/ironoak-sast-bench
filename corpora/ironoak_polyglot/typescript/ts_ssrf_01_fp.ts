import express, { Request, Response } from "express";

const app = express();
const ALLOWED: Record<string, string> = {
  primary: "https://billing.internal/v1/orders",
  fallback: "https://billing.internal/v2/orders",
};

app.get("/proxy/orders", async (req: Request, res: Response) => {
  const key = String(req.query.code || "primary");
  const target = ALLOWED[key] || ALLOWED.primary;
  const resp = await fetch(target);
  const body = await resp.text();
  res.send(body);
});

export default app;
