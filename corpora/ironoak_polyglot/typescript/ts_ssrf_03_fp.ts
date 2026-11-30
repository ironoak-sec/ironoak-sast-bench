import express, { Request, Response } from "express";

const app = express();
const ALLOWED: Record<string, string> = {
  primary: "https://ledger.internal/v1/invoices",
  fallback: "https://ledger.internal/v2/invoices",
};

app.get("/proxy/invoices", async (req: Request, res: Response) => {
  const key = String(req.query.inv || "primary");
  const target = ALLOWED[key] || ALLOWED.primary;
  const resp = await fetch(target);
  const body = await resp.text();
  res.send(body);
});

export default app;
