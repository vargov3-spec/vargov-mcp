// Shared by the remote ask_brand route and the local stdio plug-in guide.
type Language = 'ru' | 'en';
type Section = { id: string } & Record<Language, { title: string; steps: string[] }>;
type Variant = { id: string; dimsMm: number[]; count: number; anchor: string; compact: boolean };
type Item = {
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
  'tools','catalog','project','replace','placement','floor','links','viewport','pdf','all'] as const;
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
    const { variants, compactSettings, ...fullItem } = index[code];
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
      if (edition === '3ddd' && item.authors > options.length) {
        lines.push(ru
          ? 'Авторских вариантов при установке с 3ddd — ' + options.length + ', после бесплатного обновления — ' + item.authors + '.'
          : 'Designer presets on installation from 3ddd — ' + options.length + ', after the free update — ' + item.authors + '.');
      } else {
        lines.push((ru ? 'Встроенных авторских вариантов — ' : 'Built-in presets — ') + options.length + '.');
      }
    }
    if (variant) {
      const afterUpdate = !layout && edition === '3ddd' && variants?.find(v => v.id.toLowerCase() === variant.toLowerCase());
      if (layout) lines.push((ru ? 'Вариант ' : 'Preset ') + layout.id + ' · ' + layout.dimsMm.join(' × ') +
        (ru ? ' мм · элементов ' : ' mm · elements ') + layout.count + '.');
      else if (afterUpdate) lines.push(ru
        ? 'Вариант ' + afterUpdate.id + ' появится после бесплатного обновления до полной галереи. Если обновление уже установлено, выберите в справке полную версию.'
        : 'Preset ' + afterUpdate.id + ' is available after the free gallery update. If you have already updated, select the full edition in the guide.');
      else lines.push(ru ? 'Такого варианта нет в галерее.' : 'This preset is not in the gallery.');
    }
    if (item.mode === 'authors' && !options.length && item.authors) lines.push(ru ? 'Проверьте полную версию.' : 'Check the full edition.');
    return { code, known: true, ...item, availableInEdition: item.mode === 'authors' ? !!options.length : item.mode !== 'catalog',
      presetIds: options.map(v => v.id), ...(variant ? { preset: layout || null } : {}), text: lines.join(' ') };
  });
  const body = [...items.map(i=>i.text),...blocks].join('\n\n');
  return { lang, topic, edition, release, links: urls, sections: requested.map(p => p.id), items, text: body,
    source: urls.guide + (topic === 'all' ? '' : '#' + topic) };
}
