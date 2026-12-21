# Vargov®Design PRO · 3ds Max 2020–2027 · Beta 9

[Полная инструкция](GUIDE-RU.md) · [Complete manual](GUIDE-EN.md) · [Разбор ошибок](GUIDE-RU.md#troubleshooting) · [Troubleshooting](GUIDE-EN.md#troubleshooting)

[Скачать · 389 МБ / Download · 389 MB](https://vargov.ru/models/3ds-max/beta.9/Vargov-3D-Setup.zip) · [English](#english)

## Установка и обновление

Скачайте ZIP с vargov.ru. Доступ к GitHub для этого не нужен. Установщик и встроенный каталог работают без интернета.

Полная Beta 8 может обновиться до Beta 9 автоматически через GitHub. Если GitHub недоступен, у вас более ранняя версия или вы переходите с 3ddd Edition, установите полную Beta 9 вручную один раз. Сохраните копию сцены, завершите выбор точки или правку и закройте окно плагина. Распакуйте ZIP с vargov.ru и перетащите Vargov-3D-Setup.mzp в окно проекции 3ds Max в том же профиле. Удалять предыдущую версию не нужно.

Начиная с полной Beta 9 плагин при открытии проверяет обновления в фоне на vargov.ru. Если сервер недоступен, плагин обращается к GitHub. Плагин скачивает совместимое обновление, проверяет подпись данных обновления и контрольные суммы ZIP и MZP. Установка проходит при следующем открытии плагина. Чтобы отключить автообновление, задайте переменную среды Windows VARGOV3D_AUTOUPDATE=0 и перезапустите 3ds Max. В 3ddd Edition автообновления нет.

Окно открывается сразу. В следующий раз нажмите **три оранжевых ромба на чёрном фоне** на главной панели. При первой установке кнопка добавляется в конец панели. При обновлении она остаётся на месте. Если значок сохранил старый вид, после сохранения сцены перезапустите Max. Команду **Vargov 3D** также можно найти через **X**.

Версия указана в заголовке окна. Кнопка RU или EN переключает язык.

Для 340 настраиваемых артикулов доступны 995 вариантов размеров элементов. В 3ddd Edition Beta 6 доступны 449 артикулов, 21 форма и 2 370 авторских композиций. Выбор размеров ограничен, автоматическое количество элементов ограничено 144. Для вставки ссылки конфигуратора, полного выбора размеров и автоматических обновлений установите полную Beta 9.

## Как поставить композицию в сцене

1. В полной Beta 9 в поле «Артикул» введите полный код с суффиксом или вставьте ссылку, скопированную в конфигураторе через «Поделиться конфигурацией». До выбора модели настройки и кнопки размещения недоступны. Параметры ссылки обрабатываются локально.
2. Выберите один или несколько размеров элемента. Введите длину, ширину, высоту облака элементов и отступ от потолка в миллиметрах. Высота облака измеряется от верхней до нижней точки самих элементов. Отступ измеряется от плоскости потолка до самого верхнего элемента. Например, высота облака равна 950 мм, отступ равен 300 мм. Нижняя точка окажется в 1 250 мм от потолка.
3. Выберите плотность и одну из 21 формы. В полной Beta 9 количество элементов рассчитывается по габаритам и плотности. Технический предел — 1 500 элементов. Вручную можно задать от 2 до 144 элементов. Если места мало, увеличьте габариты, уменьшите количество или выберите элементы меньшего размера.
4. Нажмите **Выбрать точку на потолке**. Щёлкните по горизонтальной грани потолка или плоскости Plane сверху или снизу. Можно использовать 3D-привязку к объекту. Если промахнулись, окно настроек вернётся с подсказкой. Нажмите кнопку выбора ещё раз. Правая кнопка мыши или Esc отменяет выбор. В сцене без геометрии потолком служит горизонтальная рабочая сетка.
5. Теперь разверните вид сбоку и измените высоту облака. Например, с отступом 600 мм уменьшите высоту с 2300 до 1200 мм. Верх останется на 600 мм ниже потолка, низ поднимется до 1800 мм от потолка. Меняйте числа с клавиатуры или тяните за подписи полей по горизонтали. С Shift шаг составляет 1 мм.
6. Нажмите **Применить**, чтобы оставить результат в сцене. **Отменить** или закрытие окна до применения убирает новую композицию либо возвращает исходные параметры выбранной. Для повторного редактирования выделите одну деталь и нажмите **Изменить выбранную**. Поддерживаются композиции, созданные этой версией.

Сохраняйте копию сцены до начала работы. Изменения записываются в историю отмены Max по шагам. При смене состава модули создаются заново, ручная правка отдельных деталей и материалов может потеряться. Сначала закончите настройку в плагине. Если использовали Ctrl+Z, выберите композицию заново.

### Каталог конфигуратора

- Для 340 артикулов можно изменять размеры, форму и плотность в сцене.
- Ещё 44 артикула вставляются в готовом виде. Для бра укажите точку на стене, для торшера — на опорной поверхности.
- В галерее 2 512 авторских композиций для 213 артикулов. Из них 65 артикулов представлены только в галерее. Всего можно разместить 449 разных артикулов.

### Авторские композиции

Кнопка **«Авторские композиции»** доступна для всех 449 артикулов. У настраиваемых моделей она стоит первой в разделе «Форма композиции», у готовых — под фотографией.

- Для 213 артикулов откроется встроенная галерея. Выберите миниатюру и укажите точку в сцене. Авторская расстановка фиксирована. **К параметрам** возвращает к выбору и сохраняет все размещённые композиции.
- Если на кнопке есть отметка **3ddd ↗**, в браузере откроется подборка Vargov. Для 226 артикулов это подборка по артикулу, для 10 артикулов лент — общая подборка серии. Переход сохраняет сцену и параметры. Для доступа к 3ddd нужен интернет. Условия скачивания определяет площадка.

### Размещение и материалы

Для подвесных композиций выбирайте горизонтальный потолок. Плагин отклоняет наклонные поверхности, в том числе при 3D-привязке.

В разделе **Узнать стоимость** выберите Telegram, WhatsApp, MAX или почту. Проверьте текст перед отправкой. В MAX вставьте его из буфера обмена.

Для каждого артикула использованы материалы Corona из авторской сцены. Для части поверхностей назначение определено по геометрии и отделке. Внешние файлы текстур и студийное окружение в поставку не входят. Рисунок поверхностей, цвет и блики могут отличаться от исходного рендера. При добавлении деталей, которых нет в исходной модели, используются материалы фурнитуры Vargov®Design.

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

Full Beta 8 can update to Beta 9 automatically through GitHub. If you cannot access GitHub, use an earlier version or are switching from the 3ddd Edition, install full Beta 9 manually once. Save a copy of your scene, finish picking or editing and close the plug-in window. Extract the ZIP from vargov.ru and drag Vargov-3D-Setup.mzp into a 3ds Max viewport in the same profile. You can leave the previous version in place.

Starting with full Beta 9, the plug-in checks vargov.ru for updates in the background when you open it. If the server is unavailable, the plug-in tries GitHub. It downloads a compatible update, verifies the signature on the update metadata and checks the ZIP and MZP checksums. The update installs the next time you open the plug-in. To disable automatic updates, set the Windows environment variable VARGOV3D_AUTOUPDATE=0 and restart 3ds Max. The 3ddd Edition has no automatic updates.

Use the three diamonds on the main toolbar to reopen the plug-in.

The 340 adjustable products offer 995 element size options in total. The 3ddd Edition Beta 6 includes 449 products, 21 shapes and 2,370 designer compositions. It has fewer element sizes and an automatic limit of 144 elements. Install full Beta 9 to paste configurator links, access the full size range and receive automatic updates.

In full Beta 9, enter the complete product code including any suffix in the product code field, or paste a link copied with “Share configuration” in the configurator. Settings and placement buttons become available once a valid model is selected. The plug-in processes the link locally.

Full Beta 9 calculates the number of elements from the dimensions and density, up to a technical limit of 1,500. For a manual count, enter 2 to 144 elements. If space is tight, enlarge the zone, reduce the count or select smaller elements.

Choose an article and click **Pick a point on the ceiling**. Adjust the settings in the viewport and click **Apply**. To edit an existing configurable composition, select a component in the scene and click **Edit selected**. If you miss the ceiling, the settings window returns with a hint. Click the pick button to try again. Press Esc or right-click to cancel.

The offline catalogue includes 340 adjustable articles and 44 ready-made models. The built-in gallery contains 2,512 fixed compositions for 213 articles, including 65 articles available only through the gallery. There are 449 distinct articles in total.

### Original compositions

The **Original compositions** button is available for all 449 products. It appears first under **Composition shape** for adjustable models and below the photo for ready-made models.

- For 213 products, the button opens the built-in gallery. Select a thumbnail and pick a point on the ceiling, wall or supporting surface.
- A **3ddd ↗** label opens Vargov’s collection in your browser. There are individual collections for 226 products and a shared collection for 10 ribbon products. Your scene and settings stay unchanged. Access to 3ddd requires an internet connection. Downloads are subject to the platform’s terms.

### Placement and materials

Use a horizontal ceiling for pendants. The plug-in rejects sloped ceilings, including when using 3D object snaps. **Back to settings** keeps earlier placements in the scene. **Request a quote** prepares a draft for you to review and send.

Each article uses Corona materials from its source scene. Some material assignments are inferred from geometry and finishes. External bitmaps and studio lighting are excluded. Surface patterns, colours and reflections may differ from the original render. Additional hardware uses Vargov®Design fittings.

Download the ZIP above for the latest catalogue. The standalone MZP in this GitHub directory is from an earlier release.

Free for personal and commercial visualizations. You may not resell or distribute the models separately. Support — [info@vargov.ru](mailto:info@vargov.ru).

### Compatibility and tests on earlier releases

We tested the point picker in a separate 3ds Max 2020.3 profile, including flipped normals, missed clicks and reopening the plug-in during placement. The tests used automated mouse input inside 3ds Max. We tested updates in simulated profiles and both interface languages in Qt 5 and Qt 6.

In 3ds Max 2020.3 with Corona 15, we tested reopening a saved scene, all 21 shapes, resizing, canceling edits, adding G4 lamps and a Corona render. We have yet to run end-to-end tests in 3ds Max 2021–2027. Start with a test scene. Use the approved specification for installation work.

Support for 3ds Max 2026 and 2027 is experimental. For 3ds Max 2027, use a compatible Corona build. [Support starts with Corona 14 Update 1 Hotfix 2](https://forums.chaos.com/t/chaos-corona-14-update-1-hotfix-2-released-for-3ds-max/160584/1).

**Uninstall.** Open Vargov 3D, press **F11** for the MAXScript Listener and run `Vargov3D_Uninstall()`. Confirm removal and restart Max. Previously inserted compositions remain in their scenes.

[Portable FBX importer](START.txt) · [MAXScript & Python](src/) · [Montserrat licence](src/fonts/OFL.txt)

[Данные для автообновления / Update metadata](https://vargov.ru/models/3ds-max/Vargov-3D-Update.json)

MZP SHA-256 `d3ed4f0f683663d0bace457e37021ed4777ca08d7553d807bf54165c8378badf`

ZIP SHA-256 `97e00a795740efbe99f203d15539d643502982dc8003a34fa8b632b2cc0cdbbf`
