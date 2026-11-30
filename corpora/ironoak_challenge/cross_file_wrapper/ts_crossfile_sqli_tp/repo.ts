import { Pool } from "pg";

const pool = new Pool();

export async function executeRaw(filterCode: string) {
  const sql = `SELECT * FROM orders WHERE order_code = '${filterCode}'`;
  return pool.query(sql);
}
