import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const notes = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/notes' }),
  schema: z.object({
    title: z.string().min(48).max(68),
    seoTitle: z.string().min(30).max(60),
    description: z.string().min(100).max(175),
    pubDate: z.coerce.date(),
    updatedDate: z.coerce.date(),
    authorId: z.string(),
    category: z.string(),
    standardRef: z.string(),
    takeaway: z.string(),
    customPath: z.string().optional(),
    chartImage: z.string(),
    ogImage: z.string(),
    chartAlt: z.string(),
    figcaption: z.string(),
    related: z.array(z.string()).default([]),
    faqs: z.array(
      z.object({
        q: z.string(),
        a: z.string(),
      })
    ).min(2).max(5),
    citations: z.array(
      z.object({
        code: z.string(),
        title: z.string(),
        publisher: z.string(),
        url: z.string().url(),
      })
    ).min(1),
  }),
});

export const collections = { notes };
