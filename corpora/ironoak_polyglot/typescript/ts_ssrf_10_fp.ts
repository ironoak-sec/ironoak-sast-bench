import express, { Request, Response } from "express";

const app = express();
const ALLOWED: Record<string, string> = {
  primary: "https://telemetry.internal/v1/devices",
  fallback: "https://telemetry.internal/v2/devices",
};

app.get("/proxy/devices", async (req: Request, res: Response) => {
  const key = String(req.query.serial || "primary");
  const target = ALLOWED[key] || ALLOWED.primary;
  const resp = await fetch(target);
  const body = await resp.text();
  res.send(body);
});

export default app;
