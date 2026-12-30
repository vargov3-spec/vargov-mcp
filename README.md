# Vargov®Design MCP · 0.5.0

[![vargov3-spec/vargov-mcp MCP server](https://glama.ai/mcp/servers/vargov3-spec/vargov-mcp/badges/score.svg)](https://glama.ai/mcp/servers/vargov3-spec/vargov-mcp)

[Русский](#русский) · [English](#english) · [3D · FBX / IFC4](3D.md) · [Data](https://github.com/vargov3-spec/vargov-ai-kb/tree/main/datasets/configurator-guides)

## Русский

[Полная инструкция по плагину](integrations/3ds-max/GUIDE-RU.md) · [Урок по главам](https://vargov.ru/video)

В Claude или ChatGPT с подключённым [Vargov®Design MCP](https://vargov.ru/api/mcp) спросите «Как выбрать точку на потолке в плагине для 3ds Max?» или «Покажи полную инструкцию по плагину 3ds Max». Для модели укажите полный артикул, редакцию и номер варианта. Удалённый сервер использует `ask_brand`.

В [справочнике 24 новых артикулов](integrations/3ds-max/catalog24.md) собраны 254 авторские расстановки. В 3ds Max они доступны в [локальной Beta 15](integrations/3ds-max/GUIDE-RU.md#preview15). Для скачивания доступна Beta 13. В сборке MCP из этого репозитория выберите тему `new24` для списка, `fit15` для примерки или `portal15` для связи с проектом.

В локальной сборке из этой ветки после `npm ci` и `npm run build` запустите `node dist/index.js`. Инструмент `max_plugin_guide` принимает `topic`, `lang`, `code`, `edition` и `variant`. Для всех разделов передайте `{"topic":"all","lang":"ru"}`. Ресурс для чтения — `vargov://guides/3ds-max/ru`.

**3ds Max 2020–2027 и Corona.** Поддержка версий 2026 и 2027 экспериментальная. [Скачать плагин Beta 13 · 419 МБ](https://vargov.ru/models/3ds-max/beta.13/Vargov-3D-Setup.zip) · [Инструкция](integrations/3ds-max/). Начните с каталога и разместите первую композицию. После этого откройте «Инструменты PRO».

[Поиск по фото](integrations/3ds-max/GUIDE-RU.md#catalog) · [Названия помещений](integrations/3ds-max/GUIDE-RU.md#project) · [Замена на месте](integrations/3ds-max/GUIDE-RU.md#replace) · [Подвес над столом](integrations/3ds-max/GUIDE-RU.md#placement) · [Высота от пола](integrations/3ds-max/GUIDE-RU.md#floor) · [Ссылки](integrations/3ds-max/GUIDE-RU.md#links) · [Контур](integrations/3ds-max/GUIDE-RU.md#viewport) · [Спецификация PDF](integrations/3ds-max/GUIDE-RU.md#pdf)

Стартовый установщик Full Beta 11 на 3ddd и 3dsky включает все 449 артикулов, 21 форму и 1 200 авторских композиций для 213 артикулов. Сначала он автоматически обновляется до полной Beta 11 с 2 512 композициями. Следующее обновление добавляет инструменты Beta 13. Чтобы сразу получить Beta 13, установите полный пакет с vargov.ru поверх стартового.

Кнопка **«Авторские композиции»** доступна для всех 449 артикулов. Она открывает встроенную галерею или, если есть отметка **3ddd**, подборку Vargov в браузере.

Бесплатно для личных и коммерческих визуализаций, без перепродажи и передачи моделей отдельно. Поддержка — [info@vargov.ru](mailto:info@vargov.ru).

**Импорт FBX в 3ds Max 2020.** [Скачать переносимый MAXScript](https://github.com/vargov3-spec/vargov-mcp/raw/main/integrations/3ds-max/Vargov-3D-Max-2020-Portable.zip) · [Инструкция](integrations/3ds-max/START.txt) · [Исходный код](integrations/3ds-max/Vargov-3D.ms). Выгрузите FBX из конфигуратора, откройте пустую сцену и запустите Vargov-3D.ms через Scripting → Run Script. Выберите свой FBX. Плагин работает локально. В архив входят скрипт и инструкция.

**«Хочу композицию со скатами над лестницей. С чего начать?»**

Для [LC0631](https://configurator.vargov.ru/?sku=LC0631&lang=ru) начните с элементов L200 и L300. Измерьте зону установки и высоту от потолка. Попробуйте каскад и сравните воздушную и среднюю плотность с одного ракурса. Проверьте просвет по длине лестницы. Для света отдельно выберите диоды G4. Итоговое количество элементов, массу и мощность смотрите в расчёте конфигуратора.

**«Можно так же собрать LC0564?»** Для этого артикула выберите готовую авторскую расстановку. Для LC0066 понадобится индивидуальный подбор, приложите эскиз и размеры к ТЗ. Сохраняйте суффикс в коде. У LC0406 и LC0406-1 разные инструкции.

| Инструмент | Когда использовать |
|---|---|
| `search_compositions` | Подбор по коду, типу и описаниям. Есть фильтры по семейству, свету, наградам, расчёту и керамике. |
| `get_ready_3d` | Превью, FBX и IFC4 готовой расстановки. По артикулу и точному номеру фото можно получить оригинал и ссылку на 3ddd или 3dsky. |
| `export_3d` | По вашему запросу сохраняет индивидуальную пару FBX и IFC4 на компьютере. Эту команду нужно отдельно включить. |
| `get_composition` | Карточка с описанием, фото, моделями 3D, ссылками и инструкцией в поле `guide`. |
| `max_plugin_guide` | Пошаговая инструкция по 3ds Max и Corona, проверка артикула, редакции и варианта. Все главы доступны с параметром `topic=all`. |
| `configuration_guide` | Настройки по артикулу, доступные размеры, вопросы об интерьере, варианты по ситуации и следующий шаг. |
| `build_configurator_link` | Ссылка в 3D на модель с расчётом. Размеры зоны задайте в миллиметрах. Для LC0106 укажите количество медуз и расстояние между ними. |
| `project_guide` | Для заказчика выберите `specifications` и пройдите шаги [ТЗ](https://vargov.ru/specifications). Для регистрации объекта дизайнером или архитектором выберите `pro` и перейдите в [PRO](https://pro.vargov.ru/). |
| `how_to_get_bim` | Как получить IFC4 и FBX, какие условия влияют на доступность монтажной схемы. |
| `brand_facts` | Сведения о бренде, каталоге, наградах и сертификации. |
| `dealer_for_country` | Выбор официального дилера по региону. |

### Подключение

Если клиент поддерживает удалённый MCP, используйте [сервис Vargov](https://vargov.ru/api/mcp). Пакет `@vargov/mcp` работает локально по stdio из сохранённой копии данных. Набор команд двух версий различается. Для локального запуска нужен Node.js 20 или новее. `npx` устанавливает последнюю версию из npm. Сверьте номер с нужной версией на [странице пакета](https://www.npmjs.com/package/@vargov/mcp). Можно также собрать эту ветку и запустить `node` с полным путём к `dist/index.js`.

**Claude Desktop** — `claude_desktop_config.json`
(Windows: `%APPDATA%\Claude\claude_desktop_config.json`, macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "vargov-design": { "command": "npx", "args": ["-y", "@vargov/mcp"] }
  }
}
```

**Cursor** использует тот же блок в `.cursor/mcp.json`. Для Claude Code выполните `claude mcp add vargov-design -- npx -y @vargov/mcp`.

### Как получить модель

Спросите «Покажи готовые варианты LC0631 с превью, FBX и IFC». Библиотека содержит 410 примеров для 400 артикулов. У каждого примера свои размеры и расстановка. Для модели с фотографии уточните номер, например «Покажи LC0631, фото 10003, и ссылку на 3ddd». Сохраняйте буквы, дефисы и начальные нули. Пара для примерки и авторская сцена с фотографии могут отличаться.

Для индивидуальной пары на своём компьютере добавьте поле `env` рядом с `command` в конфигурации локального сервера и перезапустите клиент. Укажите собственную папку абсолютным путём.

```json
{
  "mcpServers": {
    "vargov-design": {
      "command": "npx",
      "args": ["-y", "@vargov/mcp"],
      "env": { "VARGOV_EXPORT_DIR": "C:/Vargov/Models" }
    }
  }
}
```

Пример запроса — «Сохрани FBX и IFC для LC0631. Зона 2840 × 1670 мм, высота композиции 2301 мм, потолок 6200 мм, отступ 621 мм. Каскад, воздушная плотность, L200 и L300».

Инструмент открывает публичный конфигуратор в отдельном скрытом браузере, передаёт параметры расстановки и сохраняет проверенную пару в новой подпапке. По умолчанию достаточно установленного Chrome или Edge. Если нужно, задайте `VARGOV_BROWSER` со значением `chrome`, `msedge` или `chromium` для установленной версии Playwright Chromium. Сервер возвращает локальные пути и ссылку на расчёт. Доступно для свободных расстановок. При изменениях выполните выгрузку заново. Без `VARGOV_EXPORT_DIR` работают только девять справочных команд.

### Охват

В каталоге 653 карточек. В конфигураторе доступны 567 артикулов. У 400 есть расчёт, 73 открываются в авторских вариантах, 94 ведут к индивидуальному подбору. Для остальных 86 начните с карточки и ручного заполнения ТЗ. Из 400 расчётных моделей у 388 по типу расстановки возможна схема 1:1. Доступность зависит от подвесов, способа монтажа и этапа заказа.

Пакет выдаёт публичные инструкции и ссылки. Заявку отправляет сам заказчик на сайте. Цена определяется по запросу. Портал PRO предназначен для специалистов. Не передавайте в запросах персональные данные и ссылки на частные заказы.

## English

[Full plug-in manual](integrations/3ds-max/GUIDE-EN.md) · [Video walkthrough](https://vargov.ru/en/video)

The [24 new entries](integrations/3ds-max/catalog24.md) include 254 designer presets in [local Beta 15](integrations/3ds-max/GUIDE-EN.md#preview15). The public download remains Beta 13. In a build from this repository, use `new24` for the list, `fit15` for the comparison workflow and `portal15` for project sync. Try `{"topic":"new24","code":"LC0621-1","variant":"10002-amber","lang":"en"}` with `max_plugin_guide`.

Connect Claude or ChatGPT to [Vargov®Design MCP](https://vargov.ru/api/mcp). Ask “How do I pick a ceiling point in the 3ds Max plug-in?” or “Show the full 3ds Max plug-in manual.” Supply the exact product code, edition and preset number for model-specific help. The hosted server uses `ask_brand`.

For the local source build, run `npm ci`, `npm run build` and `node dist/index.js`. The `max_plugin_guide` tool accepts `topic`, `lang`, `code`, `edition` and `variant`. For all sections use `{"topic":"all","lang":"en"}`. Read the same guide at `vargov://guides/3ds-max/en`.

**3ds Max 2020–2027 and Corona.** Support for 2026 and 2027 is experimental. [Download the Beta 13 plug-in · 419 MB](https://vargov.ru/models/3ds-max/beta.13/Vargov-3D-Setup.zip) · [Installation guide](integrations/3ds-max/#english). Start in the catalogue and place your first composition to enable Tools PRO.

[Photo search](integrations/3ds-max/GUIDE-EN.md#catalog) · [Room names](integrations/3ds-max/GUIDE-EN.md#project) · [Replace in place](integrations/3ds-max/GUIDE-EN.md#replace) · [Above a table](integrations/3ds-max/GUIDE-EN.md#placement) · [Floor height](integrations/3ds-max/GUIDE-EN.md#floor) · [Links](integrations/3ds-max/GUIDE-EN.md#links) · [Outline](integrations/3ds-max/GUIDE-EN.md#viewport) · [PDF specification](integrations/3ds-max/GUIDE-EN.md#pdf)

The Full Beta 11 starter on 3ddd and 3dsky includes all 449 products, 21 shapes and 1,200 original layouts for 213 products. It first updates automatically to Full Beta 11 with 2,512 layouts. The next update adds the Beta 13 tools. To go straight to Beta 13, install the full package from vargov.ru over the starter.

The **Original compositions** button is available for all 449 products. It opens the built-in gallery or, when marked **3ddd**, the Vargov collection in your browser.

Free for personal and commercial visualizations. You may not resell or distribute the models separately. Support — [info@vargov.ru](mailto:info@vargov.ru).

**FBX import for 3ds Max 2020.** [Download portable MAXScript](https://github.com/vargov3-spec/vargov-mcp/raw/main/integrations/3ds-max/Vargov-3D-Max-2020-Portable.zip) · [Instructions](integrations/3ds-max/START.txt) · [Source](integrations/3ds-max/Vargov-3D.ms). Export your FBX from the configurator. In an empty scene, choose Scripting → Run Script, open Vargov-3D.ms and select your FBX. The script runs locally. The ZIP includes the script and instructions.

**How do I design a cascade for a staircase?** Start with `configuration_guide` and the exact product code. Use the supported sizes and ask for any missing measurements. For [LC0631](https://vargov.design/?sku=LC0631&lang=en), compare airy and medium density in 3D from the same viewpoint. Verify clearance throughout the flight. Select G4 LEDs separately if lighting is required. Check final quantities, mass and power in the configurator.

| Tool | Use |
|---|---|
| `search_compositions` | Search by code or text. Filter by family, lighting hint, award, calculation support or ceramic collection. |
| `get_ready_3d` | Get a matching preview, FBX and IFC4, or the original image and verified 3ddd or 3dsky listing by exact photo ID. |
| `export_3d` | Opt in to save a custom FBX and IFC4 pair on the computer running the server. |
| `get_composition` | Get product details, images, 3D links and the matching `guide`. |
| `max_plugin_guide` | Read the 3ds Max and Corona manual or check a code, edition and preset. Use `topic=all` for every chapter. |
| `configuration_guide` | Get code-specific steps, element options, relevant questions, example links and handoff. Keep suffixes such as `-1`. |
| `build_configurator_link` | Open a supported design with dimensions in mm. Free layouts accept shape and density. LC0106 uses `jellyCount` and `jellyGapMm`. |
| `project_guide` | Choose `specifications` for the [customer brief](https://vargov.ru/en/specifications) or `pro` for optional [project registration](https://pro.vargov.ru/) by design professionals. |
| `how_to_get_bim` | Check how to obtain IFC4, FBX and a 1:1 drawing for a particular design. |
| `brand_facts` | Get catalogue coverage, awards, certification and brand details. |
| `dealer_for_country` | Find the regional dealer for supply, installation and service. |

### Sample tool calls

```json
[
  {"name":"configuration_guide","arguments":{"code":"LC0631","lang":"en"}},
  {"name":"get_ready_3d","arguments":{"code":"LC0631","density":"airy","lang":"en"}},
  {"name":"get_ready_3d","arguments":{"code":"LC0631","photo":"10003","lang":"ru"}},
  {"name":"build_configurator_link","arguments":{"code":"LC0631","lengthMm":2800,"widthMm":1600,"heightMm":2300,"ceilingMm":6200,"form":"cascade","density":"airy","sizes":["L200","L300"],"topMm":600}},
  {"name":"project_guide","arguments":{"topic":"specifications","lang":"en"}},
  {"name":"project_guide","arguments":{"topic":"pro","lang":"ru"}}
]
```

Use the plan of the installation zone. Set all three zone dimensions when choosing form, density or top offset. A ring needs a square plan. Fixed products keep their dimensions. The `configurable` search flag identifies the 400 full-calculation models. Of the other 253 entries, 73 offer an author layout, 94 have an individual configurator route and 86 start on the catalogue page. The guide covers all 653 codes. Check `mode` before requesting a link. Drawing support is conditional on layout, mounting and production status.

### Install and connect

Use [the hosted MCP endpoint](https://vargov.ru/api/mcp) in compatible clients for the online service. By default the local stdio package runs offline after installation, with its own tools and data snapshot. Requires Node.js 20+. The following configuration uses the [latest published npm version](https://www.npmjs.com/package/@vargov/mcp). To run this checkout, build it and use `node` with the absolute path to `dist/index.js`.

**Claude Desktop** — `claude_desktop_config.json`
(Windows: `%APPDATA%\Claude\claude_desktop_config.json`, macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "vargov-design": { "command": "npx", "args": ["-y", "@vargov/mcp"] }
  }
}
```

**Cursor** uses the same block in `.cursor/mcp.json`. For Claude Code use `claude mcp add vargov-design -- npx -y @vargov/mcp`.

### Ready models and custom files

Ask for “LC0631 ready previews with FBX and IFC4” or “LC0631, photo 10003 and its 3dsky listing”. The library contains 410 layouts for 400 codes. Preserve the exact photo ID, including leading zeros and suffixes. The marketplace listing belongs to the original image. The preview belongs to the downloadable example.

For custom free layouts, add `"env": { "VARGOV_EXPORT_DIR": "/absolute/path/to/Models" }` alongside `command` in the local server configuration. Choose your own absolute folder path and restart the client. Without this setting, only the nine offline lookup tools are available.

Ask for “Save FBX and IFC for LC0631, 2840 × 1670 mm plan, composition height 2301 mm, ceiling 6200 mm, top gap 621 mm, cascade, airy, L200 and L300.” The optional tool sends the layout parameters to the public configurator using a temporary headless browser. It checks the pair and saves it in a new subfolder. The result includes local paths and a configurator link. Export again after any change. Install Chrome or Edge, or use a compatible Playwright Chromium installation. To select a browser set `VARGOV_BROWSER` to `chrome`, `msedge` or `chromium`.

### Build and verify

```sh
npm ci
npm run build
npm test
```

The tests check exact codes, locale links, nine configuration modes and the tool responses over stdio. The bundled guides cover ru, en, de, fr, it, es, vi and ar. Production brief and PRO instructions are in Russian and English, with English as fallback. The nine lookup tools work offline. Only the optional local export contacts the public configurator. Customers enter their details and register projects on the website.

[Bundled manifest](data/manifest.json) records sources, generation time and checksums. Resources include `llms://vargov`, `llms://vargov/ru` and `llms://vargov/configurator`. To refresh a snapshot, point `VARGOV_KB_DIR` at a current [public knowledge base](https://github.com/vargov3-spec/vargov-ai-kb) checkout with validated guides, set `CONFIGURATOR_DIR` to the matching configurator checkout and use `npm run update-data`. Maintainers can supply `SITE_REPO` for ceramic collection updates. The 3D library snapshot in `data/ready-3d.json` is maintained separately. Verify its links against the live library before releasing the package. Rebuild and run the tests after updates.

Code — [MIT](LICENSE). Data — [CC BY 4.0](DATA-LICENSE.md), attribution [Vargov®Design](https://vargov.ru/en).
