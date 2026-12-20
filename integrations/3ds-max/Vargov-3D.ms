-- Vargov Design. Portable 3ds Max 2020 FBX importer. No installer, no startup hooks.
(
  local base = (dotNetClass "System.IO.Path").GetFullPath ((getFilenamePath (getSourceFileName())) + "../3d/files/")
  local options = #(
    #("LC0631-airy", "LC0631-IJDQ8J", "Каскад   ·   L200, L300", "2800 × 1600 × 2300 мм", "Потолок 6200 мм   ·   Отступ сверху 600 мм", "Элементов 65   ·   Креплений 65", "118 кг   ·   Без источников света", "612AA3F5FD77D61748DD7DBCD34DCCDB757CE802100903DF536FD94AB38510DC", 196, 3254.9162),
    #("LC0631-medium", "LC0631-TBXUX5", "Каскад   ·   L200, L300", "2800 × 1600 × 2300 мм", "Потолок 6200 мм   ·   Отступ сверху 600 мм", "Элементов 157   ·   Креплений 157", "285,9 кг   ·   Без источников света", "511C43ABD7D864837890C41CBE6886A60AEDD0FF5FD7852FB0C72B44FCD1A399", 472, 3231.9739),
    #("LC0630-airy", "LC0630-4YYQSM", "Волна   ·   L200, L300", "2000 × 1300 × 950 мм", "Потолок 3600 мм   ·   Отступ сверху 300 мм", "Элементов 51   ·   Креплений 102", "63,4 кг   ·   Без источников света", "898B1F11BAEEDA6A7A975E1AA4AEC5D87DF70D6BD0973C6DC3DD245D47FF064D", 307, 1650.1648),
    #("LC0630-medium", "LC0630-UOAZ6A", "Волна   ·   L200, L300", "2000 × 1300 × 950 мм", "Потолок 3600 мм   ·   Отступ сверху 300 мм", "Элементов 129   ·   Креплений 258", "161,2 кг   ·   Без источников света", "C09D756094C3C2443FE0E71B109891D4EEC05AB9B53890D3805D8CDD7C13469E", 775, 1645.6669),
    #("LC0628-airy", "LC0628-6LMRQ7", "Каскад   ·   H300", "1900 × 1200 × 1700 мм", "Потолок 6200 мм   ·   Отступ сверху 600 мм", "Элементов 42   ·   Креплений 42", "39,7 кг   ·   Без источников света", "C239052EE7350F33C18E0B5A88B6276CC5D7CF60AFAF4643D154520C2C0234DC", 127, 2388.0501),
    #("LC0628-medium", "LC0628-TULLT9", "Каскад   ·   H300", "1900 × 1200 × 1700 мм", "Потолок 6200 мм   ·   Отступ сверху 600 мм", "Элементов 70   ·   Креплений 70", "66,1 кг   ·   Без источников света", "1245B27CAEB07F3643D5ADC77009D614B18233FAD7B16C9417015B7B42F60B79", 211, 2386.0011),
    #("LC0622-airy", "LC0622-E23KKU", "Параллелепипед   ·   H300", "1700 × 800 × 850 мм", "Потолок 3600 мм   ·   Отступ сверху 300 мм", "Элементов 26   ·   Креплений 78", "18,9 кг   ·   Без источников света", "4028B16E4C5C555CDA119420C6807D3E952D1DD1F65D362D5E5567001860EBFE", 209, 1191.1667),
    #("LC0622-medium", "LC0622-66HO16", "Параллелепипед   ·   H300", "1700 × 800 × 850 мм", "Потолок 3600 мм   ·   Отступ сверху 300 мм", "Элементов 37   ·   Креплений 111", "26,9 кг   ·   Без источников света", "AF6ECD5BE4FCED9163AD34EC3BDA2E16DA988A4EC91D56240928B9F6A1399686", 297, 1211.3737),
    #("LC0629-airy", "LC0629-QZO1UW", "Параллелепипед   ·   H350", "1700 × 950 × 850 мм", "Потолок 3600 мм   ·   Отступ сверху 300 мм", "Элементов 41   ·   Креплений 82", "63,3 кг   ·   Мощность 82 Вт", "6D22083100B9B433446159749BA7A609539C346FA67FCAD732A00CC6F2965FCF", 288, 1247.006),
    #("LC0629-medium", "LC0629-WL3CDQ", "Параллелепипед   ·   H350", "1700 × 950 × 850 мм", "Потолок 3600 мм   ·   Отступ сверху 300 мм", "Элементов 65   ·   Креплений 130", "100,4 кг   ·   Мощность 130 Вт", "F5F8B29586D534B7FAE88BC62511C2B85C3D7D1BCCCA57F5621BDD860E3581E2", 456, 1229.3275),
    #("LC0625-airy", "LC0625-J71RZ7", "Полусфера   ·   H100", "1100 × 1000 × 700 мм", "Потолок 3600 мм   ·   Отступ сверху 300 мм", "Стёкол H100  68   ·   Подвесов H200  34", "32,4 кг   ·   Без источников света", "072196B074E86B00679918D381E965840237E6C90B621B7DC97C63D8C7DC7D21", 171, 899.7293),
    #("LC0625-medium", "LC0625-45XAC4", "Полусфера   ·   H100", "1100 × 1000 × 700 мм", "Потолок 3600 мм   ·   Отступ сверху 300 мм", "Стёкол H100  104   ·   Подвесов H200  52", "49,6 кг   ·   Без источников света", "CB06FA59EDBD7F412A8EDD440AB628D562B4840DD87C7B80C59913ACE53B58C9", 261, 913.3151),
    #("LC0624-airy", "LC0624-EKK4Z2", "Каскад   ·   D30, H150", "1000 × 900 × 1600 мм", "Потолок 6200 мм   ·   Отступ сверху 600 мм", "Элементов 171   ·   Креплений 171", "9,9 кг   ·   Без источников света", "023F0CFA94C73472BB223C2EB6075F7E9383E96CFD5B3964D43758EA1A7D51FE", 514, 2286.2032),
    #("LC0624-medium", "LC0624-UAF0ZA", "Каскад   ·   D30, H150", "1000 × 900 × 1600 мм", "Потолок 6200 мм   ·   Отступ сверху 600 мм", "Элементов 501   ·   Креплений 501", "28,6 кг   ·   Без источников света", "47FA5B7D2A57C436B3721588006C52FB8885C2575CD529ACCEEAE5C3BE0437CF", 1504, 2286.2032),
    #("LC0627-airy", "LC0627-9WU44B", "Кольцо   ·   L300", "1800 × 1800 × 1050 мм", "Потолок 3600 мм   ·   Отступ сверху 300 мм", "Элементов 20   ·   Креплений 80", "43,5 кг   ·   Мощность 80 Вт", "64CFB6CBDB30320FF2ED576F8F33168948CE20C6B950289D5DF7A07CBFA97921", 221, 1381.0776),
    #("LC0627-medium", "LC0627-8PKOAY", "Кольцо   ·   L300", "1800 × 1800 × 1050 мм", "Потолок 3600 мм   ·   Отступ сверху 300 мм", "Элементов 25   ·   Креплений 100", "54,4 кг   ·   Мощность 100 Вт", "B1EBBC9368655F158672AB13EA014F9B484EB21EA2A690B1FA36080290F4AB40", 276, 1397.3101),
    #("LC0626-airy", "LC0626-2088O8", "Волна   ·   L400", "2400 × 1300 × 1100 мм", "Потолок 3600 мм   ·   Отступ сверху 300 мм", "Элементов 35   ·   Креплений 52", "187,5 кг   ·   Мощность 70 Вт", "4DEFEC810032203E569C5B2E5BEF481EE46980DE9745EF0A74E93B3E107341FD", 210, 1819.75),
    #("LC0626-medium", "LC0626-L7F8MS", "Волна   ·   L400", "2400 × 1300 × 1100 мм", "Потолок 3600 мм   ·   Отступ сверху 300 мм", "Элементов 71   ·   Креплений 106", "380,4 кг   ·   Мощность 142 Вт", "1F7AA6F1C89521922F4051CD13357F0FE724A8375AD687BCB4A0E3C7161B0BB3", 426, 1817.3693),
    #("LC0612-airy", "LC0612-0HZGE9", "Полусфера   ·   H300", "1400 × 1300 × 900 мм", "Потолок 3600 мм   ·   Отступ сверху 300 мм", "Элементов 50   ·   Креплений 100", "150,8 кг   ·   Мощность 100 Вт", "0CEBE1E0C0923608E89A5E0D99E391824487B5EBE12685F364744CF5FFCDF5F8", 401, 1051.391),
    #("LC0612-medium", "LC0612-VNVZJ0", "Полусфера   ·   H300", "1400 × 1300 × 900 мм", "Потолок 3600 мм   ·   Отступ сверху 300 мм", "Элементов 75   ·   Креплений 150", "226,1 кг   ·   Мощность 150 Вт", "83D35D4D9F18BED7B42BF094608CBE8541CB256C3FD973EEA3203C828A6C529C", 601, 1051.391)
  )
  fn fileHash p = (
    local hash = (dotNetClass "System.Security.Cryptography.SHA256").Create()
    local raw = (dotNetClass "System.IO.File").ReadAllBytes p
    local hex = (dotNetClass "System.BitConverter").ToString (hash.ComputeHash raw)
    hash.Dispose()
    substituteString hex "-" ""
  )
  fn customLayout p = (
    if toLower (getFilenameType p) != ".fbx" or (getFileSize p) > 67108864 do throw "Нужен FBX до 64 МБ / Choose an FBX up to 64 MB."
    local stamp = fileHash p
    local lines = (dotNetClass "System.IO.File").ReadAllLines p
    if lines.count < 30 or lines[1] != "; FBX 7.4.0 project file" or (findString lines[2] "; Vargov Design configurator") != 1 do throw "Нужен FBX из конфигуратора / Choose a Vargov configurator FBX."
    local mm = false
    local objs = 0
    local pts = 0
    local far = 0.0
    for line in lines do (
      if (trimLeft line) == "P: \"UnitScaleFactor\", \"double\", \"Number\", \"\",0.1" do mm = true
      if (findString line "Model::") != undefined do objs += 1
      if (findString line "P: \"Lcl Translation\"") != undefined do (
        local xyz = filterString line ","
        if xyz.count != 7 do throw "Неверные координаты / Invalid coordinates."
        local v = [xyz[5] as float, xyz[6] as float, xyz[7] as float]
        far = amax far (length v)
        pts += 1
      )
    )
    if (not mm) or pts != objs or pts < 1 or far <= 0 do throw "Формат FBX не поддерживается / Unsupported FBX layout."
    #(getFilenameFile p, getFilenameFile p, "", "", "", "", "", stamp, objs, far, p)
  )
  fn checkedFile rec = (
    local p = if rec.count == 11 then rec[11] else base + rec[1] + ".fbx"
    if not doesFileExist p do throw ("Файл не найден / File missing\n" + p)
    if fileHash p != rec[8] do throw "Файл отличается от проверенного FBX / FBX has changed."
    p
  )
  fn loadLayout rec = (
    if objects.count != 0 or maxFileName != "" do throw "Откройте новую пустую сцену / Open a new empty scene."
    local p = checkedFile rec
    local oneMM = units.decodeValue "1mm"
    if oneMM <= 0 do throw "Не удалось определить систему единиц."
    pluginManager.loadClass FBXIMP
    local err = undefined
    local ok = undefined
    local keys = #("Mode","Animation","SmoothingGroups","AxisConversion","UpAxis","ConvertUnit","ScaleConversion")
    local old = for k in keys collect FBXImporterGetParam k
    local push = FBXImporterSetParam "PushSettings"
    if (push as string) != "OK" do throw "Не удалось сохранить параметры FBX."
    try (
      FBXImporterSetParam "Mode" #create
      FBXImporterSetParam "Animation" false
      FBXImporterSetParam "SmoothingGroups" true
      FBXImporterSetParam "ScaleConversion" true
      FBXImporterSetParam "ConvertUnit" #mm
      FBXImporterSetParam "AxisConversion" true
      FBXImporterSetParam "UpAxis" #z
      ok = importFile p #noPrompt using:FBXIMP
    ) catch (err = getCurrentException())
    local pop = FBXImporterSetParam "PopSettings"
    -- Some FBX 2020 builds re-read the import preset during import.
    for i = 1 to keys.count do (
      if (FBXImporterGetParam keys[i]) != old[i] do FBXImporterSetParam keys[i] old[i]
    )
    for i = 1 to keys.count do (
      if (FBXImporterGetParam keys[i]) != old[i] do throw ("Проверьте параметр FBX " + keys[i])
    )
    if (pop as string) != "OK" do throw "Проверьте параметры импортёра FBX."
    if err != undefined do throw err
    if ok != true or geometry.count != rec[9] do throw "Импорт неполный. Не сохраняйте эту тестовую сцену."
    local far = 0.0
    for obj in geometry do far = amax far (length obj.pos)
    if far <= 0 do throw "Не удалось проверить расстановку."
    local relative = (far / rec[10])
    if (abs (relative / oneMM - 1)) > 0.0001 do (
      if (abs (relative - 1)) > 0.0001 do throw "Размеры не совпали. Не сохраняйте эту сцену."
      with animate off (
        for obj in objects where obj.parent == undefined do obj.transform = obj.transform * (scaleMatrix [oneMM,oneMM,oneMM])
      )
    )
    far = 0.0
    for obj in geometry do far = amax far (length obj.pos)
    if (abs (far/oneMM - rec[10])) > 0.5 do throw "Проверка масштаба не пройдена."
    true
  )
  rollout library "Vargov®Design  |  3D" width:372 height:414 (
    dropdownlist sku "Композиция / Composition" items:#("LC0631   ·   Скаты", "LC0630   ·   Дельфины", "LC0628   ·   Стрекозы", "LC0622   ·   Листья", "LC0629   ·   Водопад", "LC0625   ·   Минералы", "LC0624   ·   Воздушные змеи", "LC0627   ·   Гнёзда", "LC0626   ·   Ниши", "LC0612   ·   Рамы") selection:1 pos:[16,12] width:340
    radiobuttons density "Плотность / Density" labels:#("Воздушная / Airy","Средняя / Medium") default:1 columns:2 pos:[16,66] width:335
    label ident "" pos:[16,118] width:340
    label dims "" pos:[16,140] width:340
    label room "" pos:[16,162] width:340
    label countInfo "" pos:[16,184] width:340
    label totals "" pos:[16,206] width:340
    button preview "PNG  /  Preview" width:158 height:34 pos:[16,239]
    button insertFBX "Импорт FBX / Import" width:174 height:34 pos:[182,239]
    label statusText "Для импорта нужна новая пустая сцена." pos:[16,287] width:340 height:35
    button folder "Папка моделей / Folder" pos:[16,317] width:158 height:30
    button own "Свой FBX / Custom FBX" pos:[182,317] width:174 height:30
    label currentPath "" pos:[16,355] width:340 height:47
    fn selectedRec = options[2 * (sku.selection - 1) + density.state]
    fn refreshInfo = (
      local rec = selectedRec()
      ident.text = rec[2] + "    ·    " + rec[3]
      dims.text = rec[4]
      room.text = rec[5]
      countInfo.text = rec[6]
      totals.text = rec[7]
      statusText.text = "Нужна пустая сцена / Requires a new empty scene."
    )
    on library open do (
      currentPath.text = base
      refreshInfo()
    )
    on sku selected idx do refreshInfo()
    on density changed idx do refreshInfo()
    on folder pressed do (
      local selectedPath = getSavePath caption:"Папка FBX и PNG / Select the folder with FBX and PNG files"
      if selectedPath != undefined do (
        base = selectedPath + "\\"
        currentPath.text = base
        refreshInfo()
      )
    )
    on own pressed do (
      try (
        local p = getOpenFileName caption:"FBX из конфигуратора / Configurator export" types:"FBX (*.fbx)|*.fbx|"
        if p != undefined do (
          local rec = customLayout p
          if queryBox ("Импортировать в пустую сцену? / Import into an empty scene?\n\n" + p) title:"Vargov®Design" do (
            if loadLayout rec do statusText.text = ("OK  ·  " + rec[2])
          )
        )
      ) catch (messageBox (getCurrentException() as string) title:"Vargov®Design")
    )
    on preview pressed do (
      try (
        local rec = selectedRec()
        local pic = openBitmap (base + rec[1] + ".png")
        display pic
      ) catch (messageBox "Не удалось открыть PNG. Проверьте папку 3d/files.")
    )
    on insertFBX pressed do (
      try (
        local rec = selectedRec()
        if loadLayout rec do statusText.text = ("Импортирован " + rec[2] + ".")
      ) catch (messageBox (getCurrentException() as string) title:"Vargov®Design")
    )
  )
  createDialog library
)
