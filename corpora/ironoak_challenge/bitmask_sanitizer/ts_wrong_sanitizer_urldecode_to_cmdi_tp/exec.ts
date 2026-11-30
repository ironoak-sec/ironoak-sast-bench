import { execSync } from "child_process";

export function checkHost(req: any): string {
  const host = String(req.query.host || "").trim().toLowerCase();
  return execSync("nslookup " + host).toString();
}
