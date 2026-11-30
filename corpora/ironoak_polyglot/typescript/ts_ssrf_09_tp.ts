import express, { Request, Response } from "express";

const app = express();

app.get("/proxy/webhooks", async (req: Request, res: Response) => {
  const upstream = String(req.query.hook || "");
  const resp = await fetch(upstream);
  const body = await resp.text();
  res.send(body);
});

export default app;
