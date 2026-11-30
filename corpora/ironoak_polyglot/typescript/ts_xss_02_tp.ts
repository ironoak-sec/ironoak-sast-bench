import express, { Request, Response } from "express";

const app = express();

app.get("/view/users", (req: Request, res: Response) => {
  const label = String(req.query.profile_bio || "");
  res.setHeader("Content-Type", "text/html");
  res.send("<html><body><h1>users</h1><div>" + label + "</div></body></html>");
});

export default app;
