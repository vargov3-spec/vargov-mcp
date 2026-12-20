-- Vargov Design | 3ds Max 2020 | offline geometry in mm
global VargovPlace2020, VG3DAppDir, VG3DLoadMaterials
global VG3DArticles = #(
  "LC0631","LC0630","LC0629","LC0628","LC0627","LC0626","LC0625","LC0624","LC0622",
  "LC0612","LC0001","LC0002","LC0003","LC0004","LC0006","LC0007","LC0008","LC0010",
  "LC0012","LC0013","LC0016","LC0017","LC0018","LC0021","LC0024","LC0025","LC0026",
  "LC0027","LC0028","LC0029","LC0030","LC0031","LC0032","LC0033","LC0034","LC0036",
  "LC0037","LC0038","LC0043","LC0044","LC0046","LC0047","LC0049","LC0050","LC0051",
  "LC0054","LC0055","LC0056","LC0057","LC0058","LC0059","LC0060","LC0063","LC0064",
  "LC0065","LC0084","LC0085","LC0086","LC0087","LC0093","LC0094","LC0095","LC0096",
  "LC0099","LC0100","LC0101","LC0102","LC0103","LC0107","LC0108","LC0109","LC0113",
  "LC0114","LC0117","LC0118","LC0119","LC0124","LC0125","LC0128","LC0129","LC0130",
  "LC0131","LC0132","LC0133","LC0134","LC0135","LC0136","LC0137","LC0138","LC0139",
  "LC0141","LC0143","LC0144","LC0145","LC0146","LC0152","LC0153","LC0154","LC0155",
  "LC0156","LC0166","LC0166-1","LC0167","LC0169","LC0172","LC0173","LC0174","LC0175",
  "LC0176","LC0177","LC0178","LC0179","LC0183","LC0184","LC0189","LC0190","LC0202",
  "LC0203","LC0204","LC0216","LC0218","LC0220","LC0221","LC0224","LC0226","LC0227",
  "LC0229","LC0232","LC0235","LC0236","LC0254","LC0256","LC0260","LC0262","LC0263",
  "LC0264","LC0265","LC0267","LC0270","LC0271","LC0272","LC0274","LC0275","LC0276",
  "LC0277","LC0278","LC0281","LC0282","LC0283","LC0285","LC0286","LC0288","LC0289",
  "LC0290","LC0291","LC0293","LC0294","LC0295","LC0296","LC0297","LC0298","LC0299",
  "LC0300","LC0302","LC0307","LC0308","LC0310","LC0311","LC0319","LC0320","LC0332",
  "LC0333","LC0334","LC0335","LC0338","LC0342","LC0343","LC0346","LC0347","LC0348",
  "LC0349","LC0355","LC0359","LC0362","LC0365","LC0367","LC0368","LC0369","LC0371",
  "LC0372","LC0376","LC0381","LC0382","LC0383","LC0384","LC0385","LC0386","LC0387",
  "LC0395","LC0396","LC0398","LC0399","LC0400","LC0401","LC0404","LC0405","LC0408",
  "LC0411","LC0414","LC0415","LC0417","LC0421","LC0423","LC0425","LC0426","LC0428",
  "LC0429","LC0432","LC0435","LC0436","LC0438","LC0439","LC0440","LC0448","LC0449",
  "LC0450","LC0451","LC0452","LC0453","LC0454","LC0455","LC0456","LC0457","LC0458",
  "LC0460","LC0461","LC0462","LC0466","LC0467","LC0469","LC0470","LC0471","LC0472",
  "LC0473","LC0474","LC0475","LC0476","LC0477","LC0478","LC0479","LC0480","LC0481",
  "LC0482","LC0483","LC0486","LC0488","LC0489","LC0490","LC0491","LC0493","LC0494",
  "LC0496","LC0499","LC0501","LC0502","LC0503","LC0504","LC0505","LC0507","LC0508",
  "LC0509","LC0510","LC0511","LC0512","LC0513","LC0514","LC0519","LC0520","LC0521",
  "LC0522","LC0523","LC0524","LC0525","LC0526","LC0527","LC0528","LC0529","LC0530",
  "LC0531","LC0532","LC0533","LC0534","LC0535","LC0536","LC0538","LC0540","LC0541",
  "LC0542","LC0543-2","LC0544","LC0545","LC0545-1","LC0546","LC0547","LC0548","LC0549",
  "LC0550","LC0551","LC0552","LC0553","LC0554","LC0555","LC0566","LC0568","LC0570",
  "LC0571","LC0574","LC0576","LC0577","LC0578","LC0580","LC0581","LC0584","LC0585",
  "LC0587","LC0588","LC0590","LC0592","LC0596","LC0599","LC0601","LC0603","LC0604",
  "LC0605","LC0607","LC0610","LC0611","LC0613","LC0617","LC0621"
)
struct VG3DJob (
  sku, spanX, spanY, cloudH, topOffset, ru=true,
  g4Model, g4Hardware, g4Finish, lightCount=0,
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
  -- Poses use a local rigid transform. Contacts are projected onto the top
  -- surface in Python, so a tilted piece never tilts its ceiling fitting.
  fn addPart idx x y z basis:undefined envelope:undefined contacts:undefined = (
    local lamp=(idx==0)
    if lamp then (
      if g4Model==undefined or lightCount>=144 do throw "Invalid G4"
    ) else (
      if lightCount!=0 or positions.count>=144 or idx<1 or idx>models.count do throw "Invalid element"
    )
    local src=if lamp then g4Model else models[idx]
    local location=[x,y,z], dims=src[1], drops=src[3], tm=transMatrix location
    if basis!=undefined do (
      if envelope==undefined or contacts==undefined do throw "Invalid pose"
      if envelope.x<=0 or envelope.y<=0 or envelope.z<=0 do throw "Invalid envelope"
      if (abs ((length basis.row1)-1))>0.0001 or (abs ((length basis.row2)-1))>0.0001 or (abs ((length basis.row3)-1))>0.0001 do throw "Invalid rotation"
      if (distance (cross basis.row1 basis.row2) basis.row3)>0.0001 do throw "Invalid handedness"
      dims=envelope
      tm=basis*tm
      drops=for i=1 to src[3].count collect (
        local link=src[3][i], contact=link[1]*basis
        contact.z=checked contacts[i] (-0.025) (dims.z+0.025)
        if (abs contact.x)>dims.x*0.5+0.025 or (abs contact.y)>dims.y*0.5+0.025 do throw "Invalid drop position"
        #(contact,link[2])
      )
    )
    local m=#(dims,src[2],drops,src[1])
    if (abs x)+dims.x*0.5>spanX*0.5+0.025 or (abs y)+dims.y*0.5>spanY*0.5+0.025 do throw "Invalid footprint"
    if (z+dims.z)>(-topOffset+0.025) or z<(-topOffset-cloudH-0.025) do throw "Invalid cloud bounds"
    for other in positions do (
      local delta=location-other[2], limit=(dims+other[1][1])*0.5
      if (abs delta.x)<limit.x+4 and (abs delta.y)<limit.y+4 do throw (tr "Крепления слишком близко. Увеличьте размер." "Mounts are too close. Increase the footprint.")
    )
    append positions #(m,location,tm,lamp)
    if lamp do lightCount+=1
    true
  ),
  fn putMesh rec kind tm palette = (
    local obj
    if rec[3]==undefined then (
      obj=mesh vertices:rec[1] faces:rec[2]
      update obj
      meshop.autoSmooth obj #all 42.0
      update obj
      rec[3]=obj
    ) else obj=instance rec[3]
    obj.name=uniqueName (sku+" "+labels[kind]+" ")
    obj.material=palette[kind]
    obj.transform=tm
    obj
  ),
  fn build = (
    local added=#()
    for pair in positions do (
      local m=pair[1], base=pair[2]
      local palette=if pair[4] then g4Finish else finish
      local caps=if pair[4] then g4Hardware else hardware
      for piece in m[2] do append added (putMesh piece[2] piece[1] pair[3] palette)
      for wire in m[3] do (
        local p=base+wire[1], cap=caps[wire[2]]
        if p.z>=-8 do throw "Check drop height"
        append added (putMesh cap[2] 6 (transMatrix [p.x,p.y,0]) palette)
        local kind=if cap[1]>1 then 7 else 5
        local lead=cylinder pos:(p-[0,0,0.25]) radius:cap[1] height:(-p.z-0.75) sides:12 heightsegs:1 capsegs:1 smooth:true
        lead.name=uniqueName (sku+" "+labels[kind]+" ")
        lead.material=if (not pair[4]) and sku=="LC0628" and m[4].z>300 then palette[8] else palette[kind]
        append added lead
      )
    )
    added
  ),
  fn prepare loadFinish:true = (
    if positions.count-lightCount<2 do throw "Not enough elements"
    local lowZ=amin (for item in positions collect item[2].z)
    local highZ=amax (for item in positions collect (item[2].z+item[1][1].z))
    if (abs (highZ+topOffset))>0.025 or (abs (lowZ+topOffset+cloudH))>0.025 do throw "Cloud height mismatch"
    if loadFinish do (
      finish=VG3DLoadMaterials sku ru
      if lightCount>0 do g4Finish=VG3DLoadMaterials "LC0587" ru
    )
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
-- Only plain vertex / face arrays are cached between edit ticks.
global VG3DSourceCache=undefined
fn VG3DStart skuCode xSize ySize zSize topGap russian = (
  if xSize<=0 or xSize>15000 or ySize<=0 or ySize>15000 or zSize<=0 or zSize>20000 or topGap<100 or topGap>20000 do throw "Invalid size"
  VG3DPrepared=VG3DJob sku:skuCode spanX:xSize spanY:ySize cloudH:zSize topOffset:topGap ru:russian positions:#()
  if VG3DSourceCache==undefined or VG3DSourceCache[1]!=skuCode then (
    VG3DPrepared.loadGeometry()
    VG3DSourceCache=#(skuCode,VG3DPrepared.models,VG3DPrepared.hardware)
  ) else (
    VG3DPrepared.models=VG3DSourceCache[2]
    VG3DPrepared.hardware=VG3DSourceCache[3]
  )
  true
)
fn VG3DPush idx x y z = (VG3DPrepared.addPart idx x y z)
fn VG3DPushPose idx x y z ux uy uz offsetMM envelope heightsA heightsB = (
  local job=VG3DPrepared
  if idx==0 and job.g4Model==undefined do (
    -- Independent LC0587 template, without touching the main instance cache.
    local donor=VG3DJob sku:"LC0587" ru:job.ru positions:#()
    donor.loadGeometry()
    job.g4Model=donor.models[1]
    job.g4Hardware=donor.hardware
    if job.g4Model[3].count!=1 or job.g4Hardware[job.g4Model[3][1][2]][1]!=1.5 do throw "Invalid G4 supply"
  )
  local heights=#(heightsA.x,heightsA.y,heightsA.z,heightsB.x,heightsB.y,heightsB.z)
  job.addPart idx x y z basis:(matrix3 ux uy uz offsetMM) envelope:envelope contacts:heights
)
fn VG3DCommit = (
  VG3DPrepared.prepare()
  local head=VG3DPlace VG3DPrepared
  head!=undefined
)
fn VG3DClear = (
  if VG3DSourceCache!=undefined do (
    for m in VG3DSourceCache[2] do for piece in m[2] do piece[2][3]=undefined
    for cap in VG3DSourceCache[3] do cap[2][3]=undefined
  )
  VG3DPrepared=undefined
  true
)
