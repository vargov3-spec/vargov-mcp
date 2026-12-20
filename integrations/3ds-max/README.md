# Vargov®Design PRO · 3ds Max 2020 и Corona 15

[Скачать Vargov 3D для 3ds Max · Download the installer](https://github.com/vargov3-spec/vargov-mcp/raw/main/integrations/3ds-max/Vargov-3D-Setup.mzp) · [English](#english)

## Установка и обновление

Сохраните сцену и дождитесь окончания рендера. Перетащите **Vargov-3D-Setup.mzp** из Проводника во вьюпорт 3ds Max. Распаковывать файл не нужно. Можно также выбрать файл через **Scripting → Run Script**. Если у вас первая версия с кнопкой «Удалить», просто перетащите новый файл поверх установленной версии.

Окно открывается сразу. В следующий раз нажмите **три оранжевых ромба на чёрном фоне** на главной панели. При первой установке кнопка добавляется в конец панели. При обновлении она остаётся на месте. Если значок сохранил старый вид, после сохранения сцены перезапустите Max. Команду **Vargov 3D** также можно найти через **X**.

![Окно Vargov 3D с размерами и 21 формой](dialog-ru.png)

## Как поставить композицию в сцене

1. Введите артикул, например **LC0630** или **630**, и нажмите Enter. Загрузятся исходные размеры и форма.
2. Введите длину, ширину, высоту облака элементов и отступ от потолка в миллиметрах. Высота облака измеряется от верхней до нижней точки самих элементов. Отступ измеряется от плоскости потолка до самого верхнего элемента. Для LC0630 по умолчанию высота облака равна 950 мм, отступ равен 300 мм. Нижняя точка окажется в 1 250 мм от потолка.
3. Выберите одну из 21 формы по иконке. Переключение языка и выбор формы сохраняют введённые размеры.
4. Нажмите **Выбрать точку на потолке**. Укажите центр композиции на видимой горизонтальной грани потолка или используйте трёхмерную привязку к объекту. Правая кнопка мыши отменяет выбор. **Ctrl+Z** отменяет вставку целиком.

Бета-версия включает LC0612, LC0622 и LC0624–LC0631. Геометрия, крепления и материалы Corona входят в пакет. У LC0629 белый корпус без внешней текстуры. Для первого запуска рекомендуем тестовую сцену. Плагин рассчитывает расстановку локально по формам конфигуратора. Количество и расположение элементов могут отличаться от веб-версии. Для монтажа используйте утверждённое ТЗ.

## Удаление из профиля

Откройте плагин, нажмите **F11** для перехода в MAXScript Listener и выполните `Vargov3D_Uninstall()`. Подтвердите удаление и перезапустите Max. Уже размещённые объекты остаются в сценах.

## English

**Install or update.** Save the scene and wait for any render to finish. Drop **Vargov-3D-Setup.mzp** into a 3ds Max viewport, or use **Scripting → Run Script**. Keep the file intact. To update the original beta, drop the new package into the viewport. The installer recognises the earlier version.

The dialog opens automatically. To reopen it, click the three orange diamonds on black in the main toolbar or press **X** and search for **Vargov 3D**. New installations append the button to the toolbar. Updates keep its position. If the old icon persists, save your scene and restart Max.

![Vargov 3D window with two independent vertical dimensions](dialog-en.png)

1. Enter an article code such as **LC0630** or **630** and press Enter to load the starting dimensions and shape.
2. Enter length, width, element cloud height and ceiling gap in millimetres. Cloud height spans the highest and lowest points of the elements. The gap runs from the ceiling to the top of the highest element. For LC0630, the default 950 mm cloud and 300 mm gap put the lowest point 1,250 mm below the ceiling.
3. Pick one of the 21 shape icons. Changing the language or shape preserves the dimensions.
4. Click **Pick a point on the ceiling**. Pick the centre on a visible horizontal ceiling face or use a 3D object snap. Right-click to cancel. **Ctrl+Z** undoes the entire insertion.

This beta covers LC0612, LC0622 and LC0624–LC0631. Geometry, ceiling mounts and Corona materials are included. LC0629 uses a white body without an external bitmap. Try a test scene first. The local layout uses the configurator’s shape profiles. Element counts and positions can differ from the web version. Use the approved project brief for installation.

**Uninstall.** Open Vargov 3D, press **F11** for the MAXScript Listener and run `Vargov3D_Uninstall()`. Confirm removal and restart Max. Previously inserted compositions remain in their scenes.

[Portable FBX importer](START.txt) · [MAXScript & Python](src/) · [Montserrat licence](src/fonts/OFL.txt)

SHA-256 `17862f9c6d2525aa89b105702745c6225bd3fdd96c2451d2d7cad6cce8e8476f`
