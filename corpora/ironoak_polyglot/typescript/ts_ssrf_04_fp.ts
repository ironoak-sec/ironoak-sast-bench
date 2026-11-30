import express, { Request, Response } from "express";

const app = express();
const ALLOWED: Record<string, string> = {
  primary: "https://helpdesk.internal/v1/tickets",
  fallback: "https://helpdesk.internal/v2/tickets",
};

app.get("/proxy/tickets", async (req: Request, res: Response) => {
  const key = String(req.query.ticket || "primary");
  const target = ALLOWED[key] || ALLOWED.primary;
  const resp = await fetch(target);
  const body = await resp.text();
  res.send(body);
});

export default app;
