# Vargov®Design 3D · 3ds Max 2020 / Corona

## Русский

**Тестовая версия для 3ds Max 2020 и Corona 15.** Первую установку проверьте в пустой сцене после завершения рендера. На стандартной верхней панели значок размещается справа от XSMP, если эта команда есть. В нестандартных рабочих пространствах значок может появиться в конце панели. Повторный запуск Max с окончательной сборкой пока требует проверки.

**Установка.** Скачайте один файл [Vargov-3D-Setup.mzp](https://github.com/vargov3-spec/vargov-mcp/raw/main/integrations/3ds-max/Vargov-3D-Setup.mzp) и перетащите его из Проводника во вьюпорт 3ds Max 2020. Распаковывать его не нужно. Альтернативный способ — выбрать файл в **Scripting → Run Script**. Для материалов требуется установленный Corona Renderer.

Окно открывается сразу. В следующий раз нажмите фирменный значок на главной панели или нажмите **X** и найдите **Vargov 3D**. Если используете свою панель, команда доступна в **Customize → Customize User Interface → Toolbars** в категории **Vargov Design**.

### Как добавить композицию

1. Выберите артикул из списка или введите код, например **LC0631**, и нажмите Enter.
2. Укажите длину, ширину и высоту в миллиметрах. Высота измеряется от потолка до нижнего края композиции.
3. Выберите форму. Если для неё мало места, инструмент подскажет минимальные размеры.
4. Нажмите **Выбрать точку на потолке**. Укажите на видимой горизонтальной грани потолка центр композиции. Для точной привязки можно использовать объектную 3D-привязку Max. Правая кнопка мыши отменяет выбор.

**Ctrl+Z** отменяет вставку целиком. Единицы сцены и настройки рендера сохраняются. Пилот включает LC0612, LC0622 и LC0624–LC0631. У LC0629 использован белый корпус без внешней текстуры. Расстановка рассчитывается локально для визуализации и может отличаться от конфигуратора. Для монтажа используйте согласованное ТЗ.

### Удаление

Откройте окно инструмента, нажмите **Удалить**, подтвердите и перезапустите Max. Уже вставленные композиции сохранятся в сценах. Установка выполняется в пользовательский профиль. Повторное перетаскивание того же файла открывает инструмент. Перед установкой другой версии удалите прежнюю. Если после изменения раскладки остался значок, удалите его вручную через **Customize**.

## English

**Beta for 3ds Max 2020 and Corona 15.** Test the first installation in an empty scene after rendering. On the main toolbar, look for the logo to the right of XSMP if present. Custom workspaces may show the button at the end of the toolbar. A full Max restart with the final build still needs verification.

**Installation.** Download [Vargov-3D-Setup.mzp](https://github.com/vargov3-spec/vargov-mcp/raw/main/integrations/3ds-max/Vargov-3D-Setup.mzp) and drag it from File Explorer into a 3ds Max 2020 viewport. Keep the file packed. You can also select it through **Scripting → Run Script**. The materials require Corona Renderer.

The tool opens immediately. To reopen it, click the Vargov icon on the main toolbar or press **X** and search for **Vargov 3D**. For custom layouts, the action is also available in **Customize → Customize User Interface → Toolbars** under **Vargov Design**.

### Place a composition

1. Click **EN**. Choose an article from the list or type a code such as **LC0631** and press Enter.
2. Specify length, width and drop in millimetres. Drop is measured from the ceiling to the lowest point of the composition.
3. Select a shape. The tool reports the minimum dimensions if the composition is too small.
4. Click **Pick a ceiling point**. Choose the centre on a visible horizontal ceiling face. You can also use a 3D object snap. Right-click to cancel.

**Ctrl+Z** undoes the entire insertion. The tool respects the current scene units and render settings. The pilot includes LC0612, LC0622 and LC0624–LC0631. LC0629 uses a white body without an external texture. The layout is generated locally for visualisation and may differ from the configurator. Use the approved project brief for installation.

### Uninstall

Open the tool, click **Uninstall**, confirm and restart Max. Compositions already placed in scenes remain intact. The tool installs in your user profile. Dropping the same package again reopens it. Uninstall the previous version before installing a different build. If the icon remains after a layout change, remove it manually through **Customize**.


[Portable FBX import · инструкция / instructions](START.txt) · [MAXScript & Python](src/)

SHA-256 `7a56fa50dad91dfad4e8a332f0c72b6a8df7dea5f26521357cf6edbaf9a870a7`
