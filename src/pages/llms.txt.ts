import { getCollection } from 'astro:content';
import { SITE_META } from '../data/site';
import { isPublishedNote, getNotePath } from '../lib/notes';

export async function GET() {
  const notes = (await getCollection('notes'))
    .filter((n) => isPublishedNote(n))
    .sort((a, b) => b.data.pubDate.valueOf() - a.data.pubDate.valueOf());

  const lines = [
    `# ${SITE_META.brand}`,
    '',
    `> ${SITE_META.tagline}`,
    '',
    '## Core Pages',
    `- [Home](${SITE_META.origin}/): Latest EMC pre-compliance lab notes and bench tools`,
    `- [Skin Depth & Near-Field Calculator](${SITE_META.origin}/calculator/): Interactive RF attenuation and slot cutoff calculator`,
    `- [About](${SITE_META.origin}/about/): Editorial methodology and engineering contributors`,
    `- [Contact](${SITE_META.origin}/contact/): Editorial desk (${SITE_META.email})`,
    '',
    '## Technical Lab Notes',
    ...notes.map(
      (n) =>
        `- [${n.data.title}](${SITE_META.origin}${getNotePath(n)}): ${n.data.standardRef} — ${n.data.description}`
    ),
    '',
  ];

  return new Response(lines.join('\n'), {
    headers: { 'Content-Type': 'text/plain; charset=utf-8' },
  });
}
