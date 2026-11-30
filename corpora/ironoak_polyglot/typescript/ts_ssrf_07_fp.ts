import express, { Request, Response } from "express";

const app = express();
const ALLOWED: Record<string, string> = {
  primary: "https://catalog.internal/v1/catalog",
  fallback: "https://catalog.internal/v2/catalog",
};

app.get("/proxy/catalog", async (req: Request, res: Response) => {
  const key = String(req.query.sku || "primary");
  const target = ALLOWED[key] || ALLOWED.primary;
  const resp = await fetch(target);
  const body = await resp.text();
  res.send(body);
});

export default app;
