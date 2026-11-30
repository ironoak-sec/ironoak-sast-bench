import express, { Request, Response } from "express";

const app = express();
const ROUTES: Record<string, string> = {
  home: "/shipments",
  list: "/shipments/all",
};

app.get("/go/shipments", (req: Request, res: Response) => {
  const key = String(req.query.track || "home");
  res.redirect(ROUTES[key] || "/shipments");
});

export default app;
