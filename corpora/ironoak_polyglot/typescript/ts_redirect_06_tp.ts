import express, { Request, Response } from "express";

const app = express();

app.get("/go/reports", (req: Request, res: Response) => {
  const nextUrl = String(req.query.slug || "/");
  res.redirect(nextUrl);
});

export default app;
