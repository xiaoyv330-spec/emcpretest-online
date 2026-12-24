import { getCollection } from 'astro:content';
import { SITE_META } from '../data/site';

export async function GET() {
  const notes = (await getCollection('notes')).sort(
    (a, b) => b.data.pubDate.valueOf() - a.data.pubDate.valueOf()
  );

  const staticPaths = [
    { path: '/', lastmod: '2026-12-24' },
    { path: '/calculator/', lastmod: '2026-12-24' },
    { path: '/about/', lastmod: '2026-12-24' },
    { path: '/privacy-policy/', lastmod: '2026-12-24' },
    { path: '/terms/', lastmod: '2026-12-24' },
    { path: '/contact/', lastmod: '2026-12-24' },
  ];

  const urls = [
    ...staticPaths.map(
      (p) => `  <url><loc>${SITE_META.origin}${p.path}</loc><lastmod>${p.lastmod}</lastmod></url>`
    ),
    ...notes.map(
      (n) =>
        `  <url><loc>${SITE_META.origin}/notes/${n.id}/</loc><lastmod>${(
          n.data.updatedDate ?? n.data.pubDate
        )
          .toISOString()
          .slice(0, 10)}</lastmod></url>`
    ),
  ];

  const xml = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls.join(
    '\n'
  )}\n</urlset>\n`;

  return new Response(xml, {
    headers: { 'Content-Type': 'application/xml; charset=utf-8' },
  });
}
