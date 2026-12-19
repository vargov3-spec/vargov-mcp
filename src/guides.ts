import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { DATA_DIR, LANGS, normalizeCode, type Lang } from './data.js';

type Mode = 'free' | 'frame' | 'chain' | 'ribbon' | 'jelly' | 'fixed' | 'archive' | 'individual' | 'catalog';
type ModelGuide = {
  code: string;
  mode: Mode;
  lang: Lang;
  url: string;
  steps: string[];
  handoff: { next: string; brief: string; pro: string };
  authorExample?: { url?: string; variants: number };
  sizes?: { available: string[]; suggested: string[] };
  minPlanMm?: number;
  productMm?: { length: number; width: number; height: number };
};
type Topic = 'specifications' | 'pro';
type ProjectGuide = { lang: 'ru' | 'en'; title: string; url: string; steps: string[]; checks: string[] };
interface Snapshot {
  models: Record<string, ModelGuide>;
  specifications?: ProjectGuide;
  pro?: ProjectGuide;
}

// Avoid loading all eight languages for a conversation in one language.
const cache = new Map<Lang, Snapshot>();
function snapshot(lang: Lang): Snapshot {
  const locale = LANGS.includes(lang) ? lang : 'en';
  let data = cache.get(locale);
  if (!data) {
    data = JSON.parse(readFileSync(join(DATA_DIR, 'guides-' + locale + '.json'), 'utf8')) as Snapshot;
    cache.set(locale, data);
  }
  return data;
}

export function configurationGuide(code: string, lang: Lang = 'en'): ModelGuide | null {
  const models = snapshot(lang).models;
  const sku = normalizeCode(code);
  return Object.hasOwn(models, sku) ? models[sku] : null;
}

export function projectGuide(topic: Topic, lang: Lang = 'en'): ProjectGuide {
  const guide = snapshot(lang === 'ru' ? 'ru' : 'en')[topic];
  if (!guide?.steps?.length) throw new Error('Missing project guide');
  return guide;
}

export function guideCounts() {
  const models = Object.values(snapshot('en').models);
  const count = (mode: Mode) => models.filter(g => g.mode === mode).length;
  return { in_configurator: models.length - count('catalog'), author_layouts_only: count('archive'),
    individual_in_configurator: count('individual'), catalogue_only: count('catalog') };
}
