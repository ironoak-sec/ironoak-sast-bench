import { executeRaw } from "./repo";

export async function fetchOrderByCode(code: string) {
  const cleaned = code.trim();
  return executeRaw(cleaned);
}
