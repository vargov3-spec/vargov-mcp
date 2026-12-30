// Registers the tools and resources on an McpServer. Transport is chosen by index.ts.

import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { z } from 'zod';
import { maxTopics } from './maxGuideCore.js';
import { pluginGuide } from './maxPluginGuide.js';
import { bimGuide } from './bim.js';
import { brandFacts } from './brand.js';
import { dealerForCountry } from './dealers.js';
import { exportSchema, export3D } from './export.js';
import { readySchema, ready3D } from './ready.js';
import { FORMS, SEARCH_LIMIT_DEFAULT, SEARCH_LIMIT_MAX, buildConfiguratorLink, compositionCard, isLinkError, searchCompositions } from './catalog.js';
import { FAMILIES, LANGS, getData } from './data.js';
import { configurationGuide, projectGuide } from './guides.js';

export const SERVER_NAME = 'vargov-design';
export const SERVER_VERSION = '0.5.0';

const LangSchema = z.enum(LANGS);

function textResult(payload: unknown, isError = false) {
  const text = typeof payload === 'string' ? payload : JSON.stringify(payload, null, 1);
  return { content: [{ type: 'text' as const, text }], ...(isError ? { isError: true } : {}) };
}

export function createServer(): McpServer {
  const output = process.env.VARGOV_EXPORT_DIR?.trim();
  const server = new McpServer(
    { name: SERVER_NAME, version: SERVER_VERSION },
    {
      instructions:
        'Vargov®Design: 653 made-to-order light and decorative compositions (codes LC0001…LC0646). ' +
        'Use search_compositions to find candidates for a room, get_composition for the card, build_configurator_link to open the 3D configurator with the plan dimensions and ceiling height, how_to_get_bim for the IFC4/FBX steps, brand_facts for the brand card, dealer_for_country for who supplies and installs in a given country. ' +
        'For the 3ds Max and Corona plug-in use max_plugin_guide in ru or en. Include the exact code, edition and preset ID if given. Use topic all for the full instructions. Beta 13 is the public download. Beta 15 is a local preview only. ' +
        'For setup questions use configuration_guide with the exact code, including its suffix. Follow the returned mode and ask for missing measurements. Use project_guide for the production brief or optional project protection for design professionals. Prices require a quote. Read quantities and loads from the completed design. ' +
        'For a ready 3D model use get_ready_3d. Give the preview with each exact pair. For an original author photo, use the exact ID and share only its matching listing and image. Keep all user measurements, never substitute another layout. ' +
        (output
          ? 'Use export_3d only on explicit request for local FBX and IFC4 files. It sends the layout parameters to the public configurator. Confirm all required inputs first. Return both local paths or explain the error.'
          : 'All data is bundled. The server makes no network calls.'),
    },
  );

  server.registerTool(
    'search_compositions',
    {
      title: 'Search Vargov®Design compositions',
      description:
        'Search the Vargov®Design catalogue: 653 made-to-order light and decorative compositions, codes LC0001…LC0646. ' +
        'Full-text over codes, type labels and the brand\'s own texts (description, where it works, style) in Russian and English; other site languages are matched too. ' +
        'Filters: family (lighting | decorative | sculptural-decor | floor-table-lamps); lit (true = the lighting family or a type label mentioning light/lamp/backlit — a hint derived from labels, not a measured property); ' +
        'awarded (has a listed award); configurable (opens in the 3D configurator with a full calculation: IFC4, FBX, PDF specification, tender sheet — 400 of 653); ' +
        'material: "ceramic" — the ceramic collection published at vargov.ru/en/ceramics (ceramic elements, ceramic with glass or crystal, ceramic or opaque white glass to choose; from the brand\'s own material marking). ' +
        'Returns compact rows: code, names RU/EN, family, type, flags, site pages, cover image, English snippet. ' +
        'Use get_composition for details and follow the mode in its guide. Request a quote for a price.',
      inputSchema: {
        query: z.string().max(300).optional().describe('Words or a code, e.g. "hotel lobby", "birds", "гостиная", "LC0564"'),
        family: z.enum(FAMILIES).optional(),
        lit: z.boolean().optional().describe('true: light-emitting (hint from labels); false: decorative/unlit'),
        awarded: z.boolean().optional(),
        configurable: z.boolean().optional().describe('true: opens in the configurator with a full calculation (IFC4/FBX/PDF/tender sheet)'),
        material: z.enum(['ceramic']).optional().describe('"ceramic": only the ceramic collection (vargov.ru/en/ceramics)'),
        limit: z.number().int().min(1).max(SEARCH_LIMIT_MAX).optional().describe(`default ${SEARCH_LIMIT_DEFAULT}, max ${SEARCH_LIMIT_MAX}`),
      },
      annotations: { readOnlyHint: true, idempotentHint: true, openWorldHint: false },
    },
    async (args) => textResult(searchCompositions(args)),
  );

  server.registerTool(
    'get_composition',
    {
      title: 'Composition card',
      description:
        'Everything the public dataset knows about one composition by its code (LC0564, lc0564, "564" are all accepted): names RU/EN, family and type, the brand\'s texts in the requested language (default en; ru de it fr es vi ar available), ' +
        'site pages in 8 languages, cover image, 3D models (3ddd/3dsky, Sketchfab), awards, whether it is certified (fact only), ' +
        'and the setup route (calculation, author layout, individual brief or catalogue), possible exports, mounting limitations and links. ' +
        'The guide includes the supported setup steps, suitable sizes where available, links and handoff to the project brief. Prices require a quote.',
      inputSchema: {
        code: z.string().min(1).max(20).describe('Catalogue code, e.g. LC0564 or LC0406-1'),
        lang: LangSchema.optional().describe('Language of the texts, default en'),
      },
      annotations: { readOnlyHint: true, idempotentHint: true, openWorldHint: false },
    },
    async ({ code, lang }) => {
      const card = compositionCard(code, lang ?? 'en');
      if (!card) return textResult({ error: `Code "${code}" is not in the catalogue (LC0001…LC0646, some with a -1/-2 suffix). Use search_compositions.` }, true);
      return textResult(card);
    },
  );

  server.registerTool(
    'configuration_guide',
    {
      title: 'How to configure a Vargov®Design composition',
      description: 'Get step-by-step guidance for one catalogue code. Check mode first. Use the supported settings and authorExample when available. For individual or catalogue-only items use the manual brief. Preserve article suffixes. No network, price or load calculation.',
      inputSchema: {
        code: z.string().trim().min(1).max(20).describe('Article such as LC0631 or LC0406-1'),
        lang: LangSchema.optional().describe('Language of instructions and links, default en'),
      },
      annotations: { readOnlyHint: true, idempotentHint: true, openWorldHint: false },
    },
    async ({ code, lang }) => {
      const guide = configurationGuide(code, lang);
      return guide ? textResult(guide) : textResult({ error: 'Unknown code. Check the suffix or use search_compositions.' }, true);
    },
  );

  server.registerTool(
    'project_guide',
    {
      title: 'Production brief and PRO project protection',
      description: 'Choose specifications for the customer’s production brief (ТЗ), or pro for optional project registration by a designer or architect. Returns public steps and checks in Russian or English. No login, request submission or registration is performed.',
      inputSchema: {
        topic: z.enum(['specifications', 'pro']),
        lang: LangSchema.optional().describe('Russian for ru, English for all other locales'),
      },
      annotations: { readOnlyHint: true, idempotentHint: true, openWorldHint: false },
    },
    async ({ topic, lang }) => textResult(projectGuide(topic, lang)),
  );

  server.registerTool(
    'build_configurator_link',
    {
      title: 'Configurator link with room dimensions',
      description:
        'Builds a link that opens the Vargov®Design 3D configurator on a composition with the plan dimensions and the room ceiling height already filled in. ' +
        'Only codes that open with a full calculation are accepted (400 of 653; others return an error with the product page). ' +
        'lengthMm → the "Length" field of the plan, widthMm → the "Width" field, both integer millimetres, at least 300 (the plan is the zone the composition is laid out in, not a product size); ' +
        'heightMm → height of the cloud of elements (optional); ceilingMm → room ceiling height (optional, default 2700 in the configurator; it goes into the IFC4 file and AR); ' +
        'lang → interface language (ru opens configurator.vargov.ru, other languages vargov.design); openOnFormStep → open scrolled to the "Composition form" step. ' +
        'Use form, density, sizes or topMm only for free layouts with all three dimensions. LC0106 uses jellyCount and jellyGapMm. Fixed scenes retain their own dimensions. Save the finished result with Share.',
      inputSchema: {
        code: z.string().min(1).max(20),
        lengthMm: z.number().optional().describe('Plan length, integer mm, ≥ 300'),
        widthMm: z.number().optional().describe('Plan width, integer mm, ≥ 300'),
        heightMm: z.number().optional().describe('Height of the cloud of elements, integer mm (optional)'),
        ceilingMm: z.number().optional().describe('Room ceiling height, integer mm (optional; configurator default 2700)'),
        form: z.enum(FORMS).optional().describe('Free layouts only. A ring requires equal plan dimensions.'),
        density: z.enum(['airy', 'medium', 'dense']).optional().describe('Free layouts only'),
        sizes: z.array(z.string().trim().min(1).max(64)).min(1).max(24).optional().describe('Exact labels from configuration_guide.sizes.available for a free layout, e.g. L200 and L300'),
        topMm: z.number().int().min(100).max(5000).optional().describe('Offset below the ceiling for a free layout, mm'),
        jellyCount: z.number().int().min(1).max(60).optional().describe('LC0106 only'),
        jellyGapMm: z.number().int().min(300).max(50000).optional().describe('Gap for LC0106 only, mm'),
        lang: LangSchema.optional().describe('ru en de it fr es vi ar; default en'),
        openOnFormStep: z.boolean().optional().describe('true: add step=form to open scrolled to the form step'),
      },
      annotations: { readOnlyHint: true, idempotentHint: true, openWorldHint: false },
    },
    async (args) => {
      const r = buildConfiguratorLink(args);
      return isLinkError(r) ? textResult(r, true) : textResult(r);
    },
  );

  server.registerTool(
    'how_to_get_bim',
    {
      title: 'How to get IFC4 (BIM) and FBX',
      description:
        'Step-by-step: where the "Download IFC (BIM)" and "Download FBX (3ds Max)" buttons are (step "3D composition scheme" → "Documents" drawer), what the IFC4 and FBX files contain and what they do not (no textures/UV, BIM properties only in IFC4, ceiling fixing points as IfcDiscreteAccessory objects), ' +
        'and how mounting and production status affect the 1:1 drawing. With a code, get the appropriate route for calculation, author layouts or a manual brief. Text in English or Russian.',
      inputSchema: {
        code: z.string().max(20).optional().describe('Optional catalogue code to prefix the guide with that composition\'s status'),
        lang: z.enum(['en', 'ru']).optional().describe('en (default) or ru'),
      },
      annotations: { readOnlyHint: true, idempotentHint: true, openWorldHint: false },
    },
    async ({ code, lang }) => textResult(bimGuide(code, lang ?? 'en')),
  );

  server.registerTool(
    'brand_facts',
    {
      title: 'Brand card',
      description:
        'Compact card of Vargov®Design: founder and founding year, the portal for designers and architects (what it is and where to sign in), catalogue size and families, configurator scope (full calculation, 1:1 drawing), the awards count and list, certification, trademarks, showroom, contacts, dealers page, site languages, links to llms.txt of the site, the knowledge base and the configurator, the open dataset on Hugging Face. Numbers are computed from the bundled data.',
      inputSchema: { lang: z.enum(['en', 'ru']).optional().describe('en (default) or ru for the wording fields') },
      annotations: { readOnlyHint: true, idempotentHint: true, openWorldHint: false },
    },
    async ({ lang }) => textResult(brandFacts(lang ?? 'en')),
  );

  server.registerTool(
    'dealer_for_country',
    {
      title: 'Official dealer for a country',
      description:
        'Who supplies, installs and services Vargov®Design compositions in a given country: the official dealer of that region (Moscow — Russia and the CIS; Hanoi — Vietnam, Laos, Cambodia, Thailand, Malaysia, Singapore; Dubai — the Persian Gulf, Middle East, Americas, Europe, Asia, Africa and every other country), ' +
        'the page with the dealer contacts, the brand\'s direct contacts, and the installation terms as published (a separate service priced individually; supervised installation available). ' +
        'country: a country name in English or Russian, an ISO 3166 alpha-2 code, or a major city (Dubai, Moscow, Hanoi…). Without country, returns all three regions.',
      inputSchema: {
        country: z.string().max(80).optional().describe('e.g. "United Arab Emirates", "UAE", "AE", "ОАЭ", "Dubai", "Казахстан"'),
        lang: z.enum(['en', 'ru']).optional().describe('en (default) or ru'),
      },
      annotations: { readOnlyHint: true, idempotentHint: true, openWorldHint: false },
    },
    async ({ country, lang }) => textResult(dealerForCountry(country, lang ?? 'en')),
  );

  server.registerTool(
    'get_ready_3d',
    {
      title: 'Ready FBX and IFC4 examples or an exact photo listing',
      description:
        'Ask by exact code for ready layouts, preview images, direct FBX and IFC4 links and available photo IDs. ' +
        'For a specific original photo, pass only code, lang and photo. Return its image and verified 3ddd or 3dsky listing together. ' +
        'For custom dimensions include all five measurements, form, density and size labels. Never round or drop a parameter to obtain a match. ' +
        'On a mismatch use build_configurator_link. Only offer export_3d when available. Power marked pending needs confirmation. Report additionalG4 separately.',
      inputSchema: readySchema,
      annotations: { readOnlyHint: true, idempotentHint: true, openWorldHint: false },
    },
    async (args) => {
      const result = ready3D(args);
      return textResult(result, 'error' in result);
    },
  );

  if (output) {
    server.registerTool(
      'export_3d',
      {
        title: 'Save a custom FBX and IFC4 pair locally',
        description:
          'Only for explicit file requests and free layouts. First call configuration_guide and confirm the code, exact size labels, dimensions, gap, ceiling, shape and density. ' +
          'Opens the public configurator in an isolated browser. Saves two verified files on the computer running this server. Return the local paths and configuration URL. ' +
          'Do not claim the files were saved on error. Use build_configurator_link for a preview only.',
        inputSchema: exportSchema,
        annotations: { readOnlyHint: false, destructiveHint: false, idempotentHint: false, openWorldHint: true },
      },
      async (args, extra) => {
        const result = await export3D(args, output, extra.signal);
        if (!('files' in result) || !result.files) return textResult(result, true);
        return {
          content: [
            ...textResult(result).content,
            ...result.files.map(file => ({
              type: 'resource_link' as const, name: file.name, uri: file.url,
              size: file.bytes, mimeType: 'application/octet-stream',
            })),
          ],
        };
      },
    );
  }

  server.registerTool(
    'max_plugin_guide',
    {
      title: 'Vargov®Design PRO for 3ds Max and Corona',
      description: 'Read plug-in instructions or check an exact article, edition and preset. Choose all for the full manual. For Beta 13 use tools for PRO availability, catalog for photo search and favourites, project for room names and variants, replace for in-place preset replacement, placement for a new or existing pendant over an object, floor for bottom height, links for configurator links, viewport for selectable outlines, pdf for specifications and g4 for extra lamps. Also covers installation, compatibility, editing and troubleshooting. No scene access, installation, fees or network calls.',
      inputSchema: {
        topic: z.enum(maxTopics).optional().describe('Use preview15 for local Beta 15, fit15 for comparing three options, portal15 for project sync, new24 for the 24 new codes. Full and 3ddd are public editions. localPreview is separate. Default start. Use all for the complete manual.'),
        lang: z.enum(['ru','en']).optional().describe('Manual language, default English'),
        code: z.string().trim().regex(/^LC\d{4}(?:-\d+)?$/i).optional().describe('Exact product code with suffix'),
        edition: z.enum(['full','3ddd']).optional().describe('Full edition by default'),
        variant: z.string().trim().regex(/^[\da-z-]{1,16}$/i).optional().describe('Optional gallery ID for the requested code'),
      },
      annotations: { readOnlyHint: true, idempotentHint: true, openWorldHint: false },
    },
    async ({topic,lang,code,edition,variant}) => {
      if (variant && !code) return textResult({error: 'Provide an article code with the preset number.'},true);
      return textResult(pluginGuide(topic ?? 'start',lang ?? 'en',code,edition,variant));
    },
  );
  for (const lang of ['ru','en'] as const) {
    server.registerResource(
      'vargov-3ds-max-' + lang,
      'vargov://guides/3ds-max/' + lang,
      { title: 'Vargov®Design PRO · 3ds Max · ' + lang.toUpperCase(), mimeType:'text/plain' },
      async uri => {
        const guide = pluginGuide('all',lang);
        return {contents:[{uri:uri.href,mimeType:'text/plain',text:[guide.text,guide.links.page,guide.release.zip,guide.source].join('\n\n')}]};
      },
    );
  }

  const d = getData();
  server.registerResource(
    'llms-vargov-en',
    'llms://vargov',
    { title: 'Vargov®Design llms.txt (English)', description: 'en/llms.txt of the public knowledge base vargov3-spec/vargov-ai-kb: brand facts, catalogue, configurator, awards, contacts.', mimeType: 'text/plain' },
    async (uri) => ({ contents: [{ uri: uri.href, mimeType: 'text/plain', text: d.llmsEn }] }),
  );
  server.registerResource(
    'llms-vargov-ru',
    'llms://vargov/ru',
    { title: 'Vargov®Design llms.txt (Russian)', description: 'llms.txt of the public knowledge base, Russian.', mimeType: 'text/plain' },
    async (uri) => ({ contents: [{ uri: uri.href, mimeType: 'text/plain', text: d.llmsRu }] }),
  );
  if (d.llmsConfigurator) {
    server.registerResource(
      'llms-vargov-configurator',
      'llms://vargov/configurator',
      { title: 'Vargov®Design configurator llms.txt', description: 'llms.txt of the 3D configurator (vargov.design): what it is, what it exports, which pages are open.', mimeType: 'text/plain' },
      async (uri) => ({ contents: [{ uri: uri.href, mimeType: 'text/plain', text: d.llmsConfigurator ?? '' }] }),
    );
  }

  return server;
}
