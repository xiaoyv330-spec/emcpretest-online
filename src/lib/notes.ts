import type { CollectionEntry } from 'astro:content';

export function isPublishedNote(entry: CollectionEntry<'notes'>, now = new Date()): boolean {
  if (process.env.PREVIEW_FUTURE === '1') {
    return true;
  }
  return entry.data.pubDate.valueOf() <= now.valueOf();
}

export function getNotePath(entry: CollectionEntry<'notes'>): string {
  if (entry.data.customPath) {
    return entry.data.customPath.endsWith('/') ? entry.data.customPath : `${entry.data.customPath}/`;
  }
  return `/notes/${entry.id}/`;
}
