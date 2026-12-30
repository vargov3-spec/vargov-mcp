import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { z } from 'zod';
import { DATA_DIR, LANGS, normalizeCode } from './data.js';
import { configurationGuide } from './guides.js';

export const photoSchema = z.object({
  code: z.string().trim().min(1).max(20),
  lang: z.enum(LANGS).optional(),
  photo: z.string().trim().regex(/^[A-Za-z0-9_-]{1,64}$/).optional().describe('Exact photo ID as a string, including leading zeros and suffixes'),
}).strict();

type Listing = { slug: string; sky: boolean; image: string };
const market: Record<string, Listing> = JSON.parse(readFileSync(join(DATA_DIR, 'photo-listings.json'), 'utf8'));

export function photoListing(input: z.infer<typeof photoSchema>) {
  const req = photoSchema.parse(input);
  const code = normalizeCode(req.code), lang = req.lang ?? 'en';
  if (!configurationGuide(code, lang)) return { error: 'Unknown article. Use the exact code and suffix.', code };
  const base = { code, lang };
  if (!req.photo) {
    const prefix = code + '/';
    const photoIds = Object.keys(market).filter(id => id.startsWith(prefix)).map(id => id.slice(prefix.length));
    return { ...base, status: 'photo_ids', photoIds };
  }
  const id = code + '/' + req.photo;
  if (!Object.hasOwn(market, id)) return { ...base, photo: req.photo, status: 'no_exact_photo' };
  const item = market[id];
  const host = lang === 'ru' ? 'https://configurator.vargov.ru' : 'https://vargov.design';
  const path = '/3dmodels/show/' + item.slug;
  const threeDdd = 'https://3ddd.ru' + path;
  const threeDsky = item.sky ? 'https://3dsky.org' + path : undefined;
  return {
    ...base, status: 'exact_photo', photo: req.photo, imageUrl: host + item.image,
    listing: lang === 'ru' ? threeDdd : threeDsky ?? threeDdd,
    threeDdd, ...(threeDsky ? { threeDsky } : {}),
    notice: lang === 'ru' ? 'Модель на площадке относится к этой фотографии и отделке.' : 'This marketplace listing matches this photo and finish.',
  };
}
