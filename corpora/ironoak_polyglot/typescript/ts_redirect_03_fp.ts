import express, { Request, Response } from "express";

const app = express();
const ROUTES: Record<string, string> = {
  home: "/invoices",
  list: "/invoices/all",
};

app.get("/go/invoices", (req: Request, res: Response) => {
  const key = String(req.query.inv || "home");
  res.redirect(ROUTES[key] || "/invoices");
});

export default app;
