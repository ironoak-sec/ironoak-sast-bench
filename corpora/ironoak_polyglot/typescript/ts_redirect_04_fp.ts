import express, { Request, Response } from "express";

const app = express();
const ROUTES: Record<string, string> = {
  home: "/tickets",
  list: "/tickets/all",
};

app.get("/go/tickets", (req: Request, res: Response) => {
  const key = String(req.query.ticket || "home");
  res.redirect(ROUTES[key] || "/tickets");
});

export default app;
