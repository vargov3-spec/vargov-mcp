-- Vargov Design | 3ds Max 2020 | offline geometry in mm
global VargovPlace2020, VG3DAppDir, VG3DLoadMaterials
global VG3DArticles = #("LC0631","LC0630","LC0629","LC0628","LC0627","LC0626","LC0625","LC0624","LC0622","LC0612")
struct VG3DJob (
  sku, spanX, spanY, cloudH, topOffset, ru=true,
  models, hardware, finish, positions, labels=#("Body","Inlay","Socket","LED","Cable","Mount","Wire"),
  fn tr a b = (if ru then a else b),
  fn checked n lo hi = (
    if n==undefined or n<lo or n>hi do throw "Vargov 3D | Invalid data"
    n
  ),
  fn vectorFrom bin = (
    local x=readFloat bin, y=readFloat bin, z=readFloat bin
    if x==undefined or y==undefined or z==undefined or abs x>10000 or abs y>10000 or abs z>10000 do throw "Invalid vertex"
    [x,y,z]
  ),
  fn shapeFrom bin = (
    local nv=checked (readLong bin) 3 20000
    local nf=checked (readLong bin) 1 40000
    local vv=for i=1 to nv collect (vectorFrom bin)
    local ff=for i=1 to nf collect (
      local a=checked (readLong bin) 1 nv
      local b=checked (readLong bin) 1 nv
      local c=checked (readLong bin) 1 nv
      [a,b,c]
    )
    #(vv,ff,undefined)
  ),
  fn loadGeometry = (
    if (findItem VG3DArticles sku)==0 do throw "Unknown Vargov article"
    local bin=fopen (VG3DAppDir+"data\\"+sku+".bin") "rb"
    if bin==undefined do throw "Missing geometry. Reinstall Vargov 3D."
    try (
      if (readLong bin)!=20261220 do throw "Wrong data format"
      local n=checked (readLong bin) 1 8
      local nh=checked (readLong bin) 1 2
      hardware=for i=1 to nh collect (
        local r=checked (readFloat bin) 0.2 2
        #(r,shapeFrom bin)
      )
      models=for i=1 to n collect (
        local dims=vectorFrom bin
        local np=checked (readLong bin) 1 8
        local parts=for j=1 to np collect (
          local code=checked (readLong bin) 1 4
          #(code,shapeFrom bin)
        )
        local nc=checked (readLong bin) 1 6
        local drops=for j=1 to nc collect (
          local p=vectorFrom bin
          #(p,checked (readLong bin) 1 nh)
        )
        #(dims,parts,drops)
      )
    ) catch (
      local msg=getCurrentException()
      fclose bin
      throw()
    )
    fclose bin
    true
  ),
  fn addPart idx x y z = (
    if positions.count>=144 or idx<1 or idx>models.count do throw "Invalid element"
    local m=models[idx], location=[x,y,z], dims=m[1]
    if (abs x)+dims.x*0.5>spanX*0.5+0.025 or (abs y)+dims.y*0.5>spanY*0.5+0.025 do throw "Invalid footprint"
    if (z+dims.z)>(-topOffset+0.025) or z<(-topOffset-cloudH-0.025) do throw "Invalid cloud bounds"
    for other in positions do (
      local delta=location-other[2], limit=(dims+other[1][1])*0.5
      if (abs delta.x)<limit.x+4 and (abs delta.y)<limit.y+4 do throw (tr "Крепления слишком близко. Увеличьте размер." "Mounts are too close. Increase the footprint.")
    )
    append positions #(m,location)
    true
  ),
  fn putMesh rec kind xyz = (
    local obj
    if rec[3]==undefined then (
      obj=mesh vertices:rec[1] faces:rec[2]
      update obj
      meshop.autoSmooth obj #all 42.0
      update obj
      rec[3]=obj
    ) else obj=instance rec[3]
    obj.name=uniqueName (sku+" "+labels[kind]+" ")
    obj.material=finish[kind]
    obj.pos=xyz
    obj
  ),
  fn build = (
    local added=#()
    for pair in positions do (
      local m=pair[1], base=pair[2]
      for piece in m[2] do append added (putMesh piece[2] piece[1] base)
      for wire in m[3] do (
        local p=base+wire[1], cap=hardware[wire[2]]
        if p.z>=-8 do throw "Check drop height"
        append added (putMesh cap[2] 6 [p.x,p.y,0])
        local kind=if cap[1]>1 then 7 else 5
        local lead=cylinder pos:(p-[0,0,0.25]) radius:cap[1] height:(-p.z-0.75) sides:12 heightsegs:1 capsegs:1 smooth:true
        lead.name=uniqueName (sku+" "+labels[kind]+" ")
        lead.material=if sku=="LC0628" and m[1].z>300 then finish[8] else finish[kind]
        append added lead
      )
    )
    added
  ),
  fn prepare = (
    if positions.count<2 do throw "Not enough elements"
    local lowZ=amin (for item in positions collect item[2].z)
    local highZ=amax (for item in positions collect (item[2].z+item[1][1].z))
    if (abs (highZ+topOffset))>0.025 or (abs (lowZ+topOffset+cloudH))>0.025 do throw "Cloud height mismatch"
    finish=VG3DLoadMaterials sku ru
    true
  )
)
global VG3DActive
fn VG3DBuildActive = (VG3DActive.build())
fn VG3DPlace job point:undefined = (
  local root=undefined
  VG3DActive=job
  try (
    root=VargovPlace2020.insert VG3DBuildActive point:point label:("Vargov "+job.sku) russian:job.ru
  ) catch (
    local reason=getCurrentException()
    VG3DActive=undefined
    throw()
  )
  VG3DActive=undefined
  root
)




-- Receive numbers only, never execute text entered in the dialog.
global VG3DPrepared
fn VG3DStart skuCode xSize ySize zSize topGap russian = (
  if xSize<=0 or xSize>15000 or ySize<=0 or ySize>15000 or zSize<=0 or zSize>20000 or topGap<100 or topGap>20000 do throw "Invalid size"
  VG3DPrepared=VG3DJob sku:skuCode spanX:xSize spanY:ySize cloudH:zSize topOffset:topGap ru:russian positions:#()
  VG3DPrepared.loadGeometry()
  true
)
fn VG3DPush idx x y z = (VG3DPrepared.addPart idx x y z)
fn VG3DCommit = (
  VG3DPrepared.prepare()
  local head=VG3DPlace VG3DPrepared
  head!=undefined
)
fn VG3DClear = (VG3DPrepared=undefined; true)
