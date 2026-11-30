import express, { Request, Response } from "express";

const app = express();
const ROUTES: Record<string, string> = {
  home: "/webhooks",
  list: "/webhooks/all",
};

app.get("/go/webhooks", (req: Request, res: Response) => {
  const key = String(req.query.hook || "home");
  res.redirect(ROUTES[key] || "/webhooks");
});

export default app;
