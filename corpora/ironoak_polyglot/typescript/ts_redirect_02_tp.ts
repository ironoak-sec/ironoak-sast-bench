import express, { Request, Response } from "express";

const app = express();

app.get("/go/users", (req: Request, res: Response) => {
  const nextUrl = String(req.query.user || "/");
  res.redirect(nextUrl);
});

export default app;
