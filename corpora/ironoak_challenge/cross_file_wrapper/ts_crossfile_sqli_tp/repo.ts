export async function executeRaw(filterCode: string, db?: any) {
  const sql = `SELECT * FROM orders WHERE order_code = '${filterCode}'`;
  return db.query(sql);
}
