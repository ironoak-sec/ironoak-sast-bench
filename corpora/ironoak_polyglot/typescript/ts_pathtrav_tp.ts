import express, { Request, Response } from "express";
import * as fs from "fs";
import * as path from "path";
const app = express();
app.get("/doc", (req: Request, res: Response) => {
  res.send(fs.readFileSync(path.join("/srv/docs", String(req.query.f || "")), "utf8"));
});
export default app;
