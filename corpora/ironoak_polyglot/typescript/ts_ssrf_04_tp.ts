import express, { Request, Response } from "express";

const app = express();

app.get("/proxy/tickets", async (req: Request, res: Response) => {
  const upstream = String(req.query.ticket || "");
  const resp = await fetch(upstream);
  const body = await resp.text();
  res.send(body);
});

export default app;
