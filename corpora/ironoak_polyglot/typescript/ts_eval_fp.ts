import express, { Request, Response } from "express";
const app = express();
app.get("/calc", (req: Request, res: Response) => {
  const n = Number.parseInt(String(req.query.e || "0"), 10);
  res.json({ v: Number.isFinite(n) ? n * 2 : 0 });
});
export default app;
