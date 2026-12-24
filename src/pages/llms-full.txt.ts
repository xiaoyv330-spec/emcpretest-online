import { getCollection } from 'astro:content';
import { SITE_META } from '../data/site';
import { isPublishedNote, getNotePath } from '../lib/notes';

export async function GET() {
  const notes = (await getCollection('notes'))
    .filter((n) => isPublishedNote(n))
    .sort((a, b) => b.data.pubDate.valueOf() - a.data.pubDate.valueOf());

  const sections = notes.map((n) => {
    const cleanBody = (n.body ?? '')
      .replace(/<[^>]+>/g, ' ')
      .replace(/\s+/g, ' ')
      .trim();
    return [
      `## ${n.data.title}`,
      `URL: ${SITE_META.origin}${getNotePath(n)}`,
      `Standard: ${n.data.standardRef}`,
      `Published: ${n.data.pubDate.toISOString()}`,
      `Key Takeaway: ${n.data.takeaway}`,
      '',
      cleanBody,
      '',
      '---',
      '',
    ].join('\n');
  });

  const fullText = [
    `# ${SITE_META.brand} — Full Technical Corpus`,
    `Origin: ${SITE_META.origin}`,
    '',
    ...sections,
  ].join('\n');

  return new Response(fullText, {
    headers: { 'Content-Type': 'text/plain; charset=utf-8' },
  });
}
