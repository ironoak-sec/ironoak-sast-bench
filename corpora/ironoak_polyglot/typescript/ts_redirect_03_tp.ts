import express, { Request, Response } from "express";

const app = express();

app.get("/go/invoices", (req: Request, res: Response) => {
  const nextUrl = String(req.query.inv || "/");
  res.redirect(nextUrl);
});

export default app;
