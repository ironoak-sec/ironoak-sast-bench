import { executeBound } from "./repo";

export async function fetchOrderByCode(code: string) {
  return executeBound(code.trim());
}
