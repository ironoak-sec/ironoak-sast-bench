import express, { Request, Response } from "express";

const app = express();

app.get("/go/shipments", (req: Request, res: Response) => {
  const nextUrl = String(req.query.track || "/");
  res.redirect(nextUrl);
});

export default app;
