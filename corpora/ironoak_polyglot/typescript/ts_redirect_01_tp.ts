import express, { Request, Response } from "express";

const app = express();

app.get("/go/orders", (req: Request, res: Response) => {
  const nextUrl = String(req.query.code || "/");
  res.redirect(nextUrl);
});

export default app;
