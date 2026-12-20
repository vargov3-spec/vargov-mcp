-- Vargov 3D | verified per-user installation and update.
(
  global Vargov3D_UpdateRoot, Vargov3D_UpdateNotice, Vargov3D_UpdateActive
  global Vargov3D_NeedMacro, Vargov3D_NeedToolbar, Vargov3D_LaunchOK
  global Vargov3D_RefreshOnly, Vargov3D_IconsUpdated
  if Vargov3D_UpdateActive==true do throw "Vargov 3D installation already in progress."
  local root=getFilenamePath (getSourceFileName())
  local engine=root+"Install.py"
  local launched=false
  fn digest p = (
    local hash=(dotNetClass "System.Security.Cryptography.SHA256").Create()
    local stream=(dotNetClass "System.IO.File").OpenRead p
    local hex=undefined
    try (hex=(dotNetClass "System.BitConverter").ToString (hash.ComputeHash stream))
    catch (stream.Dispose(); hash.Dispose(); throw())
    stream.Dispose()
    hash.Dispose()
    substituteString hex "-" ""
  )
  Vargov3D_UpdateRoot=root
  Vargov3D_UpdateActive=false
  Vargov3D_UpdateNotice=""
  Vargov3D_RefreshOnly=false
  try (
    if (maxVersion())[1] < 22000 do throw "3ds Max 2020+"
    if (digest engine)!="808652CBC593AE02C62CEE3570C490561FD1A68642864B5B1EAF19D27D983060" do throw "Invalid Vargov 3D installer."
    python.executeFile engine
    if Vargov3D_UpdateActive!=true do throw "Vargov 3D installation cancelled."
    -- The registered macro reads cleanup.ms and main.ms from disk on every
    -- invocation. Keep the existing action and toolbar registration intact.
    if Vargov3D_NeedMacro do (
      colorMan.reInitIcons()
      fileIn ((getDir #userMacros)+"\\VargovDesign-Vargov3D.mcr")
    )
    Vargov3D_LaunchOK=false
    macros.run "Vargov Design" "Vargov3D"
    if Vargov3D_LaunchOK!=true do throw "Vargov 3D could not start."
    launched=true
    python.execute "import sys; sys.modules['Vargov3D_InstallTransaction'].finish(True)"
    if Vargov3D_UpdateActive do throw "Installation could not be completed."
    if not maxOps.isInNonInteractiveMode() do (
      local iconsOK=true
      if not Vargov3D_NeedMacro do try (
        colorMan.reInitIcons()
        local iconPath=""
        local pathAPI=dotNetClass "System.IO.Path"
        local expected=(getDir #userIcons)+"\\VargovDesign3D_24i.bmp"
        if not (colorMan.resolveIconFolder "VargovDesign3D_24i.bmp" &iconPath) then iconsOK=false
        else if (toLower (pathAPI.GetFullPath iconPath))!=(toLower (pathAPI.GetFullPath expected)) do iconsOK=false
      ) catch (iconsOK=false)
      if Vargov3D_NeedToolbar then (
        fileIn ((getDir #userStartupScripts)+"\\Vargov3D-Toolbar.ms")
      ) else (
        Vargov3D_RefreshOnly=true
        try (
          fileIn ((getDir #userScripts)+"\\Vargov3D\\native.ms")
          python.executeFile ((getDir #userScripts)+"\\Vargov3D\\VargovToolbar.py")
        )
        catch (iconsOK=false)
        Vargov3D_RefreshOnly=false
        if not iconsOK then (
          messageBox "Инструмент обновлён. Сохраните сцену и перезапустите 3ds Max, чтобы обновить значок.\nUpdated. Save your scene and restart 3ds Max to refresh the icon." title:"Vargov 3D"
        ) else if Vargov3D_IconsUpdated do (
          try (displayTempPrompt "Если фон значка остался прежним, перезапустите 3ds Max. / If the old icon persists, restart 3ds Max." 10000) catch()
        )
      )
    )
    if Vargov3D_UpdateNotice!="" and not maxOps.isInNonInteractiveMode() do messageBox ("Backup files kept:\n"+Vargov3D_UpdateNotice) title:"Vargov 3D"
    true
  ) catch (
    local msg=getCurrentException() as string
    Vargov3D_RefreshOnly=false
    if Vargov3D_UpdateActive==true and not launched do (
      try (python.execute "import sys; sys.modules['Vargov3D_InstallTransaction'].finish(False)")
      catch (msg+="\nRollback incomplete. Keep any vg3-*.bak files.")
    )
    if Vargov3D_UpdateNotice!="" do msg+=("\nCheck the following paths:\n"+Vargov3D_UpdateNotice)
    if maxOps.isInNonInteractiveMode() then throw() else messageBox msg title:"Vargov 3D"
    false
  )
)
