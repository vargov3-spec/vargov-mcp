# Vargov®Design PRO · 3ds Max 2020–2027 · Beta 12

[Полная инструкция](GUIDE-RU.md) · [Complete manual](GUIDE-EN.md) · [Разбор ошибок](GUIDE-RU.md#troubleshooting) · [Troubleshooting](GUIDE-EN.md#troubleshooting)

[Скачать · 419 МБ / Download · 419 MB](https://vargov.ru/models/3ds-max/beta.12/Vargov-3D-Setup.zip) · [English](#english)

## Установка и обновление

Скачайте ZIP с vargov.ru. Доступ к GitHub для этого не нужен. Установщик и встроенный каталог работают без интернета.

Если у вас 3ddd Edition Beta 8 или более ранняя редакция с площадки, установите Beta 12 вручную. Полные версии Beta 9–11 получают обновления с vargov.ru. Для полной Beta 8 нужен доступ к GitHub. Перед ручной установкой сохраните копию сцены, завершите размещение или редактирование и закройте окно плагина. Распакуйте ZIP с vargov.ru и перетащите Vargov-3D-Setup.mzp во вьюпорт 3ds Max в том же профиле. Удалять предыдущую версию не нужно.

В стартовой версии Full Beta 11 с 3ddd обновления включены по умолчанию. При открытии плагин проверяет обновления в фоне на vargov.ru. Если сервер недоступен, плагин обращается к GitHub. Он проверяет подпись данных обновления и контрольные суммы ZIP и MZP. После загрузки закройте и снова откройте окно плагина. Первое успешное обновление бесплатно расширит галерею с 1 200 до 2 512 композиций. Без подключения останется доступен установленный набор. Чтобы отключить автообновление, задайте переменную среды Windows VARGOV3D_AUTOUPDATE=0 и перезапустите 3ds Max.

Окно открывается сразу. В следующий раз нажмите **три оранжевых ромба на чёрном фоне** на главной панели. При первой установке кнопка добавляется в конец панели. При обновлении она остаётся на месте. Если значок сохранил старый вид, после сохранения сцены перезапустите Max. Команду **Vargov 3D** также можно найти через **X**.

Версия указана в заголовке окна. Кнопка RU или EN переключает язык.

Стартовый установщик Full Beta 11 на 3ddd и 3dsky включает все 449 артикулов, 21 форму и 1 200 авторских композиций для 213 артикулов. Сначала он автоматически обновляется до полной Beta 11 с 2 512 композициями. Следующее обновление добавляет инструменты Beta 12. Чтобы сразу получить Beta 12, установите полный пакет с vargov.ru поверх стартового.

## Как поставить композицию в сцене

1. Сохраните копию сцены и откройте Vargov 3D. Введите код в поле «Артикул» или откройте «Инструменты PRO» и выберите модель в каталоге с фотографиями. Чтобы разместить новую композицию по ссылке, вставьте в поле «Артикул» ссылку, полученную через «Поделиться конфигурацией». Плагин обработает её локально.
2. Выберите один или несколько размеров элемента. Введите длину, ширину, высоту облака элементов и отступ от потолка в миллиметрах. Высота облака измеряется от верхней до нижней точки самих элементов. Отступ измеряется от плоскости потолка до самого верхнего элемента. Например, высота облака равна 950 мм, отступ равен 300 мм. Нижняя точка окажется в 1 250 мм от потолка.
3. Выберите форму по значку в разделе «Форма композиции». Для новой композиции количество элементов зависит от габаритов и плотности. В режиме «Настроить» можно задать от 1 до 1 500 элементов. Этот диапазон доступен в полной Beta 12 и в стартовом пакете Full Beta 11 с 3ddd. Для старых сцен могут действовать прежние ограничения. Если места мало, увеличьте габариты, уменьшите количество или выберите элементы меньшего размера.
4. Нажмите **Выбрать точку на потолке**. Щёлкните по горизонтальной грани потолка или плоскости Plane сверху или снизу. Можно использовать 3D-привязку к объекту. Если промахнулись, окно настроек вернётся с подсказкой. Нажмите кнопку выбора ещё раз. Правая кнопка мыши или Esc отменяет выбор. В сцене без геометрии потолком служит горизонтальная рабочая сетка.
5. Теперь разверните вид сбоку и измените высоту облака. Например, с отступом 600 мм уменьшите высоту с 2300 до 1200 мм. Верх останется на 600 мм ниже потолка, низ поднимется до 1800 мм от потолка. Меняйте числа с клавиатуры или тяните за подписи полей по горизонтали. С Shift шаг составляет 1 мм.
6. Нажмите **Применить**, чтобы оставить результат в сцене. **Отменить** или закрытие окна до применения убирает новую композицию либо возвращает исходные параметры выбранной. Для повторного редактирования выделите одну деталь и нажмите **Изменить выбранную**. Поддерживаются композиции, созданные этой версией.

Сохраняйте копию сцены до начала работы. Изменения записываются в историю отмены Max по шагам. При смене состава модули создаются заново, ручная правка отдельных деталей и материалов может потеряться. Сначала закончите настройку в плагине. Если использовали Ctrl+Z, выберите композицию заново.

### Что нового в Beta 12 и как открыть Инструменты PRO

Разверните «Инструменты» со значком PRO в основном окне. Все функции уже входят в полный установщик Beta 12. Оплата и отдельная загрузка инструментов не нужны.

В «Каталоге Vargov®Design» ищите по артикулу, названию и фильтрам или нажмите «По фото». Можно перетащить снимок в окно для подбора похожих моделей. Звёздочка добавляет модель в «Избранное». Последние выбранные модели находятся во вкладке «Недавние».

Чтобы попробовать другой артикул, выделите настраиваемую композицию, нажмите «Заменить модель» и выберите настраиваемую модель. Проверьте размеры элементов и дополнительные G4. Кнопка «Вариант композиции» меняет расстановку элементов с сохранением артикула, формы и габаритов. Для изменения существующей композиции сначала нажмите «Изменить выбранную», а после проверки нажмите «Применить».

В том же разделе можно разместить подвес над объектом, открыть расстановку в конфигураторе, применить ссылку и сохранить спецификацию в PDF. Переключатели видимости всегда доступны внизу окна.

Для уже размещённой композиции сначала выделите её деталь или центральный кубик и нажмите «Изменить выбранную». Затем в «Параметрах» включите «Добавить диоды в композицию», задайте число G4, проверьте результат во вьюпорте и нажмите «Применить». Если внизу видна кнопка «Изменить выбранную», число в панели относится к следующему размещению.

[Как разместить подвес над столом или островом](GUIDE-RU.md#placement) · [Как перенести расстановку между конфигуратором и 3ds Max](GUIDE-RU.md#links) · [Видимость во вьюпорте и центральный кубик](GUIDE-RU.md#viewport) · [Как сохранить спецификацию проекта в PDF](GUIDE-RU.md#pdf)

### Каталог конфигуратора

- Для 340 артикулов можно изменять размеры, форму и плотность в сцене.
- Ещё 44 артикула вставляются в готовом виде. Для бра укажите точку на стене, для торшера — на опорной поверхности.
- В галерее 2 512 авторских композиций для 214 артикулов. Из них 65 артикулов представлены только в галерее. Всего можно разместить 449 разных артикулов.

### Авторские композиции

Если для модели доступна галерея, нажмите «Авторские композиции». В разделе «Форма композиции» эта плитка занимает ширину трёх обычных ячеек. У готовой модели ищите её под фотографией. Если идёт редактирование, сначала сохраните или отмените текущие изменения.

- Для 214 артикулов откроется встроенная галерея. Выберите миниатюру и укажите точку в сцене. Авторская расстановка фиксирована. **К параметрам** возвращает к выбору и сохраняет все размещённые композиции.
- Если у артикула нет встроенных вариантов, кнопка «3ddd ↗» открывает подборку на площадке. Условия скачивания определяет площадка.

### Размещение и материалы

Для подвесных композиций выбирайте горизонтальный потолок. Для бра выберите точку на ровной вертикальной стене под углом 90° к полу. Для напольной модели выберите горизонтальный пол, для настольной — горизонтальную опорную поверхность. Наклонные плоскости не поддерживаются.

В разделе **Узнать стоимость** выберите Telegram, WhatsApp, MAX или почту. Проверьте текст перед отправкой. В MAX вставьте его из буфера обмена.

В полной Beta 12 материалы Corona для новых композиций автономны. Вместо внешних растровых текстур используются встроенные карты 3ds Max. Для тросов, проводов и потолочных креплений заданы общие материалы, для светящихся деталей используется CoronaLightMtl. Старые сцены автоматически не пересобираются. Для изменения отделки или яркости выберите материал детали пипеткой в редакторе материалов 3ds Max. Рисунок процедурных карт и отражения могут отличаться от авторского рендера. При сообщении Missing DLL проверьте совместимость Corona и 3ds Max.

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

If you have 3ddd Edition Beta 8 or an earlier marketplace edition, install Beta 12 manually. Full Beta 9–11 receive updates from vargov.ru. Full Beta 8 needs GitHub access. For a manual update, save a copy of the scene, finish placement or editing, and close the plug-in window. Extract the ZIP from vargov.ru and drag Vargov-3D-Setup.mzp into a 3ds Max viewport in the same profile. You can leave the previous installation in place.

Automatic updates are enabled by default in the Full Beta 11 starter from 3ddd. When you open the plug-in, it checks vargov.ru in the background and tries GitHub if the server is unavailable. It verifies the signature on the update metadata and the ZIP and MZP checksums. Once the download finishes, close and reopen the plug-in window. The first successful update expands the gallery from 1,200 to 2,512 presets at no charge. Your installed presets remain available offline. To disable automatic updates, set the Windows environment variable VARGOV3D_AUTOUPDATE=0 and restart 3ds Max.

Use the three diamonds on the main toolbar to reopen the plug-in.

The Full Beta 11 starter on 3ddd and 3dsky includes all 449 products, 21 shapes and 1,200 original layouts for 213 products. It first updates automatically to Full Beta 11 with 2,512 layouts. The next update adds the Beta 12 tools. To go straight to Beta 12, install the full package from vargov.ru over the starter.

Save a copy of the scene and open Vargov 3D. Enter a product code in the Article field or open Tools PRO and choose a model in the photo catalogue. To place a new composition from a link, paste the link from “Share configuration” into the Article field. The plug-in reads it locally.

Select a shape in “Composition shape”. Dimensions and density determine the element count in a new composition. The custom range of 1 to 1,500 elements applies to Full Beta 12 and to the Full Beta 11 starter from 3ddd. Older scenes may retain their original limits. If space is tight, enlarge the zone, reduce the count or use smaller elements.

Choose an article and click **Pick a point on the ceiling**. Adjust the settings in the viewport and click **Apply**. To edit an existing configurable composition, select a component in the scene and click **Edit selected**. If you miss the ceiling, the settings window returns with a hint. Click the pick button to try again. Press Esc or right-click to cancel.

The offline catalogue includes 340 adjustable articles and 44 ready-made models. The built-in gallery contains 2,512 fixed compositions for 214 articles, including 65 articles available only through the gallery. There are 449 distinct articles in total.

### What’s new in Beta 12 and where to find Tools PRO

Expand “Tools” with the PRO badge in the main window. All tools come with the full Beta 12 installer at no extra cost or download.

Open “Vargov®Design catalogue” to search by product code, name or filters. Choose “By photo” or drop an image into the window to find similar models. Click the star to save a favourite. The Recent tab lists your latest selections.

To try a different product, select an adjustable composition, click “Replace model” and choose another adjustable model. Check the element sizes and extra G4 lamps. “Composition variant” rearranges the elements while preserving the product code, shape and overall dimensions. For an existing composition, click “Edit selected” first and “Apply” after reviewing the result.

The same section lets you place a pendant above an object, open a layout in the configurator, apply a link and save a PDF specification. Viewport controls are always at the bottom of the window.

For an existing composition, select a part or the central cube and click “Edit selected” first. In Parameters enable “Add G4 lamps to the composition”, set the G4 count, check the preview and click “Apply”. While “Edit selected” is still visible, the panel count is for the next placement.

[Place a pendant above a table or kitchen island](GUIDE-EN.md#placement) · [Transfer a layout between the configurator and 3ds Max](GUIDE-EN.md#links) · [Viewport visibility and the central cube](GUIDE-EN.md#viewport) · [Save a project specification as a PDF](GUIDE-EN.md#pdf)

### Original compositions

When a gallery is available, click “Original compositions”. In the “Composition shape” section this tile spans three standard cells. For a ready-made model, look below the photo. If you are editing, save or discard the current changes first.

- For 214 products, the button opens the built-in gallery. Select a thumbnail and pick a point on the ceiling, wall or supporting surface.
- When a product has no built-in presets, the “3ddd ↗” button opens an external collection. The platform’s download terms apply.

### Placement and materials

Use a horizontal ceiling for pendants. For a wall light, pick a point on a flat vertical wall at 90° to the floor. Use a level floor for a floor lamp and a level support surface for a table lamp. Sloping surfaces are unsupported. **Back to settings** keeps earlier placements in the scene. **Request a quote** prepares a draft for you to review and send.

Full Beta 12 includes self-contained Corona materials for new compositions. Built-in 3ds Max maps replace external bitmap textures. Cables, wires and ceiling mounts have standard material presets. Emissive parts use CoronaLightMtl. Existing scenes are not rebuilt automatically. To adjust a finish or brightness, sample the part in the 3ds Max Material Editor. Procedural patterns and reflections can differ from the original render. If you see Missing DLL, check that Corona is compatible with your version of 3ds Max.

Download the ZIP above for the latest catalogue. The standalone MZP in this GitHub directory is from an earlier release.

Free for personal and commercial visualizations. You may not resell or distribute the models separately. Support — [info@vargov.ru](mailto:info@vargov.ru).

### Compatibility and tests on earlier releases

We tested the point picker in a separate 3ds Max 2020.3 profile, including flipped normals, missed clicks and reopening the plug-in during placement. The tests used automated mouse input inside 3ds Max. We tested updates in simulated profiles and both interface languages in Qt 5 and Qt 6.

In 3ds Max 2020.3 with Corona 15, we tested reopening a saved scene, all 21 shapes, resizing, canceling edits, adding G4 lamps and a Corona render. We have yet to run end-to-end tests in 3ds Max 2021–2027. Start with a test scene. Use the approved specification for installation work.

Support for 3ds Max 2026 and 2027 is experimental. For 3ds Max 2027, use a compatible Corona build. [Support starts with Corona 14 Update 1 Hotfix 2](https://forums.chaos.com/t/chaos-corona-14-update-1-hotfix-2-released-for-3ds-max/160584/1).

**Uninstall.** Open Vargov 3D, press **F11** for the MAXScript Listener and run `Vargov3D_Uninstall()`. Confirm removal and restart Max. Previously inserted compositions remain in their scenes.

[Portable FBX importer](START.txt) · [MAXScript & Python](src/) · [Montserrat licence](src/fonts/OFL.txt)

[Данные для автообновления / Update metadata](https://vargov.ru/models/3ds-max/Vargov-3D-Update.json)

MZP SHA-256 `384cde2503d0095ec4497c458bab06c6803ed10e4e166173e772e0b48ec39324`

ZIP SHA-256 `16bc492204d40ab05b4eefa348c868847c058d78f93589da44f1e1626d184e9c`
