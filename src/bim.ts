// how_to_get_bim. Distinguish a configuration mode from files available for
// a particular finished layout. The bundled data contains no customer files.
import { findEntry, hasMountScheme } from './catalog.js';
import { getData, type Entry, type Lang } from './data.js';
import { dealerRouteLine } from './dealers.js';
import { configurationGuide } from './guides.js';

export function bimCounts() {
  const d = getData();
  const withoutScheme = { ribbons: 0, on_frame: 0, ready_scenes: 0 };
  let withScheme = 0;
  for (const code of d.openSet) {
    const kind = d.byCode.get(code)?.kind ?? null;
    if (hasMountScheme(kind, code)) withScheme++;
    else if (kind === 'ribbon') withoutScheme.ribbons++;
    else if (kind === 'frame') withoutScheme.on_frame++;
    else if (kind === 'ready-scene') withoutScheme.ready_scenes++;
  }
  return {
    open: d.openSet.size, withScheme, withoutScheme,
    ribbons: d.ribbons.size, frames: d.frames.size, readyScenes: d.readyScenes.size, chains: d.chains.size,
  };
}

function forArticle(e: Entry, ru: boolean): string {
  const lang = ru ? 'ru' : 'en';
  const { code, kind } = e;
  const guide = configurationGuide(code, lang);
  const page = e.p.urls[lang];
  const brief = guide?.handoff.brief ?? (ru ? 'https://vargov.ru/specifications' : 'https://vargov.ru/en/specifications');
  const lines = [`## ${code}`, ''];

  if (guide?.mode === 'archive') {
    const link = guide.authorExample?.url ?? guide.url;
    lines.push(ru
      ? `[Откройте авторский вариант](${link}). Проверьте габариты и крепление в 3D. Доступность IFC4 и FBX зависит от выбранной сцены. После загрузки проверьте раздел «Документы» под окном 3D. Для переноса варианта нажмите «Заполнить ТЗ».`
      : `[Open an author layout](${link}). Check its dimensions and mounting in 3D. IFC4 and FBX availability depends on the selected scene. Once it loads, check “Documents” under the 3D view. Select “Fill in the spec” to transfer the layout.`);
    lines.push(ru
      ? `Если нужного файла нет, укажите артикул, вариант и формат в [ТЗ](${brief}). Схема 1:1 возможна только при наличии данных о подвесах и подходящем креплении.`
      : `If a file is unavailable, specify the code, layout and format in the [brief](${brief}). A 1:1 drawing depends on suspension data and the chosen mounting.`);
    return lines.join('\n') + '\n';
  }

  if (!e.configurable) {
    const route = guide?.mode === 'catalog'
      ? ru ? `Откройте [карточку композиции](${page}).` : `Open the [product page](${page}).`
      : ru ? `Композиция рассчитывается индивидуально. [Посмотреть варианты](${guide?.url ?? page}).`
        : `This composition is calculated individually. [Review the options](${guide?.url ?? page}).`;
    lines.push(route, ru
      ? `Автоматическая выгрузка IFC4 и FBX для этого артикула не подтверждена. В [ТЗ](${brief}) укажите ${code}, приложите фото или эскиз и уточните, какой файл нужен.`
      : `Automatic IFC4 and FBX export is unconfirmed for this model. Enter ${code} in the [brief](${brief}), attach a photo or sketch and specify which file you need.`);
    lines.push('info@vargov.ru · WhatsApp +7 916 537 33 52 · Telegram @AntonVargov', dealerRouteLine(lang));
    return lines.join('\n') + '\n';
  }

  if (guide) lines.push(ru ? `[Открыть ${code} в конфигураторе](${guide.url})` : `[Open ${code} in the configurator](${guide.url})`);
  if (kind === 'ribbon') lines.push(ru
    ? 'В панели ленты выберите форму и проверьте габариты. Используйте кнопки выгрузки в этой панели.'
    : 'Select the form and check the dimensions in the ribbon panel. Use its export controls.');
  if (kind === 'chain') lines.push(ru
    ? 'Проверьте расположение звеньев. Цепочку конфигуратор раскладывает отдельно от обычных форм.'
    : 'Check the links in the chain. Chain layouts use their own controls.');
  if (kind === 'frame') lines.push(ru
    ? 'Проверьте длину каркаса и шаг элементов. В схеме и IFC4 учитываются точки подвеса самого каркаса.'
    : 'Check the frame length and element spacing. Both the drawing and IFC4 use the frame suspension points.');
  if (kind === 'ready-scene') lines.push(ru
    ? 'У готовой модели размеры заданы заранее. Сверьте габариты с местом установки.'
    : 'The model comes with fixed dimensions. Check that it fits the installation area.');
  if (code === 'LC0406-1') lines.push(ru
    ? 'В IFC4 центр бра расположен на высоте 1500 мм от пола (MountingHeight).'
    : 'The IFC4 wall light is centred 1,500 mm above the floor (MountingHeight).');
  if (code === 'LC0606') lines.push(ru ? 'Напольная модель стоит на полу.' : 'The floor fixture is placed at floor level.');
  if (code === 'LC0106') lines.push(ru
    ? 'Задайте число медуз от 1 до 60 и просвет от 300 мм. Габариты рассчитываются автоматически.'
    : 'Set the jellyfish count from 1 to 60 and a gap of at least 300 mm. The configurator calculates the dimensions.');
  lines.push(hasMountScheme(kind, code)
    ? ru ? 'Возможность получить схему 1:1 зависит от крепления и данных о подвесах в подтверждённой 3D-модели.'
      : 'A 1:1 drawing depends on the mounting and suspension data in the confirmed 3D layout.'
    : ru ? 'Для этого исполнения отдельная монтажная схема потолка 1:1 не предусмотрена.'
      : 'There is no separate 1:1 ceiling drawing for this layout.');
  return lines.join('\n') + '\n';
}

function instructionsEn() {
  const { open, withScheme } = bimCounts();
  return `# How to get the IFC4 (BIM) and FBX files of a Vargov®Design composition

1. Open the [configurator](https://vargov.design/?lang=en). Use **configuration_guide** with the model code to see its controls. For a free layout, enter the length and width of the installation area and the height of the composition. Choose sizes, colours and a form. For a fixed model, check the dimensions shown on screen.
2. For a suspended composition, open **Settings** and check the ceiling height and top offset when shown. Enter the actual room height in place of the 2,700 mm default. Check clearance below the lowest element.
3. Wait for the **3D composition scheme** to finish loading. Under **Documents**, choose **Download IFC (BIM)** or **Download FBX (3ds Max)** when available. For a ribbon, use the ribbon panel. Compare the model code, dimensions and version with the PDF specification before handing over the files.
4. Select **Share configuration** to copy the layout link. Select **Fill in the spec** to carry the composition into the [production brief](https://vargov.ru/en/specifications). Check the imported settings. Enter contact details on the website only and keep the saved brief link private.

## Choosing a file

- **IFC4** puts the model in the building coordinate system with the floor at zero. Check article codes, dimensions, mass and power where supplied. Suspension points are shown as IfcDiscreteAccessory objects with positions and estimated loads when known. For framed compositions, these are the frame hangers. The file omits the frame tube and physical cables. Ribbons use a separate export that includes their structure. A selected metal mounting base can also appear in IFC4.
- **FBX** is intended for visualisation. Import at the declared millimetre scale and check orientation, colour and transparency. Suspended models use the ceiling as their reference. Use IFC4 to review BIM properties and point loads.

## 1:1 ceiling setting-out drawing

Based on the supported layout types, ${withScheme} of the ${open} calculation models may support a drawing. Actual availability depends on the approved 3D layout, suspension points and mounting. A metal mounting base comes pre-drilled, so the customer receives no separate ceiling drawing for that option.

When eligible, the drawing becomes available in the saved brief after a manager starts production. Have the production engineer confirm the drawing before marking out. Print at 100% and measure the 100 mm reference line.

[IFC4](https://vargov.ru/en/configurator/ifc4) · [FBX](https://vargov.ru/en/configurator/fbx) · [Installation](https://vargov.ru/en/installation)
`;
}

function instructionsRu() {
  const { open, withScheme } = bimCounts();
  return `# Как получить IFC4 (BIM) и FBX композиции Vargov®Design

1. Откройте [конфигуратор](https://configurator.vargov.ru/?lang=ru). Инструмент **configuration_guide** покажет настройки по артикулу. Для свободной расстановки укажите длину и ширину зоны установки и высоту композиции. Выберите размеры элементов, цвета и форму. У готовой модели сверьте размеры на экране.
2. Для подвесной композиции откройте **«Настройки»** и проверьте высоту потолка и отступ сверху, если эти поля доступны. Вместо 2700 мм по умолчанию задайте фактическую высоту помещения. Проверьте расстояние от пола до нижнего элемента.
3. Дождитесь загрузки на шаге **«3D схема композиции»**. Откройте **«Документы»** и выберите **«Скачать IFC (BIM)»** или **«Скачать FBX (3ds Max)»**, если кнопка доступна. Для ленты используйте её панель. Перед передачей файлов сверьте артикул, габариты и версию модели с PDF-спецификацией.
4. Нажмите **«Поделиться конфигурацией»**, чтобы скопировать ссылку на расстановку. Кнопка **«Заполнить ТЗ»** перенесёт композицию в [техническое задание](https://vargov.ru/specifications). Проверьте перенесённые параметры. Контакты вводите только на сайте. Сохраните личную ссылку на ТЗ и не передавайте её в чат.

## Как выбрать файл

- **IFC4** нужен для BIM-проекта. Нулевая отметка находится на полу. Проверьте артикулы, габариты, массу и мощность, если они указаны. Точки крепления в файле представлены отдельными объектами IfcDiscreteAccessory с координатами и расчётной нагрузкой, когда она известна. У каркасных композиций это точки подвеса самого каркаса. Труба каркаса и сами тросы в файл не входят. Ленты выгружаются отдельно со своей конструкцией. В IFC4 может присутствовать и выбранная металлическая база.
- **FBX** подходит для визуализации. При импорте проверьте масштаб в миллиметрах, ориентацию, цвет и прозрачность. Для подвесных моделей за начало отсчёта принят потолок. Свойства BIM и нагрузку на точки сверяйте в IFC4.

## Монтажная схема потолка 1:1

По типу расстановки схема возможна у ${withScheme} из ${open} артикулов с расчётом. Доступность зависит от утверждённой 3D-модели, точек подвеса и способа монтажа. При выборе металлической базы заказчику не выдают отдельную схему потолка, поскольку отверстия уже выполнены на производстве.

Если схема предусмотрена, она откроется в сохранённом ТЗ после запуска в производство менеджером. Перед разметкой согласуйте схему с технологом производства. Печатайте строго в масштабе 100 % и проверьте линейкой контрольный отрезок 100 мм.

[IFC4](https://vargov.ru/configurator/ifc4) · [FBX](https://vargov.ru/configurator/fbx) · [Монтаж](https://vargov.ru/installation)
`;
}

export function bimGuide(codeInput?: string, lang: Lang = 'en'): string {
  const ru = lang === 'ru';
  if (!codeInput?.trim()) return ru ? instructionsRu() : instructionsEn();
  const e = findEntry(codeInput);
  if (!e) return ru
    ? 'Артикул не найден. Проверьте код и суффикс через search_compositions.'
    : 'Model not found. Check the code and suffix using search_compositions.';
  const article = forArticle(e, ru);
  // A generic export tutorial would imply that an author-only or custom
  // composition has the same controls as a full calculation.
  return e.configurable ? article + '\n' + (ru ? instructionsRu() : instructionsEn()) : article;
}
