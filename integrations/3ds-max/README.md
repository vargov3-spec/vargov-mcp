# Vargov®Design PRO · 3ds Max 2020–2027 · Beta

[Скачать · 296 МБ / Download · 296 MB](https://github.com/vargov3-spec/vargov-mcp/releases/download/3ds-max-2020-2027-beta.5/Vargov-3D-Setup.zip) · [English](#english)

## Установка и обновление

Распакуйте ZIP и перетащите **Vargov-3D-Setup.mzp** во вьюпорт 3ds Max. Плагин установится автоматически.

Окно открывается сразу. В следующий раз нажмите **три оранжевых ромба на чёрном фоне** на главной панели. При первой установке кнопка добавляется в конец панели. При обновлении она остаётся на месте. Если значок сохранил старый вид, после сохранения сцены перезапустите Max. Команду **Vargov 3D** также можно найти через **X**.

На большом мониторе окно открывается крупнее. Потяните за правый нижний угол, чтобы изменить размер окна вместе с текстом и иконками. Плагин запоминает размер при закрытии окна до выхода из 3ds Max.

![Окно Vargov 3D с размерами и 21 формой](dialog-ru.png)

## Как поставить композицию в сцене

1. Введите артикул, например **LC0630** или **630**, и нажмите Enter. Загрузятся исходные размеры и форма.
2. Выберите один или несколько размеров элемента. Введите длину, ширину, высоту облака элементов и отступ от потолка в миллиметрах. Высота облака измеряется от верхней до нижней точки самих элементов. Отступ измеряется от плоскости потолка до самого верхнего элемента. Для LC0630 по умолчанию высота облака равна 950 мм, отступ равен 300 мм. Нижняя точка окажется в 1 250 мм от потолка.
3. Выберите плотность «Воздушная», «Средняя» или «Насыщенная». Чтобы ввести количество модулей, нажмите «Настроить». Выберите одну из 21 формы. В разделе «Расположение элементов» задайте ориентацию и поворот.
4. Нажмите **Выбрать точку на потолке**. Щёлкните по горизонтальной грани потолка или плоскости Plane сверху или снизу. Можно использовать 3D-привязку к объекту. Если промахнулись, укажите точку ещё раз. Правая кнопка мыши или Esc отменяет выбор. В сцене без геометрии потолком служит горизонтальная рабочая сетка.
5. Теперь разверните вид сбоку и измените высоту облака. Например, для LC0631 с отступом 600 мм уменьшите высоту с 2300 до 1200 мм. Верх останется на 600 мм ниже потолка, низ поднимется до 1800 мм от потолка. Меняйте числа с клавиатуры или тяните за подписи полей по горизонтали. С Shift шаг составляет 1 мм.
6. Нажмите **Применить**, чтобы оставить результат в сцене. **Отменить** или закрытие окна до применения убирает новую композицию либо возвращает исходные параметры выбранной. Для повторного редактирования выделите одну деталь и нажмите **Изменить выбранную**. Поддерживаются композиции, созданные этой версией.

Сохраняйте копию сцены до начала работы. Изменения записываются в историю отмены Max по шагам. При смене состава модули создаются заново, ручная правка отдельных деталей и материалов может потеряться. Сначала закончите настройку в плагине. Если использовали Ctrl+Z, выберите композицию заново.

### Каталог конфигуратора

- Для 340 артикулов можно изменять размеры, форму и плотность в сцене.
- Ещё 44 артикула вставляются в готовом виде. Для бра укажите точку на стене, для торшера — на опорной поверхности.
- В галерее 2 512 авторских композиций для 213 артикулов. Из них 65 артикулов представлены только в галерее. Всего можно разместить 449 разных артикулов.

Выберите **Авторские** или нажмите на миниатюру. Выберите вариант и укажите точку в сцене. Авторская расстановка фиксирована. **К параметрам** возвращает к выбору и сохраняет все размещённые композиции.

Для подвесных композиций выбирайте горизонтальный потолок. Плагин отклоняет наклонные поверхности, в том числе при 3D-привязке.

В разделе **Узнать стоимость** выберите Telegram, WhatsApp, MAX или почту. Проверьте текст перед отправкой. В MAX вставьте его из буфера обмена.

Для каждого артикула использованы материалы Corona из авторской сцены. Для части поверхностей назначение определено по геометрии и отделке. Внешние файлы текстур и студийное окружение в поставку не входят. Рисунок поверхностей, цвет и блики могут отличаться от исходного рендера. При добавлении деталей, которых нет в исходной модели, используются материалы фурнитуры Vargov®Design.

Каталог входит в ZIP и работает локально. Для обновления установите новый выпуск. В архиве есть только установщик и короткая инструкция. Файл MZP в корне этой папки на GitHub относится к предыдущему выпуску.

В 3ds Max 2020.3 в отдельном профиле проверили установку MZP, размещение двух композиций по заданным точкам, изменение размеров, отмену правки, добавление G4 и тестовый рендер Corona. Для версий 2021–2027 проверили интерфейс в отдельных средах Qt. Полный запуск в этих версиях и ручной выбор точки мышью ещё предстоит проверить. Начните с тестовой сцены. Для монтажа используйте утверждённое ТЗ.

## Удаление из профиля

Откройте плагин, нажмите **F11** для перехода в MAXScript Listener и выполните `Vargov3D_Uninstall()`. Подтвердите удаление и перезапустите Max. Уже размещённые объекты остаются в сценах.

Поддержка 3ds Max 2026 и 2027 экспериментальная. Для 3ds Max 2027 установите сборку Corona для этой версии Max. [Chaos добавила поддержку в Corona 14 Update 1 Hotfix 2](https://forums.chaos.com/t/chaos-corona-14-update-1-hotfix-2-released-for-3ds-max/160584/1).

## English

Extract the ZIP and drag **Vargov-3D-Setup.mzp** into a 3ds Max viewport. The plug-in opens automatically. Use the three diamonds on the main toolbar to reopen it.

![Vargov 3D settings in 3ds Max](dialog-en.png)

Choose an article and click **Pick a point on the ceiling**. Adjust the settings in the viewport and click **Apply**. To edit an existing configurable composition, select a component in the scene and click **Edit selected**.

The offline catalogue includes 340 adjustable articles and 44 ready-made models. The **Originals** gallery contains 2,512 fixed compositions for 213 articles, including 65 articles available only through the gallery. There are 449 distinct articles in total.

Select a thumbnail and pick a point on the ceiling, wall or supporting surface. Use a horizontal ceiling for pendants. The plug-in rejects sloped ceilings, including when using 3D object snaps. **Back to settings** keeps earlier placements in the scene. **Request a quote** prepares a draft for you to review and send.

Each article uses Corona materials from its source scene. Some material assignments are inferred from geometry and finishes. External bitmaps and studio lighting are excluded. Surface patterns, colours and reflections may differ from the original render. Additional hardware uses Vargov®Design fittings.

Download the ZIP above for the latest catalogue. The standalone MZP in this GitHub directory is the previous version.

We tested MZP installation, placement of two compositions at scripted points, resizing, canceling edits, adding G4 lamps and a Corona test render in a separate 3ds Max 2020.3 profile. For 2021–2027 we tested the dialog in separate Qt environments. Native runs in those versions and manual point picking remain unverified. Start with a test scene. Use the approved specification for installation work.

**Uninstall.** Open Vargov 3D, press **F11** for the MAXScript Listener and run `Vargov3D_Uninstall()`. Confirm removal and restart Max. Previously inserted compositions remain in their scenes.

[Portable FBX importer](START.txt) · [MAXScript & Python](src/) · [Montserrat licence](src/fonts/OFL.txt)

Support for 3ds Max 2026 and 2027 is experimental. For 3ds Max 2027, use a compatible Corona build. [Support starts with Corona 14 Update 1 Hotfix 2](https://forums.chaos.com/t/chaos-corona-14-update-1-hotfix-2-released-for-3ds-max/160584/1).

MZP SHA-256 `7b6f72c2838ecb31c08066b68b06f677c2bcc272e96a95407a0ee57122e15398`

ZIP SHA-256 `08536273e448762c026788dfb72be8540f4ec416a528bcbc753ca5a83b993188`
