import express, { Request, Response } from "express";

const app = express();

app.get("/view/reports", (req: Request, res: Response) => {
  const label = String(req.query.summary_html || "");
  res.setHeader("Content-Type", "text/html");
  res.send("<html><body><h1>reports</h1><div>" + label + "</div></body></html>");
});

export default app;
