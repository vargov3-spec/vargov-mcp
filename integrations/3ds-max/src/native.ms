-- Autodesk 3ds Max 2020 SDK. Work only on Main Toolbar and our own macro.
global Vargov3D_Native
global Vargov3D_LastButton
struct Vargov3D_NativeAccess (
  fn fromUI num = (
    local pos = #(-1,-1)
    local xml = dotNetObject "System.Xml.XmlDocument"
    try (xml.XmlResolver = undefined) catch ()
    local config = cui.getConfigFile()
    if not doesFileExist config do return pos
    xml.Load config
    local rows = xml.SelectNodes "//Window[@objectName='Main Toolbar']/Items/Item"
    if rows.count != num do return pos
    local x = xml.SelectSingleNode "//Window[@objectName='Main Toolbar']/Items/Item[@actionTableID='52510' and @actionID='49093']"
    local v = xml.SelectSingleNode "//Window[@objectName='Main Toolbar']/Items/Item[@actionID='Vargov3D`Vargov Design' or (@tip='Vargov 3D' and @imageName='VargovDesign3D')]"
    if x!=undefined do pos[1]=(x.SelectNodes "preceding-sibling::Item").count
    if v!=undefined do pos[2]=(v.SelectNodes "preceding-sibling::Item").count
    pos
  ),
  fn byX a b = (a[1]-b[1]),
  fn isControl obj kind = (
    if obj==undefined then false else try ((obj.GetType()).Name==kind) catch (false)
  ),
  fn haveButton = (
    local last=Vargov3D_LastButton
    if last==undefined or last.count<6 or last[6]==0 do return false
    local rows=windows.getChildrenHWND last[1] parent:last[1]
    if rows==undefined do return false
    for row in rows where row[1]==last[6] and (toLower row[4])=="custbutton" do return true
    false
  ),
  fn macroFor sdk = (
    local entry = sdk.MacroScriptDir.FindMacro "Vargov Design" "Vargov3D"
    if entry==undefined do entry = sdk.MacroScriptDir.FindMacro "Vargov3D" "Vargov Design"
    entry
  ),
  -- Macro buttons all report control ID zero. Verify the live child and
  -- the layout of its row before using a slot. Never remove by cached position.
  fn inspectBar sdk bar = (
    local xs = -1
    local owned = -1
    local marker = 0
    local live = 0
    local buttonH = 31
    local children = #()
    for ix = 0 to (bar.NumItems - 1) do (
      local id = bar.GetItemID ix
      if id==50034 or id==50035 or id==50010 or id==50011 do marker+=1
    )
    if marker>=3 do (
      local macroEntry=macroFor sdk
      for child in (windows.getChildrenHWND bar.Hwnd parent:bar.Hwnd) do (
        local area=windows.getWindowPos child[1]
        if area!=undefined do append children #(area.x,child[1],toLower child[4],area.h,area.y,area.w)
      )
      qsort children byX
      local offset=bar.NumItems-children.count
      local anchored=(offset==0)
      local axis=if anchored then children[1][5]+children[1][4]*0.5 else 0
      if anchored do for c=1 to children.count do (
        local item=children[c]
        if item[6]<=0 or item[4]<=0 do anchored=false
        if c>1 and (children[c-1][1]+children[c-1][6])>item[1]+1 do anchored=false
        if item[5]>axis or (item[5]+item[4])<axis do anchored=false
      )
      for c=1 to children.count do (
        local ix=c-1+offset
        local item=children[c]
        if item[3]=="custbutton" do (
          local btn=sdk.GetICustButton (dotNetObject "System.IntPtr" item[2])
          if isControl btn "ICustButton" do (
            try (
              local md=btn.MacroButtonData
              if md!=undefined do (
                if md.Tip=="XSMP" and md.Label=="XSMP" and anchored do xs=ix
                if md.Tip=="Vargov 3D" and md.Label=="Vargov 3D" and md.ImageName=="VargovDesign3D" do (
                  live=item[2]
                  if anchored and ix>=0 and (bar.GetItemID ix)==0 and macroEntry!=undefined and md.MacroScriptID==(macroEntry.Id as integer) do owned=ix
                )
              )
            ) catch ()
            try(sdk.ReleaseICustButton btn) catch()
          )
          if item[4]>=16 and item[4]<=96 do buttonH=item[4]
        )
      )
    )
    #(xs,owned,marker,bar.NumItems,live,buttonH,children.count)
  ),
  fn processBar sdk bar mode state = (
    if mode==#inspect do return state
    if mode==#remove do (
      if state[2]>=0 and state[5]!=0 do bar.DeleteTools state[2] 1
      Vargov3D_LastButton=undefined
      return inspectBar sdk bar
    )
    if state[5]!=0 do (
      Vargov3D_LastButton=#(bar.Hwnd,bar.NumItems,state[1],state[2],cui.getConfigFile(),state[5])
      return state
    )
    if state[1]<0 and state[3]<3 do return state
    local entry = macroFor sdk
    if entry==undefined do throw "Vargov 3D macro not loaded."
    local data = sdk.MacroButtonData.Create (entry.Id as integer) "Vargov 3D" "Vargov 3D" 0 "VargovDesign3D"
    local item = sdk.ToolMacroItem.Create (state[6]+1) state[6] data 31
    local slot = if state[1]>=0 then (state[1]+1) else state[4]
    local before=for c in windows.getChildrenHWND bar.Hwnd parent:bar.Hwnd collect c[1]
    bar.AddTool item slot
    if bar.NumItems!=state[4]+1 do return undefined
    local created=for c in windows.getChildrenHWND bar.Hwnd parent:bar.Hwnd where (toLower c[4])=="custbutton" and (findItem before c[1])==0 collect c[1]
    local live=if created.count==1 then created[1] else 0
    Vargov3D_LastButton=#(bar.Hwnd,bar.NumItems,state[1],slot,cui.getConfigFile(),live)
    #(state[1],slot,state[3],bar.NumItems,live,state[6])
  ),
  fn run mode = (
    if mode==#add and haveButton() do (
      local last=Vargov3D_LastButton
      return #(last[3],last[4],4,last[2],last[6])
    )
    local sdk=(dotNetClass "Autodesk.Max.GlobalInterface").Instance
    local all = for x in windows.getChildrenHWND #max where (toLower x[4])=="custtoolbar" and (windows.getChildrenHWND x[1] parent:x[1]).count>=30 collect x[1]
    local best=undefined
    for hwnd in all do (
      local bar = sdk.GetICustToolbar (dotNetObject "System.IntPtr" hwnd)
      if isControl bar "ICustToolbar" do (
        local issue=undefined
        try (
          if bar.NumItems>8 do (
            local state = inspectBar sdk bar
            if state[1]>=0 or state[3]>=3 do (
              best=processBar sdk bar mode state
            )
          )
        ) catch (issue=getCurrentException() as string)
        try(sdk.ReleaseICustToolbar bar) catch()
        if issue!=undefined do throw issue
      )
      if best!=undefined do exit
    )
    best
  )
)
Vargov3D_Native=Vargov3D_NativeAccess()
