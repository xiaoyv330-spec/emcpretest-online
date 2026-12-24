import { getCollection } from 'astro:content';
import { SITE_META } from '../data/site';
import { isPublishedNote, getNotePath } from '../lib/notes';

export async function GET() {
  const notes = (await getCollection('notes'))
    .filter((n) => isPublishedNote(n))
    .sort((a, b) => b.data.pubDate.valueOf() - a.data.pubDate.valueOf());

  const staticPaths = Object.entries(SITE_META.corePagesLastmod).map(([path, lastmod]) => ({
    path,
    lastmod,
  }));

  const urls = [
    ...staticPaths.map(
      (p) => `  <url><loc>${SITE_META.origin}${p.path}</loc><lastmod>${p.lastmod}</lastmod></url>`
    ),
    ...notes.map(
      (n) =>
        `  <url><loc>${SITE_META.origin}${getNotePath(n)}</loc><lastmod>${n.data.updatedDate.toISOString().replace('.000Z', 'Z')}</lastmod></url>`
    ),
  ];

  const xml = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls.join(
    '\n'
  )}\n</urlset>\n`;

  return new Response(xml, {
    headers: { 'Content-Type': 'application/xml; charset=utf-8' },
  });
}
