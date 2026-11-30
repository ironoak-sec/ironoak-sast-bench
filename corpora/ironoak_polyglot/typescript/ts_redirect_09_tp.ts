import express, { Request, Response } from "express";

const app = express();

app.get("/go/webhooks", (req: Request, res: Response) => {
  const nextUrl = String(req.query.hook || "/");
  res.redirect(nextUrl);
});

export default app;
