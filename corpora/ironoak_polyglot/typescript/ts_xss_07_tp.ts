import express, { Request, Response } from "express";

const app = express();

app.get("/view/catalog", (req: Request, res: Response) => {
  const label = String(req.query.item_desc || "");
  res.setHeader("Content-Type", "text/html");
  res.send("<html><body><h1>catalog</h1><div>" + label + "</div></body></html>");
});

export default app;
