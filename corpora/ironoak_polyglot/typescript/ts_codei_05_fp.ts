import express, { Request, Response } from "express";

const app = express();

app.get("/calc/shipments", (req: Request, res: Response) => {
  const raw = String(req.query.track || "0");
  const num = Number.parseInt(raw, 10);
  if (!Number.isFinite(num)) {
    res.status(400).json({ error: "bad_number" });
    return;
  }
  res.json({ value: num * 2 });
});

export default app;
