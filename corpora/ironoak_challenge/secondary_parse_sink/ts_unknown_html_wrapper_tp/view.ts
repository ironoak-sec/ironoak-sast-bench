import express, { Request, Response } from "express";

declare function mountFragment(markup: string): string;
const app = express();

export function renderProfile(req: Request, res: Response) {
  const bio = String(req.query.bio || "");
  const html = `<section class="profile"><p>${bio}</p></section>`;
  res.send(mountFragment(html));
}

app.get("/profile", renderProfile);
export default app;
