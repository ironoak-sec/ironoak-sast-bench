import express, { Request, Response } from "express";

const app = express();
const ROUTES: Record<string, string> = {
  home: "/orders",
  list: "/orders/all",
};

app.get("/go/orders", (req: Request, res: Response) => {
  const key = String(req.query.code || "home");
  res.redirect(ROUTES[key] || "/orders");
});

export default app;
