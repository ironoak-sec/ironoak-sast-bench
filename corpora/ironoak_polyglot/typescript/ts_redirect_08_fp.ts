import express, { Request, Response } from "express";

const app = express();
const ROUTES: Record<string, string> = {
  home: "/sessions",
  list: "/sessions/all",
};

app.get("/go/sessions", (req: Request, res: Response) => {
  const key = String(req.query.sid || "home");
  res.redirect(ROUTES[key] || "/sessions");
});

export default app;
