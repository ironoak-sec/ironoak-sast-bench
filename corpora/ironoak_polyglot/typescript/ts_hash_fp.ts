import * as crypto from "crypto";
export function hashPwSafe(pw: string, salt: Buffer): string { return crypto.scryptSync(pw, salt, 32).toString("hex"); }
