import express, { Request, Response } from "express";
const app = express();
const MAP: Record<string, string> = { a: "https://svc.internal/a" };
app.get("/proxy", async (req: Request, res: Response) => {
  const r = await fetch(MAP[String(req.query.id || "a")] || MAP.a);
  res.send(await r.text());
});
export default app;
