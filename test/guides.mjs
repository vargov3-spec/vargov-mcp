// Offline release checks. Build first, then run node test/guides.mjs.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { Client } from '@modelcontextprotocol/sdk/client/index.js';
import { StdioClientTransport } from '@modelcontextprotocol/sdk/client/stdio.js';
import { compositionCard } from '../dist/catalog.js';
import { LANGS } from '../dist/data.js';
import { configurationGuide, projectGuide } from '../dist/guides.js';

const read = file => JSON.parse(readFileSync(new URL('../data/' + file, import.meta.url), 'utf8'));
const codes = read('products.json').map(p => p.code).sort();
const open = read('open-skus.json');
const calc = new Set(open.skus);
const expected = { free: 363, frame: 4, ribbon: 10, chain: 3, jelly: 1, fixed: 3, archive: 65, individual: 94, catalog: 86 };
const samples = {
  LC0631: 'free', LC0106: 'jelly', LC0066: 'individual', LC0564: 'archive', LC0023: 'catalog',
  LC0328: 'ribbon', LC0358: 'chain', LC0406: 'frame', 'LC0406-1': 'fixed', LC0606: 'fixed',
};
assert.equal(codes.length, 629);
assert.equal(new Set(codes).size, codes.length);
assert.equal(calc.size, 384);
assert.deepEqual([...LANGS].sort(), ['ar', 'de', 'en', 'es', 'fr', 'it', 'ru', 'vi']);

function checkLink(raw, code, lang) {
  const url = new URL(raw);
  assert.equal(url.origin, lang === 'ru' ? 'https://configurator.vargov.ru' : 'https://vargov.design');
  assert.equal(url.pathname, '/');
  assert.deepEqual(url.searchParams.getAll('sku'), [code]);
  assert.deepEqual(url.searchParams.getAll('lang'), [lang]);
  return url.searchParams;
}

function calculationMode(code) {
  if (code === 'LC0106') return 'jelly';
  if (open.series[code]?.ribbon) return 'ribbon';
  if (open.series[code]?.chain) return 'chain';
  if (open.frames.includes(code)) return 'frame';
  if (open.scenes.includes(code)) return 'fixed';
  return 'free';
}

const nonempty = text => typeof text === 'string' && text.trim().length > 0;
const project = { en: read('guides-en.json'), ru: read('guides-ru.json') };
let checked = 0;
for (const lang of LANGS) {
  const models = (project[lang] ?? read('guides-' + lang + '.json')).models;
  assert.deepEqual(Object.keys(models).sort(), codes, lang + ' catalogue mismatch');
  const fallback = lang === 'ru' ? 'ru' : 'en';
  const brief = 'https://vargov.ru' + (lang === 'ru' ? '' : '/en') + '/specifications';
  for (const topic of ['specifications', 'pro']) {
    const route = projectGuide(topic, lang);
    assert.deepEqual(route, project[fallback][topic]);
    assert.equal(route.lang, fallback);
    assert.equal(route.url, topic === 'pro' ? 'https://pro.vargov.ru/' : brief);
    assert(nonempty(route.title));
    assert(route.steps.length >= (topic === 'pro' ? 8 : 11) && route.steps.every(nonempty));
    assert(route.checks.length > 0 && route.checks.every(nonempty));
  }
  const totals = {};
  let examples = 0, variants = 0;
  for (const code of codes) {
    try {
      const g = configurationGuide(code, lang);
      const card = compositionCard(code, lang);
      assert.deepEqual(g, models[code]);
      assert.deepEqual(card.guide, g);
      assert.equal(g.code, code);
      assert.equal(g.lang, lang);
      assert(g.steps.length >= 2 && g.steps.every(nonempty));
      assert.equal(card.configurator.opens_with_full_calculation, calc.has(code));
      if (calc.has(code)) assert.equal(g.mode, calculationMode(code));
      else assert(['individual', 'archive', 'catalog'].includes(g.mode));
      totals[g.mode] = (totals[g.mode] ?? 0) + 1;
      if (g.mode === 'catalog') assert.equal(g.url, card.pages[lang]);
      else checkLink(g.url, code, lang);
      assert.equal(g.handoff.brief, brief);
      assert.equal(g.handoff.pro, 'https://pro.vargov.ru/');
      assert(nonempty(g.handoff.next));
      if (g.sizes) {
        const { available, suggested } = g.sizes;
        assert(available.length && suggested.length && suggested.every(s => available.includes(s)));
      }
      if (g.mode === 'free') assert(g.sizes && g.alternatives && nonempty(g.askIfMissing));
      if (g.mode === 'archive') assert(g.authorExample?.url);
      if (g.authorExample) {
        const scene = checkLink(g.authorExample.url, code, lang);
        assert.equal(scene.get('step'), '3d');
        assert.equal(scene.get('scene'), g.authorExample.scene);
        assert(Number.isInteger(g.authorExample.variants) && g.authorExample.variants > 0);
        examples++;
        variants += g.authorExample.variants;
      }
      checked++;
    } catch (error) {
      throw new Error(code + ' / ' + lang + ' guide failed', { cause: error });
    }
  }
  assert.deepEqual(totals, expected);
  assert.equal(examples, 213);
  assert.equal(variants, 2512);
}
assert.equal(configurationGuide('LC9999', 'en'), null);
assert.deepEqual(configurationGuide('LC0631', 'ru').sizes.available, ['L200', 'L300']);
assert.equal(configurationGuide('LC0631', 'ru').authorExample.variants, 12);
assert.equal(configurationGuide('LC0106', 'en').minPlanMm, undefined);

const entry = fileURLToPath(new URL('../dist/index.js', import.meta.url));
const client = new Client({ name: 'vargov-guide-checks', version: '1.0.0' });
const transport = new StdioClientTransport({ command: process.execPath, args: [entry], stderr: 'inherit' });
let calls = 0;
async function call(name, args) {
  const result = await client.callTool({ name, arguments: args });
  calls++;
  assert(!result.isError, name + ' failed for ' + JSON.stringify(args));
  return JSON.parse(result.content[0].text);
}
try {
  await client.connect(transport);
  const { tools } = await client.listTools();
  for (const name of ['brand_facts', 'build_configurator_link', 'dealer_for_country', 'get_composition',
    'how_to_get_bim', 'search_compositions', 'configuration_guide', 'project_guide']) {
    assert(tools.some(tool => tool.name === name), 'Missing tool ' + name);
  }
  for (const [code, mode] of Object.entries(samples)) {
    const guide = await call('configuration_guide', { code, lang: 'ru' });
    assert.equal(guide.mode, mode);
    assert.deepEqual(guide, project.ru.models[code]);
    assert.deepEqual((await call('get_composition', { code, lang: 'ru' })).guide, guide);
  }
  assert.deepEqual(await call('configuration_guide', { code: 'lc0406-1' }), project.en.models['LC0406-1']);
  assert.deepEqual(await call('configuration_guide', { code: 'LC0631', lang: 'ar' }), configurationGuide('LC0631', 'ar'));
  for (const topic of ['pro', 'specifications']) {
    for (const lang of ['ru', 'en', 'de']) {
      assert.deepEqual(await call('project_guide', { topic, lang }), project[lang === 'ru' ? 'ru' : 'en'][topic]);
    }
  }
  for (const name of ['configuration_guide', 'get_composition']) {
    const result = await client.callTool({ name, arguments: { code: 'LC9999' } });
    assert.equal(result.isError, true, name + ' should reject unknown codes');
  }
} finally {
  await client.close();
}
console.log(`Guides passed: ${checked} localized cards, ${calls} successful stdio calls, 2 expected errors.`);
