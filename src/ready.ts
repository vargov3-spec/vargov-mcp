import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { z } from 'zod';
import { FORMS } from './catalog.js';
import { DATA_DIR, LANGS, normalizeCode } from './data.js';
import { configurationGuide } from './guides.js';

const distance = z.number().int().positive().max(50000).optional();
export const readySchema = z.object({
  code: z.string().trim().min(1).max(20),
  lang: z.enum(LANGS).optional(),
  photo: z.string().trim().regex(/^[A-Za-z0-9_-]{1,64}$/).optional().describe('Exact photo ID as a string, including leading zeros and suffixes'),
  lengthMm: distance, widthMm: distance, heightMm: distance, ceilingMm: distance, topMm: distance,
  form: z.enum(FORMS).optional(),
  density: z.enum(['airy', 'medium', 'dense']).optional(),
  sizes: z.array(z.string().trim().min(1).max(64)).min(1).max(24).optional(),
  orientation: z.enum(['vertical','horizontal','random']).optional(),
}).strict();

type Lookup = z.infer<typeof readySchema>;
interface Example {
  sku: string; code: string; mode?: string; url: string;
  lengthMm: number; widthMm: number; heightMm: number; ceilingMm: number; topMm: number;
  form: string | null; density: string | null; sizes: string[];
  elements: number; mounts: number; powerW: number | null; massKg: number;
  powerPending?: boolean; additionalG4?: number; ifcElementCount?: number;
  mix?: Array<{size:string; qty:number}>;
}
type Snapshot = {
  examples: Example[];
  market: Record<string, { slug: string; sky: boolean; image: string }>;
};
const data: Snapshot = JSON.parse(readFileSync(join(DATA_DIR, 'ready-3d.json'), 'utf8'));
const measures = ['lengthMm','widthMm','heightMm','ceilingMm','topMm'] as const;

function matches(item: Example, req: Lookup) {
  if (req.density && item.density !== req.density) return false;
  if (req.form && item.form !== req.form) return false;
  if (req.orientation && (new URL(item.url).searchParams.get('orient') ?? 'vertical') !== req.orientation) return false;
  if (req.sizes && (item.sizes.length !== req.sizes.length || item.sizes.some((size,i) => size !== req.sizes![i]))) return false;
  return measures.every(k => req[k] === undefined || item[k] === req[k]);
}

export function ready3D(input: Lookup) {
  const req = readySchema.parse(input);
  const code = normalizeCode(req.code), lang = req.lang ?? 'en';
  const guide = configurationGuide(code,lang);
  if (!guide) return { error: 'Unknown article. Use the exact code and suffix.', code };
  const host = lang === 'ru' ? 'https://configurator.vargov.ru' : 'https://vargov.design';
  const catalog = host + (lang === 'ru' ? '/3d/#' : '/3d/en.html#') + code;
  const hasMeasure = measures.some(k => req[k] !== undefined);
  const filtered = hasMeasure || !!(req.form || req.sizes || req.density || req.orientation);
  const base = { code, lang, catalog };
  if (req.photo) {
    if (filtered) return { error: 'Request a photo or a layout separately. An original photo does not establish a size match.', code };
    const id = code + '/' + req.photo;
    const item = Object.hasOwn(data.market,id) ? data.market[id] : null;
    if (!item) return { ...base, photo:req.photo, status:'no_exact_photo' };
    const url = '/3dmodels/show/' + item.slug;
    const threeDdd = 'https://3ddd.ru' + url;
    const threeDsky = item.sky ? 'https://3dsky.org' + url : undefined;
    return {
      ...base, status:'exact_photo', photo:req.photo, imageUrl:host + item.image,
      listing:lang === 'ru' ? threeDdd : threeDsky ?? threeDdd,
      threeDdd, ...(threeDsky ? { threeDsky } : {}),
      notice: lang === 'ru' ? 'Модель на площадке относится к этой фотографии и отделке.' : 'This marketplace listing matches this photo and finish.',
    };
  }
  const candidates = data.examples.filter(x => x.sku === code && guide.mode === (x.mode ?? 'free'));
  const complete = measures.every(k => req[k] !== undefined) && req.sizes && req.form && req.density;
  const examples = candidates.filter(x => !filtered || (!x.mode && (!hasMeasure || complete) && matches(x,req)))
    .map(({url, ...item}) => {
      const prefix = host + '/3d/files/' + code + '-' + (item.mode ?? item.density);
      const params = new URL(host);
      params.search = new URL(url).search;
      params.searchParams.set('lang',lang);
      params.searchParams.set('step','3d');
      if (!item.mode) params.searchParams.set('export','3d');
      return { ...item, parametersUrl:params.href, preview:prefix+'.png', fbx:prefix+'.fbx', ifc:prefix+'.ifc' };
    });
  if (filtered && !examples.length) {
    return { ...base, status:'no_exact_layout', examples:[],
      next: lang === 'ru'
        ? 'Готовой пары по указанным параметрам нет. Уточните все размеры, отступ, потолок, форму, плотность и размеры элементов. После изменений выгрузите новую пару из конфигуратора.'
        : 'No exact pair for these settings. Check all measurements, gap, ceiling, form, density and element sizes. Export again from the configurator after edits.' };
  }
  return {
    ...base, status:examples.length ? (hasMeasure ? 'exact_layout' : 'examples') : 'no_ready_layout',
    examples,
    ...(!filtered ? { photoIds:Object.keys(data.market).filter(id=>id.startsWith(code+'/')).map(id=>id.split('/')[1]) } : {}),
    notice: lang === 'ru'
      ? 'Файлы относятся к показанному примеру. Откройте превью перед скачиванием. После изменений выгрузите модель заново. Для авторской модели назовите номер фото.'
      : 'Files belong to the preview shown. Export again after edits. Request an original scene separately with its exact photo ID.',
  };
}
