declare function mountFragment(markup: string): void;
declare function escapeHtml(s: string): string;

export function renderProfile(req: any) {
  const bio: string = escapeHtml(req.query.bio);
  const html = `<section class="profile"><p>${bio}</p></section>`;
  mountFragment(html);
}
