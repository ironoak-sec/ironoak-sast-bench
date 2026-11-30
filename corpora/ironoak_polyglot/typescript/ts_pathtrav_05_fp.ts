import express, { Request, Response } from "express";
import * as fs from "fs";
import * as path from "path";

const app = express();
const BASE_DIR = path.resolve("/srv/shipments/files");

app.get("/files/shipments", (req: Request, res: Response) => {
  const name = path.basename(String(req.query.track || ""));
  const resolved = path.resolve(BASE_DIR, name);
  if (!resolved.startsWith(BASE_DIR + path.sep)) {
    res.status(403).send("forbidden");
    return;
  }
  const content = fs.readFileSync(resolved, "utf8");
  res.send(content);
});

export default app;
