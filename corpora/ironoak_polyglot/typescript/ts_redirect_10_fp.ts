import express, { Request, Response } from "express";

const app = express();
const ROUTES: Record<string, string> = {
  home: "/devices",
  list: "/devices/all",
};

app.get("/go/devices", (req: Request, res: Response) => {
  const key = String(req.query.serial || "home");
  res.redirect(ROUTES[key] || "/devices");
});

export default app;
