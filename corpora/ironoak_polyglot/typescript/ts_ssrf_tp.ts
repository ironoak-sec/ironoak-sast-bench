import express, { Request, Response } from "express";
const app = express();
app.get("/proxy", async (req: Request, res: Response) => {
  const r = await fetch(String(req.query.url || ""));
  res.send(await r.text());
});
export default app;
