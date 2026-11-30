import express, { Request, Response } from "express";

const app = express();

app.get("/go/devices", (req: Request, res: Response) => {
  const nextUrl = String(req.query.serial || "/");
  res.redirect(nextUrl);
});

export default app;
