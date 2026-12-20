# Vargov®Design PRO · 3ds Max 2020 и Corona 15

[Скачать Vargov 3D для 3ds Max · Download the installer](https://github.com/vargov3-spec/vargov-mcp/raw/main/integrations/3ds-max/Vargov-3D-Setup.mzp) · [English](#english)

## Установка и обновление

Сохраните сцену и дождитесь окончания рендера. Перетащите **Vargov-3D-Setup.mzp** из Проводника во вьюпорт 3ds Max. Распаковывать файл не нужно. Можно также выбрать файл через **Scripting → Run Script**. Если у вас первая версия с кнопкой «Удалить», просто перетащите новый файл поверх установленной версии.

Окно открывается сразу. В следующий раз нажмите **три оранжевых ромба на чёрном фоне** на главной панели. При первой установке кнопка добавляется в конец панели. При обновлении она остаётся на месте. Если значок сохранил старый вид, после сохранения сцены перезапустите Max. Команду **Vargov 3D** также можно найти через **X**.

На большом мониторе окно открывается крупнее. Потяните за правый нижний угол, чтобы изменить размер окна вместе с текстом и иконками. Плагин запоминает размер при закрытии окна до выхода из 3ds Max.

![Окно Vargov 3D с размерами и 21 формой](dialog-ru.png)

## Как поставить композицию в сцене

1. Введите артикул, например **LC0630** или **630**, и нажмите Enter. Загрузятся исходные размеры и форма.
2. Введите длину, ширину, высоту облака элементов и отступ от потолка в миллиметрах. Высота облака измеряется от верхней до нижней точки самих элементов. Отступ измеряется от плоскости потолка до самого верхнего элемента. Для LC0630 по умолчанию высота облака равна 950 мм, отступ равен 300 мм. Нижняя точка окажется в 1 250 мм от потолка.
3. Выберите размер элемента или сочетание доступных размеров, одну из 21 формы и плотность. Для точного количества модулей включите **Вручную**. **Ещё вариант** меняет расстановку.
4. Нажмите **Выбрать точку на потолке**. Щёлкните по горизонтальной грани потолка или плоскости Plane сверху или снизу. Можно использовать 3D-привязку к объекту. Если промахнулись, укажите точку ещё раз. Правая кнопка мыши или Esc отменяет выбор. В сцене без геометрии потолком служит горизонтальная рабочая сетка.
5. Теперь разверните вид сбоку и измените высоту облака. Например, для LC0631 с отступом 600 мм уменьшите высоту с 2300 до 1200 мм. Верх останется на 600 мм ниже потолка, низ поднимется до 1800 мм от потолка. Меняйте числа с клавиатуры или тяните за подписи полей по горизонтали. С Shift шаг составляет 1 мм.
6. Нажмите **Применить**, чтобы оставить результат в сцене. **Отменить** или закрытие окна до применения убирает новую композицию либо возвращает исходные параметры выбранной. Для повторного редактирования выделите одну деталь и нажмите **Изменить выбранную**. Поддерживаются композиции, созданные этой версией.

Сохраняйте копию сцены до начала работы. Изменения записываются в историю отмены Max по шагам. При смене состава модули создаются заново, ручная правка отдельных деталей и материалов может потеряться. Сначала закончите настройку в плагине. Если использовали Ctrl+Z, выберите композицию заново.

### Что входит в бета-версию

Доступна локальная настройка 340 артикулов. Коды остальных позиций открывают [библиотеку](https://vargov.design/3d/), где состав файлов зависит от артикула. У 44 артикулов есть готовые FBX и IFC без настройки в Max. Количество модулей и расстановка могут отличаться от веб-версии. Модуль может содержать несколько элементов.

Для LC0612, LC0622 и LC0624–LC0631 включены авторские материалы Corona. У LC0629 белый корпус без внешней текстуры. У остальных 330 артикулов типовые материалы Corona. LC0051, LC0156, LC0541, LC0544 и LC0546 собраны без дополнительных G4.

Расчёты и окно проверены отдельно от 3ds Max. Установка, обновление в настоящем вьюпорте и рендер Corona этой сборки требуют проверки. Начните с тестовой сцены. Для монтажа используйте утверждённое ТЗ.

## Удаление из профиля

Откройте плагин, нажмите **F11** для перехода в MAXScript Listener и выполните `Vargov3D_Uninstall()`. Подтвердите удаление и перезапустите Max. Уже размещённые объекты остаются в сценах.

## English

**Install or update.** Save the scene and wait for any render to finish. Drop **Vargov-3D-Setup.mzp** into a 3ds Max viewport, or use **Scripting → Run Script**. Keep the file intact. To update the original beta, drop the new package into the viewport. The installer recognises the earlier version.

The dialog opens automatically. To reopen it, click the three orange diamonds on black in the main toolbar or press **X** and search for **Vargov 3D**. New installations append the button to the toolbar. Updates keep its position. If the old icon persists, save your scene and restart Max.

The window opens larger on a large display. Drag the lower right corner to resize the window, text and icons together. Closing the window remembers its size for the rest of the 3ds Max session.

![Vargov 3D window with two independent vertical dimensions](dialog-en.png)

1. Enter an article code such as **LC0630** or **630** and press Enter to load the starting dimensions and shape.
2. Enter length, width, element cloud height and ceiling gap in millimetres. Cloud height spans the highest and lowest points of the elements. The gap runs from the ceiling to the top of the highest element. For LC0630, the default 950 mm cloud and 300 mm gap put the lowest point 1,250 mm below the ceiling.
3. Choose the element sizes, one of 21 shapes and a density. Switch to **Custom** to enter a module count. Use **Another layout** to rearrange the modules.
4. Click **Pick a point on the ceiling**. Click a horizontal ceiling face or either side of a horizontal Plane. You can also use a 3D object snap. If you miss, click again. Right-click or press Esc to cancel. In a scene with no geometry, the horizontal construction grid acts as the ceiling.
5. Watch the side view as you adjust the cloud height. For example, set LC0631 to a 600 mm ceiling gap and change the height from 2300 to 1200 mm. The top stays 600 mm below the ceiling and the bottom moves up to 1800 mm below it. Type the values or drag the field labels horizontally. Hold Shift for 1 mm steps.
6. Click **Apply** to keep the result. **Cancel** or closing the window before applying removes a new preview or restores the initial settings of a selected composition. To edit again, select one part and click **Edit selected**. Only compositions created in this version support editing.

Keep a scene backup. Max records edits as individual undo steps. Changes to the set of modules rebuild the geometry and may discard manual part and material edits. Finish the layout before making manual changes. After Ctrl+Z, select the composition again.

### Beta coverage

Local editing covers 340 articles. Other catalogue codes open the [3D library](https://vargov.design/3d/en.html). File availability varies. Another 44 designs have ready FBX and IFC files without live editing. Module counts and layouts can differ from the web version. One module can contain several elements.

LC0612, LC0622 and LC0624–LC0631 include original Corona materials. LC0629 uses a white body without an external texture. The other 330 use standard Corona materials. LC0051, LC0156, LC0541, LC0544 and LC0546 omit the extra G4 lamps.

The layout engine and dialog have been tested outside Max. Installation, live viewport editing and a Corona render still need verification in Max. Start with a test scene. Use the approved specification for installation work.

**Uninstall.** Open Vargov 3D, press **F11** for the MAXScript Listener and run `Vargov3D_Uninstall()`. Confirm removal and restart Max. Previously inserted compositions remain in their scenes.

[Portable FBX importer](START.txt) · [MAXScript & Python](src/) · [Montserrat licence](src/fonts/OFL.txt)

SHA-256 `695f35cbe48c1ace96c84ea1b66fbbfb3e4ef3fcc2c2e6dd784904679ef949ef`
