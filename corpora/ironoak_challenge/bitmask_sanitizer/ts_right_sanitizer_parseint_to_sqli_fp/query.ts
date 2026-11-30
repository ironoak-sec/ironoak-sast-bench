export function loadItem(req: any, db: any) {
  const id = Number.parseInt(req.query.id, 10);
  if (!Number.isFinite(id)) return null;
  return db.query(`SELECT * FROM items WHERE id = ${id}`);
}
