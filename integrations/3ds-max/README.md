# Vargov®Design PRO · 3ds Max 2020–2027 · Beta 11

[Полная инструкция](GUIDE-RU.md) · [Complete manual](GUIDE-EN.md) · [Разбор ошибок](GUIDE-RU.md#troubleshooting) · [Troubleshooting](GUIDE-EN.md#troubleshooting)

[Скачать · 395 МБ / Download · 395 MB](https://vargov.ru/models/3ds-max/beta.11/Vargov-3D-Setup.zip) · [English](#english)

## Установка и обновление

Скачайте ZIP с vargov.ru. Доступ к GitHub для этого не нужен. Установщик и встроенный каталог работают без интернета.

Если у вас 3ddd Edition Beta 8 или более ранняя редакция с площадки, установите Beta 11 вручную один раз. Полные версии Beta 9 и Beta 10 получают обновления с vargov.ru, полной Beta 8 нужен доступ к GitHub. Для ручной установки сохраните копию сцены, завершите выбор точки или редактирование и закройте окно плагина. Распакуйте ZIP с vargov.ru и перетащите Vargov-3D-Setup.mzp во вьюпорт 3ds Max в том же профиле. Удалять предыдущую версию не нужно.

В стартовой версии Full Beta 11 с 3ddd обновления включены по умолчанию. При открытии плагин проверяет обновления в фоне на vargov.ru. Если сервер недоступен, плагин обращается к GitHub. Он проверяет подпись данных обновления и контрольные суммы ZIP и MZP. После загрузки закройте и снова откройте окно плагина. Первое успешное обновление бесплатно расширит галерею с 1 200 до 2 512 композиций. Без подключения останется доступен установленный набор. Чтобы отключить автообновление, задайте переменную среды Windows VARGOV3D_AUTOUPDATE=0 и перезапустите 3ds Max.

Окно открывается сразу. В следующий раз нажмите **три оранжевых ромба на чёрном фоне** на главной панели. При первой установке кнопка добавляется в конец панели. При обновлении она остаётся на месте. Если значок сохранил старый вид, после сохранения сцены перезапустите Max. Команду **Vargov 3D** также можно найти через **X**.

Версия указана в заголовке окна. Кнопка RU или EN переключает язык.

На 3ddd и 3dsky доступен стартовый установщик Full Beta 11. Сразу доступны все 449 артикулов, 21 форма, 995 вариантов размеров для 340 настраиваемых артикулов, импорт ссылок из конфигуратора, материалы и текстуры. В стартовой галерее 1 200 авторских композиций для 213 артикулов. При первом успешном автообновлении плагин бесплатно устанавливает полный пакет с vargov.ru. В галерее становится 2 512 композиций.

## Как поставить композицию в сцене

1. Сохраните копию сцены и откройте Vargov 3D. Начните вводить код в поле «Артикул» или нажмите стрелку справа, чтобы открыть список. Выберите строку мышью или стрелками ↑ и ↓ и нажмите Enter. Esc закрывает список. После выбора модели откроются доступные настройки. В Beta 11, включая стартовую установку с 3ddd, сюда можно вставить ссылку из меню «Поделиться конфигурацией» на vargov.design. Плагин обработает её локально.
2. Выберите один или несколько размеров элемента. Введите длину, ширину, высоту облака элементов и отступ от потолка в миллиметрах. Высота облака измеряется от верхней до нижней точки самих элементов. Отступ измеряется от плоскости потолка до самого верхнего элемента. Например, высота облака равна 950 мм, отступ равен 300 мм. Нижняя точка окажется в 1 250 мм от потолка.
3. Откройте «Форма композиции» и выберите форму по значку. На панели по-прежнему 21 форма. Порядок значков не изменился. Векторные значки остаются чёткими при масштабировании окна. Изменения настраиваемой композиции видны в окне проекции. Для новой композиции количество элементов зависит от габаритов и плотности. В режиме «Настроить» в Beta 11 можно задать от 1 до 1 500 элементов, в том числе сразу после установки с 3ddd. Для композиций из старых версий могут сохраниться прежние ограничения. Если места мало, увеличьте габариты, уменьшите количество или выберите элементы меньшего размера.
4. Нажмите **Выбрать точку на потолке**. Щёлкните по горизонтальной грани потолка или плоскости Plane сверху или снизу. Можно использовать 3D-привязку к объекту. Если промахнулись, окно настроек вернётся с подсказкой. Нажмите кнопку выбора ещё раз. Правая кнопка мыши или Esc отменяет выбор. В сцене без геометрии потолком служит горизонтальная рабочая сетка.
5. Теперь разверните вид сбоку и измените высоту облака. Например, с отступом 600 мм уменьшите высоту с 2300 до 1200 мм. Верх останется на 600 мм ниже потолка, низ поднимется до 1800 мм от потолка. Меняйте числа с клавиатуры или тяните за подписи полей по горизонтали. С Shift шаг составляет 1 мм.
6. Нажмите **Применить**, чтобы оставить результат в сцене. **Отменить** или закрытие окна до применения убирает новую композицию либо возвращает исходные параметры выбранной. Для повторного редактирования выделите одну деталь и нажмите **Изменить выбранную**. Поддерживаются композиции, созданные этой версией.

Сохраняйте копию сцены до начала работы. Изменения записываются в историю отмены Max по шагам. При смене состава модули создаются заново, ручная правка отдельных деталей и материалов может потеряться. Сначала закончите настройку в плагине. Если использовали Ctrl+Z, выберите композицию заново.

### Каталог конфигуратора

- Для 340 артикулов можно изменять размеры, форму и плотность в сцене.
- Ещё 44 артикула вставляются в готовом виде. Для бра укажите точку на стене, для торшера — на опорной поверхности.
- В галерее 2 512 авторских композиций для 213 артикулов. Из них 65 артикулов представлены только в галерее. Всего можно разместить 449 разных артикулов.

### Авторские композиции

Если для модели доступна галерея, нажмите «Авторские композиции». В разделе «Форма композиции» эта плитка занимает ширину трёх обычных ячеек. У готовой модели ищите её под фотографией. Если идёт редактирование, сначала сохраните или отмените текущие изменения.

- Для 213 артикулов откроется встроенная галерея. Выберите миниатюру и укажите точку в сцене. Авторская расстановка фиксирована. **К параметрам** возвращает к выбору и сохраняет все размещённые композиции.
- Если на кнопке есть отметка **3ddd ↗**, в браузере откроется подборка Vargov. Для 226 артикулов это подборка по артикулу, для 10 артикулов лент — общая подборка серии. Переход сохраняет сцену и параметры. Для доступа к 3ddd нужен интернет. Условия скачивания определяет площадка.

### Размещение и материалы

Для подвесных композиций выбирайте горизонтальный потолок. Для бра выберите точку на ровной вертикальной стене под углом 90° к полу. Для напольной модели выберите горизонтальный пол, для настольной — горизонтальную опорную поверхность. Наклонные плоскости не поддерживаются.

В разделе **Узнать стоимость** выберите Telegram, WhatsApp, MAX или почту. Проверьте текст перед отправкой. В MAX вставьте его из буфера обмена.

Плагин назначает деталям материалы Corona из авторских сцен. Если исходный материал недоступен, для некоторых деталей используются базовые настройки стекла, керамики или металла. В ZIP входит часть карт материалов. Отделка, цвет и отражения могут отличаться от исходного рендера. Чтобы проверить материал, выберите деталь пипеткой в редакторе материалов 3ds Max. Если появляется Missing DLL или материалов нет, проверьте совместимость установленной Corona с вашей версией 3ds Max.

Каталог работает локально. Для установки используйте ZIP из ссылки выше. В этой папке на GitHub также остался MZP более раннего выпуска.

Бесплатно для личных и коммерческих визуализаций, без перепродажи и передачи моделей отдельно. Поддержка — [info@vargov.ru](mailto:info@vargov.ru).

### Совместимость и проверки прошлых выпусков

В отдельном профиле 3ds Max 2020.3 проверили исправленный выбор точки по горизонтальной плоскости, включая перевёрнутые нормали, промах и повторный запуск. Щелчки в окне Max задавали программно. Обновление с предыдущих версий проверили с имитацией профиля, интерфейс на двух языках — в Qt 5 и Qt 6.

В 3ds Max 2020.3 с Corona 15 проверили открытие сохранённой сцены, все 21 форму, изменение размеров, отмену правки, добавление G4 и тестовый рендер Corona. В 3ds Max 2021–2027 полный цикл ещё не проверяли. Начните с тестовой сцены. Для монтажа используйте утверждённое ТЗ.

Поддержка 3ds Max 2026 и 2027 экспериментальная. Для 3ds Max 2027 установите сборку Corona для этой версии Max. [Chaos добавила поддержку в Corona 14 Update 1 Hotfix 2](https://forums.chaos.com/t/chaos-corona-14-update-1-hotfix-2-released-for-3ds-max/160584/1).

## Удаление из профиля

Откройте плагин, нажмите **F11** для перехода в MAXScript Listener и выполните `Vargov3D_Uninstall()`. Подтвердите удаление и перезапустите Max. Уже размещённые объекты остаются в сценах.

## English

You can download the ZIP from vargov.ru without GitHub. Once downloaded, the installer and built-in catalogue work offline.

If you have 3ddd Edition Beta 8 or an earlier marketplace edition, install Beta 11 manually once. Full Beta 9 and Beta 10 get updates from vargov.ru. Full Beta 8 needs GitHub access. For manual installation, save a copy of the scene, finish picking or editing and close the plug-in window. Extract the ZIP from vargov.ru and drag Vargov-3D-Setup.mzp into a 3ds Max viewport in the same profile. You can keep the previous installation in place.

Automatic updates are enabled by default in the Full Beta 11 starter from 3ddd. When you open the plug-in, it checks vargov.ru in the background and tries GitHub if the server is unavailable. It verifies the signature on the update metadata and the ZIP and MZP checksums. Once the download finishes, close and reopen the plug-in window. The first successful update expands the gallery from 1,200 to 2,512 presets at no charge. Your installed presets remain available offline. To disable automatic updates, set the Windows environment variable VARGOV3D_AUTOUPDATE=0 and restart 3ds Max.

Use the three diamonds on the main toolbar to reopen the plug-in.

The Full Beta 11 starter from 3ddd or 3dsky includes all 449 products, 21 shapes, 995 element sizes across 340 adjustable products, configurator link import, materials and textures. The initial gallery includes 1,200 designer presets for 213 products. The first successful automatic update installs the complete package from vargov.ru free of charge, bringing the gallery to 2,512 presets.

Save a copy of the scene and open Vargov 3D. Start typing a code in the Article field or click the arrow on the right to open the list. Click a result or use the up and down arrow keys and press Enter. Esc closes the list. Selecting a model reveals its settings. In Beta 11, including the starter from 3ddd, you can also paste a link from Share configuration on vargov.design into this field. The plug-in processes it locally.

Open “Composition shape” and select a shape by its icon. All 21 shapes keep their familiar order. The vector icons stay sharp as the interface scales. Adjustable compositions update in the viewport. For a new composition, dimensions and density determine the number of elements. In custom mode, Beta 11 accepts 1 to 1,500 elements, including immediately after installation from 3ddd. Earlier compositions may retain their original limits. If space is tight, enlarge the zone, reduce the count or use smaller elements.

Choose an article and click **Pick a point on the ceiling**. Adjust the settings in the viewport and click **Apply**. To edit an existing configurable composition, select a component in the scene and click **Edit selected**. If you miss the ceiling, the settings window returns with a hint. Click the pick button to try again. Press Esc or right-click to cancel.

The offline catalogue includes 340 adjustable articles and 44 ready-made models. The built-in gallery contains 2,512 fixed compositions for 213 articles, including 65 articles available only through the gallery. There are 449 distinct articles in total.

### Original compositions

When a gallery is available, click “Original compositions”. In the “Composition shape” section this tile spans three standard cells. For a ready-made model, look below the photo. If you are editing, save or discard the current changes first.

- For 213 products, the button opens the built-in gallery. Select a thumbnail and pick a point on the ceiling, wall or supporting surface.
- A **3ddd ↗** label opens Vargov’s collection in your browser. There are individual collections for 226 products and a shared collection for 10 ribbon products. Your scene and settings stay unchanged. Access to 3ddd requires an internet connection. Downloads are subject to the platform’s terms.

### Placement and materials

Use a horizontal ceiling for pendants. For a wall light, pick a point on a flat vertical wall at 90° to the floor. Use a level floor for a floor lamp and a level support surface for a table lamp. Sloping surfaces are unsupported. **Back to settings** keeps earlier placements in the scene. **Request a quote** prepares a draft for you to review and send.

The plug-in assigns Corona materials from the original design scenes. If a source material is unavailable, some parts use basic glass, ceramic or metal settings. The ZIP includes a selection of material maps. Finishes, colours and reflections may differ from the original render. To inspect a material, use Pick Material from Object in the 3ds Max Material Editor and click the part. If you see Missing DLL or materials are missing, check that Corona is installed for your version of 3ds Max.

Download the ZIP above for the latest catalogue. The standalone MZP in this GitHub directory is from an earlier release.

Free for personal and commercial visualizations. You may not resell or distribute the models separately. Support — [info@vargov.ru](mailto:info@vargov.ru).

### Compatibility and tests on earlier releases

We tested the point picker in a separate 3ds Max 2020.3 profile, including flipped normals, missed clicks and reopening the plug-in during placement. The tests used automated mouse input inside 3ds Max. We tested updates in simulated profiles and both interface languages in Qt 5 and Qt 6.

In 3ds Max 2020.3 with Corona 15, we tested reopening a saved scene, all 21 shapes, resizing, canceling edits, adding G4 lamps and a Corona render. We have yet to run end-to-end tests in 3ds Max 2021–2027. Start with a test scene. Use the approved specification for installation work.

Support for 3ds Max 2026 and 2027 is experimental. For 3ds Max 2027, use a compatible Corona build. [Support starts with Corona 14 Update 1 Hotfix 2](https://forums.chaos.com/t/chaos-corona-14-update-1-hotfix-2-released-for-3ds-max/160584/1).

**Uninstall.** Open Vargov 3D, press **F11** for the MAXScript Listener and run `Vargov3D_Uninstall()`. Confirm removal and restart Max. Previously inserted compositions remain in their scenes.

[Portable FBX importer](START.txt) · [MAXScript & Python](src/) · [Montserrat licence](src/fonts/OFL.txt)

[Данные для автообновления / Update metadata](https://vargov.ru/models/3ds-max/Vargov-3D-Update.json)

MZP SHA-256 `7d2e431f9ca739f7a8c6cbfbb3cd46b53fe2ff673b0f76287ecce7472538a485`

ZIP SHA-256 `8a0a743091300f64f5d9ca208be886f623ac7a5e78a8d0210dd2b6ca15b38888`
