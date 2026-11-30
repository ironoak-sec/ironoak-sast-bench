import express, { Request, Response } from "express";
import { execSync } from "child_process";

const app = express();

export function checkHost(req: Request, res: Response): void {
  const host = String(req.query.host || "").trim().toLowerCase();
  res.send(execSync("nslookup " + host).toString());
}

app.get("/diag/host", checkHost);
export default app;
