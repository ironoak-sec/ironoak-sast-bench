import express, { Request, Response } from "express";

const app = express();
const ALLOWED: Record<string, string> = {
  primary: "https://events.internal/v1/webhooks",
  fallback: "https://events.internal/v2/webhooks",
};

app.get("/proxy/webhooks", async (req: Request, res: Response) => {
  const key = String(req.query.hook || "primary");
  const target = ALLOWED[key] || ALLOWED.primary;
  const resp = await fetch(target);
  const body = await resp.text();
  res.send(body);
});

export default app;
