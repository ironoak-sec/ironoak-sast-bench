declare function mountFragment(markup: string): void;

export function renderProfile(req: any) {
  const bio: string = req.query.bio;
  const html = `<section class="profile"><p>${bio}</p></section>`;
  mountFragment(html);
}
