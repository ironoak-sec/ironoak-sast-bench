import * as crypto from "crypto";

export function digestToken_orders(secretInput: string): string {
  return crypto.createHash("md5").update(secretInput).digest("hex");
}
