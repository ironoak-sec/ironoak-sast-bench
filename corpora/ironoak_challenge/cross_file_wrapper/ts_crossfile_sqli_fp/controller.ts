import express, { Request, Response } from "express";
import { fetchOrderByCode } from "./service";

const app = express();

export async function handleOrder(req: Request, res: Response) {
  const code = String(req.query.code || "");
  const rows = await fetchOrderByCode(code);
  res.json(rows);
}

app.get("/orders", handleOrder);
export default app;
