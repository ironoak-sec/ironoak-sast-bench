import express, { Request, Response } from "express";

const app = express();

app.get("/view/orders", (req: Request, res: Response) => {
  const label = String(req.query.customer_ref || "");
  res.setHeader("Content-Type", "text/html");
  res.send("<html><body><h1>orders</h1><div>" + label + "</div></body></html>");
});

export default app;
