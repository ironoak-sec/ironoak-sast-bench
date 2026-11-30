import express, { Request, Response } from "express";

const app = express();

app.get("/proxy/catalog", async (req: Request, res: Response) => {
  const upstream = String(req.query.sku || "");
  const resp = await fetch(upstream);
  const body = await resp.text();
  res.send(body);
});

export default app;
