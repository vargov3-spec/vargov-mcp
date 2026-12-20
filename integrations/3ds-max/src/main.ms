-- Vargov Design | 3ds Max 2020 | Corona
(
  global VG3DAppDir, VG3DArticles, VG3DJob, VG3DPlace, VG3DLoadMaterials
  global Vargov3D_2020_Window, Vargov3D_Uninstall
  if Vargov3D_2020_Window!=undefined do try (destroyDialog Vargov3D_2020_Window) catch ()
  VG3DAppDir=getFilenamePath (getSourceFileName())
  fileIn (VG3DAppDir+"placement.ms")
  fileIn (VG3DAppDir+"assembly.ms")
  fileIn (VG3DAppDir+"materials.ms")
  rollout chooser "Vargov®Design   |   3D" width:368 height:368 (
    local ru=true, currentRow=1
    label brand "Vargov®Design   /   Corona" pos:[16,14] width:234 height:18
    button langBtn "EN" pos:[306,9] width:46 height:25
    label skuTitle "Артикул" pos:[16,46] width:332
    edittext codeField "" pos:[12,64] width:91 height:21
    dropdownList skuPick "" pos:[114,64] width:238 items:#()
    label measures "Размер композиции, мм" pos:[16,102] width:332
    label capX "Длина" pos:[16,125] width:101
    label capY "Ширина" pos:[131,125] width:101
    label capZ "Высота" pos:[246,125] width:101
    spinner dimX "" pos:[16,144] width:104 type:#integer range:[1,15000,2800] scale:10
    spinner dimY "" pos:[131,144] width:104 type:#integer range:[1,15000,1600] scale:10
    spinner dimZ "" pos:[246,144] width:104 type:#integer range:[1,20000,2900] scale:10
    label note "Высота от потолка до нижнего края." pos:[16,170] width:336
    label formTitle "Форма" pos:[16,198] width:332
    dropdownList shapePick "" pos:[16,216] width:336 items:#()
    label finishNote "" pos:[16,247] width:336 height:28
    button placeBtn "Выбрать точку на потолке" pos:[16,279] width:336 height:39
    label shortHelp "ПКМ для отмены. Ctrl+Z отменяет всю вставку." pos:[16,334] width:255 height:26
    button removeBtn "Удалить" pos:[278,328] width:74 height:24
    fn tr a b = (if ru then a else b)
    fn describe = (
      finishNote.text=case VG3DArticles[currentRow][1] of (
        "LC0629": (tr "Белый корпус без внешней текстуры." "White body without external bitmap.")
        "LC0612": (tr "Рамы с подсветкой. Материалы Corona." "Illuminated frames with Corona materials.")
        "LC0626": (tr "Ниши с подсветкой. Материалы Corona." "Illuminated niches with Corona materials.")
        "LC0627": (tr "Гнёзда с подсветкой. Материалы Corona." "Illuminated nests with Corona materials.")
        default: (tr "Декоративный вариант без ламп. Материалы Corona." "Decorative version without lamps. Corona materials.")
      )
    )
    fn setArticle index defaults:true = (
      local row=VG3DArticles[index]
      currentRow=index
      skuPick.selection=index
      codeField.text=row[1]
      if defaults do (
        dimX.value=row[4]
        dimY.value=row[5]
        dimZ.value=row[6]
        shapePick.selection=row[7]
      )
      describe()
    )
    fn resolveSKU = (
      local words=filterString (toUpper codeField.text) " \t"
      if words.count==1 do (
        local code=words[1]
        if code.count==4 do code="LC"+code
        for i=1 to VG3DArticles.count where VG3DArticles[i][1]==code do return i
      )
      undefined
    )
    fn translateWindow = (
      local priorForm=shapePick.selection
      langBtn.text=tr "EN" "RU"
      skuTitle.text=tr "Артикул" "Article"
      skuPick.items=for row in VG3DArticles collect (row[1]+"    "+(tr row[2] row[3]))
      measures.text=tr "Размер композиции, мм" "Dimensions, mm"
      capX.text=tr "Длина" "Length"
      capY.text=tr "Ширина" "Width"
      capZ.text=tr "Высота" "Drop"
      note.text=tr "Высота от потолка до нижнего края." "Drop from the ceiling to the lowest point."
      formTitle.text=tr "Форма" "Shape"
      shapePick.items=if ru then #("Каскад","Волна","Объём","Купол","Кольцо") else #("Cascade","Wave","Volume","Dome","Ring")
      placeBtn.text=tr "Выбрать точку на потолке" "Pick a ceiling point"
      shortHelp.text=tr "ПКМ для отмены. Ctrl+Z отменяет всю вставку." "Right-click to cancel. Ctrl+Z to undo."
      removeBtn.text=tr "Удалить" "Uninstall"
      setArticle currentRow defaults:false
      if priorForm!=undefined and priorForm>0 do shapePick.selection=priorForm
    )
    on chooser open do (translateWindow(); setArticle 1)
    on langBtn pressed do (local prior=codeField.text; ru=not ru; translateWindow(); codeField.text=prior)
    on skuPick selected i do if i>0 do setArticle i
    on codeField changed txt do (
      local idx=resolveSKU()
      if idx!=undefined then (
        currentRow=idx
        skuPick.selection=idx
        describe()
      ) else (skuPick.selection=0; finishNote.text=tr "Выберите артикул из списка." "Choose a listed article.")
    )
    on codeField entered txt do (
      local i=resolveSKU()
      if i!=undefined then setArticle i defaults:(currentRow!=i) else finishNote.text=tr "Выберите артикул из списка." "Choose a listed article."
    )
    on removeBtn pressed do if Vargov3D_Uninstall() do destroyDialog chooser
    on placeBtn pressed do (
      placeBtn.enabled=false
      try (
        local i=resolveSKU()
        if i==undefined do throw (tr "Выберите артикул из списка." "Choose a listed article.")
        setArticle i defaults:false
        local row=VG3DArticles[i]
        local job=VG3DJob sku:row[1] spanX:dimX.value spanY:dimY.value dropH:dimZ.value formID:shapePick.selection ru:ru
        job.prepare()
        local head=VG3DPlace job
        if head!=undefined do shortHelp.text=(tr "Добавлено   " "Added   ")+row[1]+"   ·   Ctrl+Z"
      ) catch (messageBox (getCurrentException() as string) title:"Vargov 3D")
      placeBtn.enabled=true
    )
  )
  Vargov3D_2020_Window=chooser
  if not maxOps.isInNonInteractiveMode() do createDialog chooser
)
