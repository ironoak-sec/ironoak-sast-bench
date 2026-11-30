import express, { Request, Response } from "express";

const app = express();

app.get("/go/tickets", (req: Request, res: Response) => {
  const nextUrl = String(req.query.ticket || "/");
  res.redirect(nextUrl);
});

export default app;
