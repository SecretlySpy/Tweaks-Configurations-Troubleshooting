import { getCollection, type CollectionEntry } from 'astro:content';
import { guideHref, guides } from './guide-data';

export type CompanionEntry = CollectionEntry<'companions'>;

const publishedById = new Map(
  guides.filter(({ publicStatus }) => publicStatus === 'published').map((guide) => [guide.id, guide]),
);

export const companions = (await getCollection('companions'))
  .sort((left, right) => left.data.title.localeCompare(right.data.title));

for (const { id, data } of companions) {
  if (data.guide && !publishedById.has(data.guide)) {
    throw new Error(`Companion "${id}" must refer to a published guide.`);
  }
}

export function companionHref(entry: CompanionEntry): string {
  const guide = entry.data.guide ? publishedById.get(entry.data.guide) : undefined;
  return guide ? `${guideHref(guide)}#companion-${entry.id}` : `/reference/${entry.id}/`;
}

export function sourceFileHref(path: string): string {
  return 'https://github.com/SecretlySpy/Tweaks-Configurations-Troubleshooting/blob/main/'
    + path.split('/').map(encodeURIComponent).join('/');
}
