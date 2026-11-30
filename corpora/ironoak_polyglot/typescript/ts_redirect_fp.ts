import express, { Request, Response } from "express";
const app = express();
const ROUTES: Record<string, string> = { home: "/home" };
app.get("/go", (req: Request, res: Response) => {
  res.redirect(ROUTES[String(req.query.next || "home")] || "/home");
});
export default app;
