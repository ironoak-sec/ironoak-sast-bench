import express, { Request, Response } from "express";

const app = express();
const ALLOWED: Record<string, string> = {
  primary: "https://logistics.internal/v1/shipments",
  fallback: "https://logistics.internal/v2/shipments",
};

app.get("/proxy/shipments", async (req: Request, res: Response) => {
  const key = String(req.query.track || "primary");
  const target = ALLOWED[key] || ALLOWED.primary;
  const resp = await fetch(target);
  const body = await resp.text();
  res.send(body);
});

export default app;
