import express, { Request, Response } from "express";

const app = express();

app.get("/view/shipments", (req: Request, res: Response) => {
  const label = String(req.query.delivery_note || "");
  res.setHeader("Content-Type", "text/html");
  res.send("<html><body><h1>shipments</h1><div>" + label + "</div></body></html>");
});

export default app;
