import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';
import { docsSchema, i18nSchema } from '@astrojs/starlight/schema';
import { z } from 'astro/zod';

export const collections = {
  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),
  companions: defineCollection({
    loader: glob({ base: './src/content/companions', pattern: '*.md' }),
    schema: z.object({
      title: z.string(),
      description: z.string(),
      guide: z.string().optional(),
      sources: z.array(z.string()).min(1),
      keywords: z.array(z.string()).default([]),
      platforms: z.array(z.enum(['windows', 'linux', 'android'])).default([]),
      category: z.enum(['tweaks', 'application-setup', 'troubleshooting']).optional(),
    }),
  }),
  // Register Starlight's optional translation collection even when no custom
  // locale files exist, which keeps collection discovery explicit and quiet.
  i18n: defineCollection({ loader: i18nLoader(), schema: i18nSchema() }),
};

