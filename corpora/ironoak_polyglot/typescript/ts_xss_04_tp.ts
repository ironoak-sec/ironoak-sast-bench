import express, { Request, Response } from "express";

const app = express();

app.get("/view/tickets", (req: Request, res: Response) => {
  const label = String(req.query.subject_line || "");
  res.setHeader("Content-Type", "text/html");
  res.send("<html><body><h1>tickets</h1><div>" + label + "</div></body></html>");
});

export default app;
