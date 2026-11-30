import express, { Request, Response } from "express";

const app = express();

app.get("/view/devices", (req: Request, res: Response) => {
  const label = String(req.query.device_alias || "");
  res.setHeader("Content-Type", "text/html");
  res.send("<html><body><h1>devices</h1><div>" + label + "</div></body></html>");
});

export default app;
