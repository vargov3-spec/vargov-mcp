-- Vargov Design | 3ds Max 2020 | Corona
(
  global VG3DAppDir, VG3DArticles, VG3DJob, VG3DPlace, VG3DLoadMaterials
  global Vargov3D_2020_Window, Vargov3D_LaunchOK
  Vargov3D_LaunchOK=false
  if Vargov3D_2020_Window!=undefined do try (destroyDialog Vargov3D_2020_Window) catch ()
  Vargov3D_2020_Window=undefined
  VG3DAppDir=getFilenamePath (getSourceFileName())
  fileIn (VG3DAppDir+"placement.ms")
  fileIn (VG3DAppDir+"assembly.ms")
  fileIn (VG3DAppDir+"materials.ms")
  fileIn (VG3DAppDir+"live.ms")
  fileIn (VG3DAppDir+"available.ms")
  fileIn (VG3DAppDir+"authored.ms")
  fileIn (VG3DAppDir+"ready.ms")
  if not maxOps.isInNonInteractiveMode() do (
    python.executeFile (VG3DAppDir+"VargovLaunch.py")
    if Vargov3D_LaunchOK!=true do throw "Unable to open Vargov 3D."
  )
)
