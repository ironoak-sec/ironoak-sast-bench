import { Pool } from "pg";

const pool = new Pool();

export async function executeBound(filterCode: string) {
  return pool.query("SELECT * FROM orders WHERE order_code = $1", [filterCode]);
}
