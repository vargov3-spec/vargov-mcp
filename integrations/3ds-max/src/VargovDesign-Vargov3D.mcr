macroScript Vargov3D
category:"Vargov Design"
toolTip:"Vargov 3D"
buttonText:"Vargov 3D"
icon:#("VargovDesign3D",1)
(
  on execute do (
    local appDir = (getDir #userScripts) + "\\Vargov3D\\"
    if doesFileExist (appDir + "main.ms") then (
      fileIn (appDir + "cleanup.ms")
      fileIn (appDir + "main.ms")
    ) else if not maxOps.isInNonInteractiveMode() do messageBox "Restart 3ds Max to complete removal." title:"Vargov 3D"
  )
)
