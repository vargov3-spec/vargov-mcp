-- Register the toolbar button only. Never run the tool or touch the scene on startup.
(
  local uiPath = (getDir #userScripts) + "\\Vargov3D\\VargovToolbar.py"
  if not (maxOps.isInNonInteractiveMode()) and doesFileExist uiPath do (
    try (
      fileIn ((getFilenamePath uiPath)+"native.ms")
      python.executeFile uiPath
    ) catch (format "Vargov 3D toolbar: %\n" (getCurrentException()))
  )
)
