import express, { Request, Response } from "express";
import * as fs from "fs";
import * as path from "path";

const app = express();
const BASE_DIR = "/srv/devices/files";

app.get("/files/devices", (req: Request, res: Response) => {
  const name = String(req.query.serial || "");
  const fullPath = path.join(BASE_DIR, name);
  const content = fs.readFileSync(fullPath, "utf8");
  res.send(content);
});

export default app;
