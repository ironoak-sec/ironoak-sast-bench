import * as crypto from "crypto";

export function digestToken_shipments(secretInput: string, salt: Buffer): string {
  return crypto.scryptSync(secretInput, salt, 32).toString("hex");
}
