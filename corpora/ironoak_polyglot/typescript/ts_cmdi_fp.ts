import express, { Request, Response } from "express";
import { execFile } from "child_process";
const app = express();
app.get("/dig", (req: Request, res: Response) => {
  const h = String(req.query.host || "");
  if (!/^[a-zA-Z0-9.-]+$/.test(h)) { res.status(400).end(); return; }
  execFile("/usr/bin/dig", ["+short", h], { shell: false }, (_e, out) => res.send(out));
});
export default app;
