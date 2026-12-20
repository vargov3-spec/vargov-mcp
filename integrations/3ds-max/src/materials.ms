-- Physical assignments by Multi/Sub material ID, NOT by slot or display name.
global VG3DAppDir
fn VG3DLoadMaterials sku ru = (
  local ids=case sku of (
    "LC0612":#(6,7,2,3,5,1,5)
    "LC0622":#(5,0,2,3,4,1,4)
    "LC0624":#(3,4,0,0,1,2,1)
    "LC0625":#(4,4,3,8,2,1,7)
    "LC0626":#(2,0,3,4,5,1,5)
    "LC0627":#(8,0,4,7,2,1,3)
    "LC0628":#(2,4,6,9,3,1,8,5)
    "LC0629":#(4,0,3,5,2,1,2)
    "LC0630":#(4,0,3,5,2,1,2)
    "LC0631":#(7,0,2,5,6,1,4)
    default:throw "Unknown Vargov article"
  )
  local warning=if ru then "Проверьте установку Corona и библиотеки материалов Vargov 3D." else "Check Corona and the Vargov 3D material library."
  if (findItem (for cls in material.classes collect cls as string) "CoronaLightMtl")==0 do throw warning
  local path=VG3DAppDir+"materials\\"+sku+".mat"
  if not doesFileExist path do throw warning
  local lib=loadTempMaterialLibrary path
  if lib==undefined or lib.count!=1 do throw warning
  local multi=lib[1]
  local resolved=for id in ids collect (
    if id==0 then undefined else (
      local k=findItem multi.materialIDList id
      if k==0 do throw warning
      local mat=multi.materialList[k]
      if mat==undefined or (not matchPattern ((classOf mat) as string) pattern:"Corona*") do throw warning
      mat
    )
  )
  resolved
)
