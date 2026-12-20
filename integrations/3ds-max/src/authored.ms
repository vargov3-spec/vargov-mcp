-- Fixed author arrangements in mm, Max row matrices, Z up, ceiling at 0.
-- No FileIn, callbacks or paths derived from the variant. The scene manifest
-- points into the single local archive. Neither the archive nor any scene is saved.
global VG3DAppDir, VG3DAvailable, VG3DLoadMaterials, VargovPlace2020
global VG3DAuthoredActive

struct VG3DArchiveJob (
  archiveName="authored.bin", sku, variant, ru, fileBytes, groups, meshes, meshIndex,
  totalVerts=0, totalFaces=0, countNodes=0, palette, donor,
  tinted, tintIndex,

  fn checked value lo hi = (
    if value==undefined do throw "Vargov 3D | Truncated author data."
    if not (value>=lo and value<=hi) do throw "Vargov 3D | Invalid author data."
    value
  ),

  fn readXYZ stream = (
    local x=checked (readFloat stream) (-100000.0) 100000.0
    local y=checked (readFloat stream) (-100000.0) 100000.0
    local z=checked (readFloat stream) (-100000.0) 100000.0
    [x,y,z]
  ),

  fn atOffset stream address = (
    checked address 0 (fileBytes-8)
    fseek stream address #seek_set
    if (ftell stream)!=address do throw "Vargov 3D | Invalid author offset."
  ),

  fn loadMesh stream address = (
    local prior=findItem meshIndex address
    if prior!=0 do return prior
    local resumePos=ftell stream
    atOffset stream address
    if (readLong stream)!=20261222 do throw "Vargov 3D | Invalid mesh header."
    local nv=checked (readLong stream) 3 500000
    local nf=checked (readLong stream) 1 1000000
    totalVerts+=nv
    totalFaces+=nf
    if totalVerts>1000000 or totalFaces>2000000 do throw "Vargov 3D | Author mesh budget exceeded."
    if (ftell stream)>fileBytes-12*(nv+nf) do throw "Vargov 3D | Incomplete mesh."
    local extent=[0,0,0]
    local verts=for i=1 to nv collect (
      local p=readXYZ stream
      if (abs p.x)>extent.x do extent.x=abs p.x
      if (abs p.y)>extent.y do extent.y=abs p.y
      if (abs p.z)>extent.z do extent.z=abs p.z
      p
    )
    local faces=for i=1 to nf collect (
      local a=checked (readLong stream) 1 nv
      local b=checked (readLong stream) 1 nv
      local c=checked (readLong stream) 1 nv
      [a,b,c]
    )
    append meshes #(verts,faces,undefined,extent)
    append meshIndex address
    atOffset stream resumePos
    meshes.count
  ),

  fn getFinish role rgbValue = (
    local mat=palette[role]
    if mat==undefined and role>=3 do (
      if donor==undefined do donor=VG3DLoadMaterials "LC0631" ru
      mat=donor[role]
    )
    if mat==undefined do throw "Vargov 3D | Missing author material."
    if rgbValue==(-1) or role>3 do return mat
    local key=(role as string)+"_"+(rgbValue as string)
    local prior=findItem tintIndex key
    if prior!=0 do return tinted[prior]
    if ((classOf mat) as string)!="CoronaLegacyMtl" do return mat
    local r=bit.and (bit.shift rgbValue (-16)) 255
    local g=bit.and (bit.shift rgbValue (-8)) 255
    local b=bit.and rgbValue 255
    local shade=color r g b
    local applied=copy mat
    applied.name=sku+" | "+variant+" | "+key
    -- Only change the base colour for the selected finish. Retain authored maps.
    applied.colorDiffuse=shade
    if applied.levelRefract>0 do (

      applied.colorRefract=shade
    )
    append tinted applied
    append tintIndex key
    applied
  ),

  fn loadScene address = (
    if archiveName!="authored.bin" and archiveName!="scenes.bin" do throw "Unknown Vargov library."
    local sourcePath=VG3DAppDir+archiveName
    if not doesFileExist sourcePath do throw "Vargov 3D | Missing composition library."
    fileBytes=getFileSize sourcePath
    checked fileBytes 8 2147483647
    palette=VG3DLoadMaterials sku ru
    meshIndex=#()
    tintIndex=#()
    meshes=#()
    tinted=#()
    local stream=fopen sourcePath "rb"
    if stream==undefined do throw "Vargov 3D | Cannot open composition library."
    try (
      atOffset stream address
      if (readLong stream)!=20261221 do throw "Vargov 3D | Invalid author scene."
      local n=checked (readLong stream) 1 20000
      groups=for g=1 to n collect (
        local meshAddress=checked (readLong stream) 0 (fileBytes-12)
        local role=checked (readLong stream) 1 7
        local rgbValue=checked (readLong stream) (-1) 16777215
        local num=checked (readLong stream) 1 20000
        countNodes+=num
        if countNodes>21000 do throw "Vargov 3D | Too many instances."
        if (ftell stream)>fileBytes-48*num do throw "Vargov 3D | Incomplete instances."
        local slot=loadMesh stream meshAddress
        local finish=getFinish role rgbValue
        local poses=for i=1 to num collect (
          local ux=readXYZ stream, uy=readXYZ stream, uz=readXYZ stream, posMM=readXYZ stream
          if (abs (dot (cross ux uy) uz))<1.0e-12 do throw "Vargov 3D | Singular author transform."
          matrix3 ux uy uz posMM
        )
        #(slot,finish,poses)
      )
    ) catch (
      fclose stream
      throw()
    )
    fclose stream
    true
  ),

  -- PRS controllers can decompose a non-orthogonal matrix. Verify the effective
  -- transform in mm before moving to the host's coordinate system. The bound
  -- avoids a per-vertex pass except where a real displacement is possible.
  fn confirmPose obj tm rec = (
    local actual=obj.objectTransform
    local wantedDet=dot (cross tm.row1 tm.row2) tm.row3
    local observedDet=dot (cross actual.row1 actual.row2) actual.row3
    local tolerance=0.20+0.00001*(length tm.row4)
    local span=rec[4]
    local err=distance actual.row4 tm.row4
    err+=span.x*(distance actual.row1 tm.row1)
    err+=span.y*(distance actual.row2 tm.row2)
    err+=span.z*(distance actual.row3 tm.row3)
    local ok=(wantedDet*observedDet)>0
    if ok and (not (err<=tolerance)) do (
      for v in rec[1] while ok do ok=((distance (v*actual) (v*tm))<=tolerance)
    )
    if not ok do (
      local warning=if ru then "3ds Max изменил геометрию авторской композиции. Вставка отменена." else "3ds Max changed the authored geometry. Placement cancelled."
      throw warning
    )
    true
  ),

  fn build = (
    local made=#()
    for record in groups do (
      local rec=meshes[record[1]]
      for tm in record[3] do (
        local obj
        if rec[3]==undefined then (
          obj=mesh vertices:rec[1] faces:rec[2]
          update obj
          meshop.autoSmooth obj #all 42.0
          update obj
          rec[3]=obj
        ) else obj=instance rec[3]
        obj.name=uniqueName (sku+" "+variant+" "+((made.count+1) as string)+" ")
        obj.material=record[2]
        -- Preserve mirrors and unequal scales. No normalization, Euler or TRS round trip.
        obj.transform=tm
        confirmPose obj tm rec
        append made obj
      )
    )
    if made.count!=countNodes do throw "Vargov 3D | Author instance count mismatch."
    made
  )
)

fn VG3DBuildAuthored = (VG3DAuthoredActive.build())

fn VG3DInsertAuthored sku variant offset russian = (
  if VG3DAuthoredActive!=undefined do throw "Vargov 3D | Author placement already active."
  if (findItem VG3DAvailable sku)==0 do throw "Vargov 3D | Unknown author SKU."
  if (classOf variant)!=String or variant.count<1 or variant.count>96 do throw "Vargov 3D | Invalid variant."
  local chars="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-"
  for i=1 to variant.count do (
    if (findString chars (substring variant i 1))==undefined do throw "Vargov 3D | Invalid variant."
  )
  if (classOf offset)!=Integer and (classOf offset)!=Integer64 do throw "Vargov 3D | Invalid index."
  if offset<0 or offset>2147483639 do throw "Vargov 3D | Index out of range."
  if theHold.Holding() or (theHold.SuperLevel())!=0 or theHold.RestoreOrRedoing() do throw "Finish the current operation first."
  local job=VG3DArchiveJob sku:sku variant:variant ru:russian
  local pivot=undefined
  VG3DAuthoredActive=job
  try (
    local target=VargovPlace2020.pickCeiling russian:russian
    if target!=undefined do (
      job.loadScene (offset as integer)
      pivot=VargovPlace2020.insert VG3DBuildAuthored point:target label:("Vargov "+sku+" "+variant) russian:russian
    )
  ) catch (
    VG3DAuthoredActive=undefined
    throw()
  )
  VG3DAuthoredActive=undefined
  pivot!=undefined
)
