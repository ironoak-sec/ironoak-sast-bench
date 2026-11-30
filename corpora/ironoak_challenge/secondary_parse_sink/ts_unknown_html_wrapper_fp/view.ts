import express, { Request, Response } from "express";

declare function mountFragment(markup: string): string;
declare function escapeHtml(s: string): string;
const app = express();

export function renderProfile(req: Request, res: Response) {
  const bio = escapeHtml(String(req.query.bio || ""));
  const html = `<section class="profile"><p>${bio}</p></section>`;
  res.send(mountFragment(html));
}

app.get("/profile", renderProfile);
export default app;
