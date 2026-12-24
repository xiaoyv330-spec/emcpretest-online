import rss from '@astrojs/rss';
import { getCollection } from 'astro:content';
import { SITE_META } from '../data/site';

export async function GET(context: { site: URL }) {
  const notes = (await getCollection('notes')).sort(
    (a, b) => b.data.pubDate.valueOf() - a.data.pubDate.valueOf()
  );

  return rss({
    title: SITE_META.brand,
    description: SITE_META.tagline,
    site: context.site ?? SITE_META.origin,
    items: notes.map((n) => ({
      title: n.data.title,
      pubDate: n.data.pubDate,
      description: n.data.description,
      link: `/notes/${n.id}/`,
    })),
  });
}
