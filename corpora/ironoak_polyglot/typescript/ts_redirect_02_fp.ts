import express, { Request, Response } from "express";

const app = express();
const ROUTES: Record<string, string> = {
  home: "/users",
  list: "/users/all",
};

app.get("/go/users", (req: Request, res: Response) => {
  const key = String(req.query.user || "home");
  res.redirect(ROUTES[key] || "/users");
});

export default app;
