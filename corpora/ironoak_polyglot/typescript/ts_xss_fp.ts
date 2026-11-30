import express, { Request, Response } from "express";
const app = express();
app.get("/greet", (req: Request, res: Response) => {
  res.json({ name: String(req.query.name || "") });
});
export default app;
