import express, { Request, Response } from "express";

const app = express();
const ALLOWED: Record<string, string> = {
  primary: "https://identity.internal/v1/users",
  fallback: "https://identity.internal/v2/users",
};

app.get("/proxy/users", async (req: Request, res: Response) => {
  const key = String(req.query.user || "primary");
  const target = ALLOWED[key] || ALLOWED.primary;
  const resp = await fetch(target);
  const body = await resp.text();
  res.send(body);
});

export default app;
