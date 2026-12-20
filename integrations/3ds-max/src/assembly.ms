-- Vargov Design | 3ds Max 2020 | offline geometry in mm
global VargovPlace2020, VG3DAppDir, VG3DLoadMaterials
global VG3DArticles = #(
  #("LC0631","Скаты","Rays",2800,1600,2900,1),
  #("LC0630","Дельфины","Dolphins",2000,1300,1250,2),
  #("LC0629","Водопад","Waterfall",1700,950,1150,3),
  #("LC0628","Стрекозы","Dragonflies",1900,1200,2300,1),
  #("LC0627","Гнёзда","Nests",1800,1800,1350,5),
  #("LC0626","Ниши","Niches",2400,1300,1400,2),
  #("LC0625","Минералы","Minerals",1100,1000,1000,4),
  #("LC0624","Воздушные змеи","Kites",1000,900,2200,1),
  #("LC0622","Листья","Leaves",1700,800,1150,3),
  #("LC0612","Рамы","Frames",1400,1300,1200,4)
)
struct VG3DJob (
  sku, spanX, spanY, dropH, formID, ru=true,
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
    if (findItem (for row in VG3DArticles collect row[1]) sku)==0 do throw "Unknown Vargov article"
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
  fn plan = (
    if formID<1 or formID>5 or spanX>15000 or spanY>15000 or dropH>20000 do throw (tr "Проверьте форму и размеры." "Check shape and dimensions.")
    local widest=0.0, deepest=0.0, tallest=0.0
    for m in models do (
      widest=amax widest m[1].x
      deepest=amax deepest m[1].y
      tallest=amax tallest m[1].z
    )
    local stepX=widest+24, stepY=deepest+24
    local isRound=(formID==4 or formID==5)
    local minX=if isRound then 3*stepX else 2*stepX
    local minY=if isRound then 3*stepY else 2*stepY
    local top=tallest+120
    if spanX<minX or spanY<minY or dropH<top do (
      local limits=for v in #(minX,minY,top) collect ((ceil v) as integer) as string
      throw ((tr "Минимум для этой формы, мм   " "Minimum for this shape, mm   ")+limits[1]+" × "+limits[2]+" × "+limits[3])
    )
    local pts=#()
    if formID==5 then (
      -- The diagonal of the envelope must fit the chord between adjacent centres.
      local ratio=sqrt ((stepX/(spanX-widest))^2+(stepY/(spanY-deepest))^2)
      local n=4*((floor (180.0/(asin ratio)/4)) as integer)
      n=amin 120 (amax 4 n)
      for i=0 to (n-1) do (
        local theta=360.0*i/n
        append pts [(cos theta),(sin theta),(0.5+0.5*(sin (theta*2+35)))]
      )
    ) else (
      local nx=amin 100 (floor (spanX/stepX) as integer)
      local ny=amin 100 (floor (spanY/stepY) as integer)
      while nx*ny>144 do (if nx>=ny then nx-=1 else ny-=1)
      if formID==4 do (
        if mod nx 2==0 do nx-=1
        if mod ny 2==0 do ny-=1
      )
      for iy=1 to ny do for ix=1 to nx do (
        local u=(ix-1)*2.0/(nx-1)-1.0, v=(iy-1)*2.0/(ny-1)-1.0
        local r2=u*u+v*v
        if formID!=4 or r2<=1.00001 do (
          local noise=0.5+0.5*(sin (ix*139.51+iy*71.7))
          local t=case formID of (
            1: (0.84*(1-u)*0.5 + 0.16*noise)
            2: (0.5+0.46*(sin (u*155+v*50))+0.04*noise)
            3: noise
            4: (sqrt (amax 0.0 (1.0-r2)))
          )
          append pts [u,v,t]
        )
      )
    )
    local zMin=amin (for p in pts collect p.z), zMax=amax (for p in pts collect p.z)
    positions=for i=1 to pts.count collect (
      local p=pts[i]
      local m=models[1+(mod (i-1) models.count)]
      local z=if (zMax-zMin)<0.0001 then 1.0 else (p.z-zMin)/(zMax-zMin)
      local center=[p.x*(spanX-m[1].x)*0.5,p.y*(spanY-m[1].y)*0.5,-top-(dropH-top)*z]
      #(m,center)
    )
    -- Each gap is checked against both actual plan envelopes, including mounts.
    for i=1 to positions.count do for j=1 to (i-1) do (
      local a=positions[i], b=positions[j]
      local delta=a[2]-b[2], sum=(a[1][1]+b[1][1])*0.5
      if (abs delta.x)<sum.x+4 and (abs delta.y)<sum.y+4 do throw (tr "Крепления слишком близко. Увеличьте размер." "Mounts are too close. Increase the footprint.")
    )
    positions.count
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
    loadGeometry()
    plan()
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
    root=VargovPlace2020.insert VG3DBuildActive point:point label:("Vargov "+job.sku)
  ) catch (
    local reason=getCurrentException()
    VG3DActive=undefined
    throw()
  )
  VG3DActive=undefined
  root
)
