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

app.get("/view/invoices", (req: Request, res: Response) => {
  const label = escapeHtml(String(req.query.memo_text || ""));
  res.setHeader("Content-Type", "text/html; charset=utf-8");
  res.send("<html><body><h1>invoices</h1><div>" + label + "</div></body></html>");
});

export default app;
