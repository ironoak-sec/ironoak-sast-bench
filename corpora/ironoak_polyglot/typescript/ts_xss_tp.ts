import express, { Request, Response } from "express";
const app = express();
app.get("/greet", (req: Request, res: Response) => {
  res.send("<h1>" + String(req.query.name || "") + "</h1>");
});
export default app;
