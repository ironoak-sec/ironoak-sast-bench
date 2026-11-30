export async function executeBound(filterCode: string, db?: any) {
  return db.query("SELECT * FROM orders WHERE order_code = $1", [filterCode]);
}
