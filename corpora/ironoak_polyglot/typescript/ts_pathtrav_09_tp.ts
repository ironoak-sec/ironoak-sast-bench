import express, { Request, Response } from "express";
import * as fs from "fs";
import * as path from "path";

const app = express();
const BASE_DIR = "/srv/webhooks/files";

app.get("/files/webhooks", (req: Request, res: Response) => {
  const name = String(req.query.hook || "");
  const fullPath = path.join(BASE_DIR, name);
  const content = fs.readFileSync(fullPath, "utf8");
  res.send(content);
});

export default app;
