import express, { Request, Response } from "express";
import { exec } from "child_process";
const app = express();
app.get("/dig", (req: Request, res: Response) => {
  exec("dig +short " + String(req.query.host || ""), (_e, out) => res.send(out));
});
export default app;
