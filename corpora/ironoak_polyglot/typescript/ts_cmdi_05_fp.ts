import express, { Request, Response } from "express";
import { execFile } from "child_process";

const app = express();

app.get("/ops/shipments/diag", (req: Request, res: Response) => {
  const target = String(req.query.track || "");
  if (!/^[a-zA-Z0-9.-]{1,64}$/.test(target)) {
    res.status(400).send("invalid");
    return;
  }
  execFile("/usr/bin/dig", ["+short", target], { shell: false }, (err, stdout) => {
    if (err) {
      res.status(500).send("error");
      return;
    }
    res.type("text/plain").send(stdout);
  });
});

export default app;
