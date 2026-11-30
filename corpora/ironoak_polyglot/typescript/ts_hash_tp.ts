import * as crypto from "crypto";
export function hashPw(pw: string): string { return crypto.createHash("md5").update(pw).digest("hex"); }
