import express, { Request, Response } from "express";

const app = express();

app.get("/view/sessions", (req: Request, res: Response) => {
  const label = String(req.query.client_label || "");
  res.setHeader("Content-Type", "text/html");
  res.send("<html><body><h1>sessions</h1><div>" + label + "</div></body></html>");
});

export default app;
