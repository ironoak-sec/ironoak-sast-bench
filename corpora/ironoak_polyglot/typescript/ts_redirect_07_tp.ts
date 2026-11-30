import express, { Request, Response } from "express";

const app = express();

app.get("/go/catalog", (req: Request, res: Response) => {
  const nextUrl = String(req.query.sku || "/");
  res.redirect(nextUrl);
});

export default app;
