import express, { Request, Response } from "express";

const app = express();

app.get("/go/sessions", (req: Request, res: Response) => {
  const nextUrl = String(req.query.sid || "/");
  res.redirect(nextUrl);
});

export default app;
