import express, { Request, Response } from "express";
const app = express();
app.get("/calc", (req: Request, res: Response) => {
  res.json({ v: eval("(" + String(req.query.e || "0") + ")") });
});
export default app;
