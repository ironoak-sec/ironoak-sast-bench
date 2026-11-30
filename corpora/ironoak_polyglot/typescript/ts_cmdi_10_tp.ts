import express, { Request, Response } from "express";
import { exec } from "child_process";

const app = express();

app.get("/ops/devices/diag", (req: Request, res: Response) => {
  const target = String(req.query.serial || "");
  exec("dig +short " + target, (err, stdout) => {
    if (err) {
      res.status(500).send("error");
      return;
    }
    res.type("text/plain").send(stdout);
  });
});

export default app;
