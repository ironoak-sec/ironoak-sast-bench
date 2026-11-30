import * as crypto from "crypto";

export function digestToken_tickets(secretInput: string): string {
  return crypto.createHash("md5").update(secretInput).digest("hex");
}
