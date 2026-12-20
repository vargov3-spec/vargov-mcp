# Vargov®Design PRO · 3ds Max 2020–2025 · Beta

[Скачать ZIP · Download ZIP](https://github.com/vargov3-spec/vargov-mcp/releases/download/3ds-max-2020-2025-beta.3/Vargov-3D-Setup.zip) · [English](#english)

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

### Что входит в бета-версию

В 3ds Max можно настроить 340 артикулов. Количество модулей и расстановка могут отличаться от веб-версии. Один модуль может содержать несколько элементов. Чтобы включить «Изменить выбранную», выделите в сцене один элемент редактируемой композиции.

**Авторские композиции.** У 103 артикулов есть плитка **Авторские** перед «Кубом». Выберите миниатюру, нажмите **Выбрать точку на потолке** и щёлкните по потолку в сцене. Все 474 варианта входят в установщик. Расстановка фиксирована, отступ 500 мм, материалы приближённые. Выйти из выбора точки можно правой кнопкой мыши.

После вставки нажмите «Узнать стоимость» для этого варианта. Кнопка «К параметрам» возвращает настройки предыдущей формы. Авторская композиция остаётся в сцене. Для следующей композиции укажите другую точку на потолке.

**Диоды и заявка.** У совместимых исполнений под размером элемента включите G4 и укажите количество. Для расчёта откройте «Узнать стоимость». Проверьте черновик, выберите Telegram, WhatsApp, MAX или почту. Для MAX вставьте скопированный текст. Отправку подтверждаете вы.

Для LC0612, LC0622 и LC0624–LC0631 включены авторские материалы Corona. У LC0629 белый корпус без внешней текстуры. У остальных 330 артикулов типовые материалы Corona.

В 3ds Max 2020.3 в отдельном профиле проверили установку MZP, размещение двух композиций по заданным точкам, изменение размеров, отмену правки, добавление G4 и тестовый рендер Corona. Для версий 2021–2025 проверили интерфейс в отдельных средах Qt. Полный запуск в этих версиях и ручной выбор точки мышью ещё предстоит проверить. Начните с тестовой сцены. Для монтажа используйте утверждённое ТЗ.

## Удаление из профиля

Откройте плагин, нажмите **F11** для перехода в MAXScript Listener и выполните `Vargov3D_Uninstall()`. Подтвердите удаление и перезапустите Max. Уже размещённые объекты остаются в сценах.

## English

**Install or update.** Extract the ZIP and drag **Vargov-3D-Setup.mzp** into a 3ds Max viewport. The plug-in installs automatically.

The dialog opens automatically. To reopen it, click the three orange diamonds on black in the main toolbar or press **X** and search for **Vargov 3D**. New installations append the button to the toolbar. Updates keep its position. If the old icon persists, save your scene and restart Max.

The window opens larger on a large display. Drag the lower right corner to resize the window, text and icons together. Closing the window remembers its size for the rest of the 3ds Max session.

![Vargov 3D window with two independent vertical dimensions](dialog-en.png)

1. Enter an article code such as **LC0630** or **630** and press Enter to load the starting dimensions and shape.
2. Choose one or more element sizes. Enter length, width, element cloud height and ceiling gap in millimetres. Cloud height spans the highest and lowest points of the elements. The gap runs from the ceiling to the top of the highest element. For LC0630, the default 950 mm cloud and 300 mm gap put the lowest point 1,250 mm below the ceiling.
3. Choose Airy, Medium or Dense. Choose Custom to set a module count. Select one of 21 shapes and adjust orientation and rotation in Element placement.
4. Click **Pick a point on the ceiling**. Click a horizontal ceiling face or either side of a horizontal Plane. You can also use a 3D object snap. If you miss, click again. Right-click or press Esc to cancel. In a scene with no geometry, the horizontal construction grid acts as the ceiling.
5. Watch the side view as you adjust the cloud height. For example, set LC0631 to a 600 mm ceiling gap and change the height from 2300 to 1200 mm. The top stays 600 mm below the ceiling and the bottom moves up to 1800 mm below it. Type the values or drag the field labels horizontally. Hold Shift for 1 mm steps.
6. Click **Apply** to keep the result. **Cancel** or closing the window before applying removes a new preview or restores the initial settings of a selected composition. To edit again, select one part and click **Edit selected**. Only compositions created in this version support editing.

Keep a scene backup. Max records edits as individual undo steps. Changes to the set of modules rebuild the geometry and may discard manual part and material edits. Finish the layout before making manual changes. After Ctrl+Z, select the composition again.

### Beta coverage

Local editing covers 340 articles. Layouts and counts may differ from the web version. One module may contain several elements. Select one part of an editable composition to enable Edit selected.

**Originals.** For 103 articles, select **Originals** before Cube, choose a thumbnail, click **Pick a point on the ceiling** and click the ceiling in the scene. The installer includes 474 fixed layouts with approximate materials and a 500 mm gap. Right-click to cancel placement.

After placement, open Request a quote for this layout. Back to settings restores the previous shape settings and leaves the original in the scene. To place another composition, choose a different point on the ceiling.

**Lamps and quotes.** For compatible elements, enable extra G4 lamps below the size selector and set the quantity. Open Request a quote to review your draft. Choose Telegram, WhatsApp, MAX or email. Paste the copied text for MAX. You decide when to send.

LC0612, LC0622 and LC0624–LC0631 include original Corona materials. LC0629 uses a white body without an external texture. The other 330 use standard Corona materials.

We tested MZP installation, placement of two compositions at scripted points, resizing, canceling edits, adding G4 lamps and a Corona test render in a separate 3ds Max 2020.3 profile. For 2021–2025 we tested the dialog in separate Qt environments. Native runs in those versions and manual point picking remain unverified. Start with a test scene. Use the approved specification for installation work.

**Uninstall.** Open Vargov 3D, press **F11** for the MAXScript Listener and run `Vargov3D_Uninstall()`. Confirm removal and restart Max. Previously inserted compositions remain in their scenes.

[Portable FBX importer](START.txt) · [MAXScript & Python](src/) · [Montserrat licence](src/fonts/OFL.txt)

MZP SHA-256 `40e68ad6c5078d8418cc12f13a43a3c7013c105870f83084c0de7ce05b948a9a`

ZIP SHA-256 `3d73e9664dc24da6100640ffa192186091035bfb5492017b7c950a855b143c63`
