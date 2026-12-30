// Shared by the remote ask_brand route and the local stdio plug-in guide.
type Language = 'ru' | 'en';
type Section = { id: string } & Record<Language, { title: string; steps: string[] }>;
type Variant = { id: string; dimsMm: number[]; count: number; anchor: string; compact: boolean };
type Preview = {
  anchor: 'wall' | 'ceiling' | 'floor'; type: Record<Language,string>; urls: Record<Language,string>;
  variants: (Omit<Variant,'compact'> & {hasLight:boolean})[]; sizes:string[]; gallery_total:number;
};
type Item = {
  preview15?: Preview;
  mode: 'adjustable' | 'ready' | 'authors' | 'catalog';
  compactSettings?: { sizes?: string[]; dimsMm?: number[]; gapMm?: number; fixed?: string | null };
  sizes: string[]; g4: boolean; g4Sizes?: string[]; fixed: string | null;
  authors: number; compactAuthors: number; anchor: string | null;
  variants?: Variant[]; dimsMm?: number[]; count?: number; gapMm?: number;
};
type Manual = {
  meta: { release: string; date: string; zip: string; bytes: number; sha256: string; support: string;
    links: Record<Language, { guide: string; page: string; video: string; compact: string }> };
  sections: Section[];
};
export const maxTopics = ['start','install','requirements','editions','ceiling','dimensions','shapes','rotation',
  'g4','authors','edit','corona','quote','troubleshooting','update','mcp',
  'tools','catalog','project','replace','placement','floor','links','viewport','pdf',
  'preview15','fit15','portal15','new24','all'] as const;
export type MaxTopic = typeof maxTopics[number];

export function maxGuide(manual: Manual, index: Record<string, Item>, lang: Language, topic: MaxTopic,
                         codes: string[] = [], edition: 'full' | '3ddd' = 'full', variant?: string) {
  const ru = lang === 'ru';
  const { links, ...release } = manual.meta;
  const urls = links[lang];
  const requested = manual.sections.filter(x => topic === 'all' || x.id === topic);
  const blocks = requested.map(p => [p[lang].title, ...p[lang].steps].join('\n'));
  const items = codes.map(raw => {
    const code = raw.trim().toUpperCase().replace(/[‐‑‒–—−]/g, '-');
    if (!/^LC\d{4}(?:-\d+)?$/.test(code) || !Object.prototype.hasOwnProperty.call(index,code)) {
      return { code: /^LC\d{4}(?:-\d+)?$/.test(code) ? code : null, known: false,
        text: ru ? 'Проверьте полный артикул и его суффикс. Совпадения в каталоге нет.' : 'No match. Check the full code and its suffix.' };
    }
    const { variants, compactSettings, preview15, ...fullItem } = index[code];
    const item = edition === '3ddd' && compactSettings ? { ...fullItem, ...compactSettings } : fullItem;
    const options = (variants || []).filter(v => edition === 'full' || v.compact);
    const layout = variant && options.find(v => v.id.toLowerCase() === variant.toLowerCase());
    const mode = ({
      adjustable: ru ? 'Доступны настройки в сцене.' : 'Adjustable in your scene.',
      ready: ru ? 'Готовая модель с заданной геометрией.' : 'Ready model with fixed geometry.',
      authors: ru ? 'Доступ только через авторскую галерею.' : 'Available only in the preset gallery.',
      catalog: ru ? 'Есть в каталоге, вставка через плагин недоступна.' : 'Catalogue only. Plug-in insertion is unavailable.'
    })[item.mode];
    const lines = [code + ' — ' + mode];
    if (item.sizes.length) lines.push((ru ? 'Размеры элементов — ' : 'Element sizes — ') + item.sizes.join(', ') + '.');
    if (item.mode === 'adjustable') {
      lines.push(item.g4 ? ((ru ? 'Можно добавить G4' : 'Supports extra G4') +
        (item.g4Sizes?.length ? (ru ? ' при выборе ' : ' with ') + item.g4Sizes.join(', ') : '') + '.') :
        ru ? 'Дополнительные G4 недоступны.' : 'Extra G4 lamps are unavailable.');
    }
    if (item.mode !== 'catalog') {
      if (edition === '3ddd') {
        lines.push(ru
          ? 'Авторских вариантов в стартовой версии с 3ddd — ' + options.length + ', в полной ' + release.release + ' — ' + item.authors + '.'
          : 'Designer presets in the 3ddd starter — ' + options.length + ', in Full ' + release.release + ' — ' + item.authors + '.');
      } else {
        lines.push((ru ? 'Авторских вариантов в полной ' : 'Built-in presets in Full ') + release.release + ' — ' + options.length + '.');
      }
    }
    // A local preset is never a downloadable Full or starter preset.
    const previewVariant = preview15?.variants.find(v => v.id.toLowerCase() === variant?.toLowerCase());
    if (preview15) {
      const mount = ru ? {wall:'стена',floor:'пол',ceiling:'потолок'}[preview15.anchor] : preview15.anchor;
      lines[0] = code + ' · ' + preview15.type[lang] + ' · ' + mount + '.';
      lines.push(ru
        ? 'В публичной Beta 13 и стартовом архиве этого артикула нет. В локальной Beta 15 авторских расстановок — ' + preview15.variants.length + '.'
        : 'Absent from public Beta 13 and the starter archive. Local Beta 15 designer presets — ' + preview15.variants.length + '.');
      if (preview15.sizes.length) lines.push((ru ? 'Элементы · ' : 'Elements · ') + preview15.sizes.join(', ') + (ru ? ' мм.' : ' mm.'));
      if (variant && !previewVariant) lines.push(ru ? 'Такой код варианта отсутствует и в локальной галерее.' : 'This ID is also absent from the local gallery.');
      if (previewVariant) {
        const light = previewVariant.hasLight ? (ru ? 'со светом' : 'with lighting') : (ru ? 'без источников света' : 'without light sources');
        const finish = code === 'LC0621-1' ? (previewVariant.id.endsWith('-amber') ? (ru ? ' · янтарный' : ' · amber') : (ru ? ' · белый' : ' · white')) : '';
        lines.push(previewVariant.id + finish + ' · ' + previewVariant.dimsMm.join(' × ') + (ru ? ' мм · ' : ' mm · ') + light + '.');
      }
      lines.push(preview15.urls[lang]);
    } else if (variant) {
      const afterUpdate = !layout && edition === '3ddd' && variants?.find(v => v.id.toLowerCase() === variant.toLowerCase());
      if (layout) lines.push((ru ? 'Вариант ' : 'Preset ') + layout.id + ' · ' + layout.dimsMm.join(' × ') +
        (ru ? ' мм · элементов ' : ' mm · elements ') + layout.count + '.');
      else if (afterUpdate) lines.push(ru
        ? 'Вариант ' + afterUpdate.id + ' доступен в полной ' + release.release + '. Проверьте версию после бесплатного обновления. Сначала устанавливается полная Beta 11. Дождитесь следующего обновления или установите полную ' + release.release + ' вручную.'
        : 'Preset ' + afterUpdate.id + ' is available in Full ' + release.release + '. Check your version after the free gallery update. The first update installs Full Beta 11. Wait for the next update or install Full ' + release.release + ' manually.');
      else lines.push(ru ? 'Такого варианта нет в галерее.' : 'This preset is not in the gallery.');
    }
    if (item.mode === 'authors' && !options.length && item.authors) lines.push(ru ? 'Проверьте полную версию.' : 'Check the full edition.');
    return { code, known: true, ...item, availableInEdition: item.mode === 'authors' ? !!options.length : item.mode !== 'catalog',
      ...(preview15 ? {localPreview: {release:'Beta 15', publicDownload:false, anchor:preview15.anchor,
        product:preview15.urls[lang], sizes:preview15.sizes, photos:preview15.gallery_total,
        presetIds:preview15.variants.map(v=>v.id), ...(variant ? {preset:previewVariant ?? null} : {})}} : {}),
      presetIds: options.map(v => v.id), ...(variant ? { preset: layout || null } : {}), text: lines.join(' ') };
  });
  const body = [...items.map(i=>i.text),...blocks].join('\n\n');
  return { lang, topic, edition, release, links: urls, sections: requested.map(p => p.id), items, text: body,
    source: urls.guide + (topic === 'all' ? '' : '#' + topic) };
}
