import express, { Request, Response } from "express";

const app = express();
const ROUTES: Record<string, string> = {
  home: "/reports",
  list: "/reports/all",
};

app.get("/go/reports", (req: Request, res: Response) => {
  const key = String(req.query.slug || "home");
  res.redirect(ROUTES[key] || "/reports");
});

export default app;
