import { fetchOrderByCode } from "./service";

export async function handleOrder(req: any, res: any) {
  const code: string = req.query.code;
  const rows = await fetchOrderByCode(code);
  res.json(rows);
}
