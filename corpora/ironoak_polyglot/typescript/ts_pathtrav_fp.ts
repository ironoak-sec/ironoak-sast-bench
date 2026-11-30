import express, { Request, Response } from "express";
import * as fs from "fs";
import * as path from "path";
const app = express(); const BASE = path.resolve("/srv/docs");
app.get("/doc", (req: Request, res: Response) => {
  const p = path.resolve(BASE, path.basename(String(req.query.f || "")));
  if (!p.startsWith(BASE + path.sep)) { res.status(403).end(); return; }
  res.send(fs.readFileSync(p, "utf8"));
});
export default app;
