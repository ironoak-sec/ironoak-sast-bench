import express, { Request, Response } from "express";

const app = express();

app.get("/view/invoices", (req: Request, res: Response) => {
  const label = String(req.query.memo_text || "");
  res.setHeader("Content-Type", "text/html");
  res.send("<html><body><h1>invoices</h1><div>" + label + "</div></body></html>");
});

export default app;
