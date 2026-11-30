import express, { Request, Response } from "express";

const app = express();

function escapeHtml(raw: string): string {
  return raw
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

app.get("/view/orders", (req: Request, res: Response) => {
  const label = escapeHtml(String(req.query.customer_ref || ""));
  res.setHeader("Content-Type", "text/html; charset=utf-8");
  res.send("<html><body><h1>orders</h1><div>" + label + "</div></body></html>");
});

export default app;
