import express, { Request, Response } from "express";

const app = express();
const ROUTES: Record<string, string> = {
  home: "/catalog",
  list: "/catalog/all",
};

app.get("/go/catalog", (req: Request, res: Response) => {
  const key = String(req.query.sku || "home");
  res.redirect(ROUTES[key] || "/catalog");
});

export default app;
