// Optional, local stdio only. The public configurator performs the calculation and writes both formats.
import { createHash } from 'node:crypto';
import { mkdir, mkdtemp, readFile, rmdir, stat, unlink, writeFile } from 'node:fs/promises';
import { isAbsolute, join } from 'node:path';
import { pathToFileURL } from 'node:url';
import type { Browser, Download } from 'playwright-core';
import { z } from 'zod';
import { buildConfiguratorLink, FORMS, isLinkError } from './catalog.js';
import { LANGS } from './data.js';
import { configurationGuide } from './guides.js';

const mm = z.number().int().positive().max(50000);
export const exportSchema = z.object({
  code: z.string().trim().min(1).max(20),
  lengthMm: mm.describe('Length of the layout zone in mm'),
  widthMm: mm.describe('Width of the layout zone in mm'),
  heightMm: mm.describe('Height of the composition excluding the gap from the ceiling, mm'),
  ceilingMm: mm.describe('Room ceiling height above the floor, mm'),
  topMm: z.number().int().min(100).max(5000).describe('Gap from the ceiling to the top of the composition, mm'),
  form: z.enum(FORMS),
  density: z.enum(['airy', 'medium', 'dense']),
  sizes: z.array(z.string().trim().min(1).max(64)).min(1).max(24)
    .describe('Use the exact labels returned by configuration_guide for this code'),
  lang: z.enum(LANGS).optional(),
}).strict();
type Job = z.infer<typeof exportSchema>;
type Format = 'ifc' | 'fbx';
const sites = new Set(['https://vargov.design', 'https://configurator.vargov.ru']);

class ExportIssue extends Error {}
function requireMatch(ok: unknown, reason: string): asserts ok {
  if (!ok) throw new ExportIssue(reason);
}
export function prepareRequest(job: Job) {
  const link = buildConfiguratorLink(job);
  if (isLinkError(link)) throw new ExportIssue(link.error);
  const guide = configurationGuide(link.code, link.lang);
  requireMatch(guide?.mode === 'free', 'This article needs its own workflow. Call configuration_guide.');
  requireMatch(new Set(job.sizes).size === job.sizes.length, 'Specify each element size once.');
  const url = new URL(link.url);
  requireMatch(sites.has(url.origin) && url.pathname === '/' && /^LC\d{4}(?:-\d+)?$/.test(link.code), 'Invalid destination.');
  requireMatch(link.code !== 'LC0643' || url.searchParams.get('sh')?.split(',').includes('150'),
    'LC0643 requires L150. Add it to the selected sizes.');
  // Packed scenes report a ready frame after their meshes arrive. The
  // export=3d hint waits for parametric meshes and leaves both buttons disabled.
  const packed = Object.hasOwn(packedKits, link.code);
  if (!packed) url.searchParams.set('export', '3d');
  return { job, code: link.code, url, packed };
}
type Request = ReturnType<typeof prepareRequest>;

// In a packed installation the suffixes are group and instance, not pendant
// numbers. Count the bodies across all finish groups using each kit's parts.
type Qty = (role: string) => number;
const packedKits: Record<string, (qty: Qty) => number> = {
  LC0557: q => q('p1410') + q('p234'),
  LC0632: q => q('p3148'),
  LC0633: q => q('p1582'),
  LC0634: q => q('p2350'),
  LC0635: q => q('p1402'),
  LC0636: q => q('p4616'),
  LC0637: q => q('p1191'),
  LC0638: q => q('p3239'),
  LC0639: q => q('p3239') + q('p10846'),
  LC0640: q => q('p2548'),
  LC0641: q => q('p3000') / 2,
  LC0642: q => q('p1622') + q('p1410'),
  LC0643: q => q('p3288') + q('p3122') + q('p1570') / 2,
  LC0644: q => q('p4954'),
  LC0645: q => q('p72') / 2,
  LC0646: q => q('p1203'),
};

function verifyPacked(code: string, mesh: string, fields: Map<string, string>, actual: URL, count: number) {
  const groups = new Map<string, {role: string, indices: Set<number>}>();
  const totals = new Map<string, number>();
  for (const [, role, group, index] of mesh.matchAll(/"Model::(p\d+|supply-wire|supply-cable|ceiling)_(\d+)_(\d+)", "Mesh"/g)) {
    const batch = groups.get(group) ?? {role, indices: new Set<number>()};
    const i = Number(index);
    requireMatch(batch.role === role && i > 0 && !batch.indices.has(i), 'Invalid FBX group or duplicate instance.');
    batch.indices.add(i);
    groups.set(group, batch);
  }
  for (const {role, indices} of groups.values()) {
    for (const i of indices) requireMatch(i <= indices.size, 'Missing FBX instance.');
    totals.set(role, (totals.get(role) ?? 0) + indices.size);
  }
  const qty: Qty = role => totals.get(role) ?? 0;
  const elements = packedKits[code](qty);
  const mounts = code === 'LC0557' ? elements + qty('p1410')
    : code === 'LC0641' ? 3 * elements
    : code === 'LC0644' ? elements + qty('supply-cable') : elements;
  const breakdown = actual.searchParams.getAll('bdn');
  requireMatch(Number.isSafeInteger(elements) && elements > 0 && qty('ceiling') === mounts
    && breakdown.length === 1 && breakdown[0] === String(elements), 'The FBX and IFC layout counts differ.');
  if (code === 'LC0645') {
    // The configurator counts complete H250 pendants. IFC counts their ceramic parts.
    requireMatch(count === elements * 3 && qty('p2376') === count
      && Number(fields.get('SuspensionCount')) === elements && Number(fields.get('PiecesPerPendant')) === 3,
      'The FBX and IFC ceramic or pendant counts differ.');
    return { elementCount: elements, pendants: elements, piecesPerPendant: 3 };
  }
  requireMatch(elements === count, 'The FBX and IFC element counts differ.');
  return { elementCount: elements };
}

// Validate the IFC data written by the configurator, independently of the original URL.
// A browser can silently clamp a parameter, substitute a size, or change the shape.
export function verifyPair(request: Request, ifc: Buffer, fbx: Buffer) {
  const { job, code, url, packed } = request;
  const step = ifc.toString('utf8');
  requireMatch(step.startsWith('ISO-10303-21;') && step.includes("FILE_SCHEMA(('IFC4'))")
    && step.includes('IFCCARTESIANPOINTLIST3D(') && step.trimEnd().endsWith('END-ISO-10303-21;'), 'Invalid IFC4 geometry.');
  const fields = new Map<string, string>();
  for (const hit of step.matchAll(/=IFCPROPERTYSINGLEVALUE\('(\w+)',[^\r\n]*?,IFC\w+\(([^)\r\n]*)\),\$\);/g)) {
    if (!fields.has(hit[1])) fields.set(hit[1], hit[2].replace(/^'|'$/g, ''));
  }
  requireMatch(fields.get('ArticleCode') === code, 'The exported code differs from the requested one.');
  const ref = fields.get('ConfigurationCode');
  requireMatch(ref?.startsWith(code + '-') && /^[A-Z0-9-]+$/.test(ref), 'Missing configuration reference.');
  const actual = new URL(fields.get('ConfigurationUrl') ?? '');
  requireMatch(sites.has(actual.origin) && actual.pathname === '/' && !actual.username && !actual.password, 'Unexpected configuration URL.');
  const defaults: Record<string,string> = { density: 'medium', ceil: '2700', top: '100' };
  const sorted = (s: string) => s.split(',').sort().join(',');
  for (const key of ['sku', 'w', 'l', 'h', 'ceil', 'top', 'form', 'density', 'sd', 'sh']) {
    const expected = url.searchParams.get(key);
    const values = actual.searchParams.getAll(key);
    const got = values[0] ?? defaults[key] ?? null;
    const same = (key === 'sd' || key === 'sh') && expected && got ? sorted(expected) === sorted(got) : expected === got;
    requireMatch(values.length < 2 && same, 'The configurator changed ' + key + '. Review the design in 3D.');
  }
  const dims = [job.lengthMm, job.widthMm, job.heightMm];
  const size = fields.get('CompositionSize')?.replaceAll('\\X2\\00D7\\X0\\', '×');
  // Free packed layouts omit CompositionSize. Their zone is recorded in the
  // IFC URL (checked above) and independently in the FBX header (below).
  const zoneOnly = packed && size === undefined && !step.includes("IFCPROPERTYSINGLEVALUE('CompositionSize'");
  requireMatch((zoneOnly || size === dims.join(' × ') + ' mm') && Number(fields.get('ClearanceToCeiling')) === job.topMm
    && Number(fields.get('CeilingHeight')) === job.ceilingMm, 'The IFC dimensions or ceiling clearance differ.');
  const count = Number(fields.get('ElementCount'));
  requireMatch(Number.isSafeInteger(count) && count > 0, 'No elements in IFC.');
  const mesh = fbx.toString('utf8');
  const stem = code + '-' + dims.join('x');
  requireMatch(mesh.startsWith('; FBX 7.4.0 project file') && mesh.split('\n', 2)[1].trim().endsWith(' ' + stem)
    && mesh.includes('Vertices: *') && mesh.includes('PolygonVertexIndex: *') && mesh.includes('Connections:'),
    'Invalid FBX or different article dimensions.');
  const result = { configurationCode: ref, ifcElementCount: count, modelName: stem, configurationUrl: actual.href };
  if (packed) return { ...result, ...verifyPacked(code, mesh, fields, actual, count) };
  // Detail meshes and lamp sockets can share one indexed position. LC0625
  // uses two elements per pendant and older IFC exports count the pendants.
  const positions = new Set(Array.from(mesh.matchAll(/"Model::(?:element|socket|white|chrome|cord_tip)_(\d+)(?:_\d+)?", "Mesh"/g), m => Number(m[1])));
  const paired = code === 'LC0625';
  const pieces = paired ? Array.from(mesh.matchAll(/"Model::element_\d+_\d+", "Mesh"/g)).length : positions.size;
  requireMatch(positions.size > 0 && Array.from(positions).every(i => i >= 1 && i <= positions.size)
    && (pieces === count || (paired && count === positions.size))
    && (!paired || (pieces === positions.size * 2 && Number(actual.searchParams.get('bdn')) === pieces)),
    'The FBX and IFC element counts differ.');
  return { ...result, elementCount: pieces, ...(paired ? { pendants: positions.size } : {}) };
}

async function startBrowser() {
  const { chromium } = await import('playwright-core');
  const requested = process.env.VARGOV_BROWSER;
  const channels = ['chrome','msedge','chromium'];
  requireMatch(!requested || channels.includes(requested), 'Choose chrome, msedge or chromium in VARGOV_BROWSER.');
  for (const channel of requested ? [requested] : channels) {
    try {
      return await chromium.launch({
        ...(channel === 'chromium' ? {} : { channel }),
        headless: true, chromiumSandbox: true, timeout: 12000,
        args: ['--disable-background-networking','--disable-sync','--disable-extensions','--disable-component-update','--no-first-run'],
      });
    } catch { /* Another installed browser may be available. */ }
  }
  throw new ExportIssue('No usable browser. Install Chrome, Edge or the Playwright Chromium build.');
}

async function receive(download: Download, ext: Format) {
  const path = await download.path();
  requireMatch(path && download.suggestedFilename().toLowerCase().endsWith('.' + ext), 'Missing ' + ext + ' download.');
  const { size } = await stat(path);
  requireMatch(size >= 1200 && size <= 96 * 1024 * 1024, 'Unexpected ' + ext + ' file size.');
  return readFile(path);
}

async function collect(browser: Browser, request: Request) {
  const ctx = await browser.newContext({
    acceptDownloads: true, serviceWorkers: 'block', viewport: { width: 1440, height: 980 },
    reducedMotion: 'reduce', locale: request.job.lang === 'ru' ? 'ru-RU' : 'en-US',
  });
  try {
    await ctx.routeWebSocket('**/*', socket => socket.close());
    await ctx.route('**/*', route => {
      const req = route.request();
      const u = new URL(req.url());
      return req.method() === 'GET' && (sites.has(u.origin) || u.protocol === 'data:' || u.protocol === 'blob:')
        ? route.continue() : route.abort();
    });
    const page = await ctx.newPage();
    page.setDefaultTimeout(18000);
    const response = await page.goto(request.url.href, {waitUntil:'domcontentloaded', timeout:25000});
    requireMatch(response?.ok() && sites.has(new URL(page.url()).origin), 'The configurator is unavailable.');
    await page.locator('.view3d-holder canvas').first().waitFor({state:'visible'});
    if (request.packed) {
      await page.locator('.view3d-panel[data-frame="ready"]').first().waitFor({state:'visible'});
      const docs = page.locator('button[aria-controls="docs-drawer"]');
      if (await docs.getAttribute('aria-expanded') === 'false') await docs.click();
    }
    // Parametric layouts open Documents automatically.
    await page.locator('#docs-drawer.on').waitFor({state:'visible'});
    async function take(ext: Format) {
      const button = page.locator('#docs-drawer button').filter({hasText:ext.toUpperCase()}).first();
      const [download] = await Promise.all([page.waitForEvent('download'), button.click()]);
      return receive(download, ext);
    }
    const ifc = await take('ifc');
    const fbx = await take('fbx');
    return { ifc, fbx, verified: verifyPair(request,ifc,fbx) };
  } finally {
    await ctx.close();
  }
}

async function savePair(dir: string, pair: Awaited<ReturnType<typeof collect>>) {
  await mkdir(dir,{recursive:true,mode:0o700});
  const folder = await mkdtemp(join(dir,pair.verified.modelName+'-'));
  const files = [];
  const written: string[] = [];
  try {
    for (const ext of ['fbx','ifc'] as const) {
      const name = pair.verified.modelName + '.' + ext;
      const path = join(folder,name);
      const data = pair[ext];
      await writeFile(path,data,{flag:'wx', mode:0o600});
      written.push(path);
      files.push({ name, path, url:pathToFileURL(path).href, bytes:data.length, sha256:createHash('sha256').update(data).digest('hex') });
    }
    return files;
  } catch {
    for (const file of written) await unlink(file).catch(()=>{});
    await rmdir(folder).catch(()=>{});
    throw new ExportIssue('Could not save both files. Check the local export folder and available space.');
  }
}

let active = false;
export async function export3D(job: Job, dir: string, signal: AbortSignal) {
  if (active) return { error: 'A 3D export is in progress. Wait until it finishes.' };
  active = true;
  let browser: Browser | undefined;
  const stop = () => { void browser?.close().catch(()=>{}); };
  const timeout = setTimeout(stop, 55000);
  signal.addEventListener('abort',stop,{once:true});
  let preview: string | undefined;
  try {
    requireMatch(isAbsolute(dir), 'VARGOV_EXPORT_DIR must be an absolute local path.');
    const request = prepareRequest(job);
    preview = request.url.href;
    signal.throwIfAborted();
    browser = await startBrowser();
    signal.throwIfAborted();
    const pair = await collect(browser,request);
    signal.throwIfAborted();
    const files = await savePair(dir,pair);
    return { ...pair.verified, requested: job, files, saved: 'Local files. Share the paths only with the user of this computer.' };
  } catch (e) {
    return { error: e instanceof ExportIssue ? e.message : '3D export unavailable. Review the composition and download both formats manually.',
      ...(preview ? { preview } : {}) };
  } finally {
    clearTimeout(timeout);
    signal.removeEventListener('abort',stop);
    await browser?.close().catch(()=>{});
    active=false;
  }
}
