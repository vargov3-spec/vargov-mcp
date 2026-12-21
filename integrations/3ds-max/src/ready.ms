-- Configurator-ready models. Load after placement.ms and authored.ms.
-- Like the gallery, these layouts are immutable. Only orient the whole wall light.
global VG3DArchiveJob, VargovPlace2020, VG3DAuthoredActive, VG3DReadyBasis, VG3DPointMiss

fn VG3DReadyBuild = (
  local nodes=VG3DAuthoredActive.build()
  if VG3DReadyBasis!=undefined do (
    for obj in nodes do obj.transform = obj.transform*VG3DReadyBasis
  )
  nodes
)

-- Intersect in both directions to support one-sided planes in interiors.
-- Use the frontmost face only. The local outward direction of LC0406-1 is -Y.
fn VG3DReadyWallFace worldRay ortho:false = (
  local axis=normalize worldRay.dir
  local lo=geometry.min, hi=geometry.max
  local radius=(distance lo hi)*0.501 + (units.decodeValue "1mm")
  local along=dot (((lo+hi)*0.5)-worldRay.pos) axis
  local nearPos=if ortho then (worldRay.pos + axis*(along-radius)) else worldRay.pos
  local farPos=worldRay.pos + axis*(along+radius)
  local best=undefined
  local limit=1.0e30
  for probe in #((ray nearPos axis),(ray farPos (-axis))) do (
    for h in (intersectRayScene probe) where (isValidNode h[1] and not h[1].isHidden) do (
      local d=dot (h[2].pos-nearPos) axis
      if d>=0 and d<limit do (best=h[2]; limit=d)
    )
  )
  if best==undefined do return undefined
  if (abs best.dir.z)>0.001 do return undefined
  local inward=normalize [best.dir.x,best.dir.y,0]
  if (dot inward axis)<0.0 do inward = -inward
  local up=[0,0,1]
  #(best.pos,(matrix3 (cross inward up) inward up [0,0,0]))
)

fn VG3DReadyPick wall ru = (
  if maxOps.isInNonInteractiveMode() do throw "Pick a world point in interactive mode."
  local hint=if wall then (
    if ru then "Укажите центр бра на вертикальной стене. ПКМ или Esc для отмены." else "Pick the centre of the sconce on a vertical wall. Right-click or Esc to cancel."
  ) else (
    if ru then "Укажите точку на полу под торшером. ПКМ или Esc для отмены." else "Pick a point on the floor under the lamp. Right-click or Esc to cancel."
  )
  VG3DPointMiss=0
  displayTempPrompt hint 5000
  local p=in coordsys world (pickPoint snap:#3D prompt:("Vargov 3D | "+hint))
  if (classOf p)!=Point3 do return undefined
  if geometry.count==0 do return #(p,undefined)
  local r=in coordsys world (VargovPlace2020.pointRay p)
  if r==undefined do (VG3DPointMiss=if wall then 2 else 3; return undefined)
  if wall then (
    local hit=in coordsys world (VG3DReadyWallFace r ortho:(viewport.IsPerspView()==false))
    if hit!=undefined do return hit
  ) else (
    local hitFloor=in coordsys world (VargovPlace2020.surfacePoint r ortho:(viewport.IsPerspView()==false))
    if hitFloor!=undefined do return #(hitFloor,undefined)
  )
  VG3DPointMiss=if wall then 2 else 3
  undefined
)

-- Anchors below are the measured contact faces in the original Max-space binary.
-- No scene path can be derived from the input; only these two archive names are accepted.
fn VG3DReadyArchiveAnchor sku variant = (
  case (sku+"|"+variant) of (
    "LC0370|0-":#(#floor,[0.015395,0.000000,-659.737580])
    "LC0373|s10000":#(#wall,[0.000000,45.859200,-785.795165])
    "LC0373|s10001":#(#wall,[-0.000100,45.855680,-769.007575])
    "LC0373|s10002":#(#wall,[0.014465,43.638270,-1085.889925])
    "LC0377|10004":#(#floor,[0.000000,0.000000,-1899.770020])
    "LC0377|10004a":#(#floor,[0.000000,0.000000,-1899.770020])
    "LC0378|10010":#(#floor,[0.035720,0.000070,-1898.946530])
    "LC0379|10008":#(#floor,[-0.000315,-0.000005,-1999.678680])
    "LC0379|10009":#(#floor,[-0.248440,0.000115,-1898.234860])
    "LC0380|10005":#(#floor,[-0.000615,-0.019150,-1899.213130])
    "LC0380|10006":#(#floor,[0.471705,0.000000,-2099.592040])
    "LC0380|10007":#(#floor,[0.471655,0.000000,-2099.741700])
    "LC0403|1w0000":#(#ceiling,[0.000050,0.000010,-499.999980])
    "LC0403|1w0001":#(#ceiling,[-0.000815,0.000650,-500.000000])
    "LC0403|1w0002":#(#ceiling,[0.000005,0.000035,-499.999980])
    "LC0403|1w0003":#(#ceiling,[0.000020,0.000045,-500.000010])
    "LC0406-1|1":#(#wall,[0.000000,54.510600,-799.320105])
    "LC0420|1a0000":#(#floor,[0.000000,0.037685,-2396.252200])
    "LC0484|0t":#(#floor,[-0.000005,-0.000005,-1903.570750])
    "LC0484|1t":#(#floor,[-0.000010,-0.000005,-1903.570780])
    "LC0484|2t":#(#floor,[0.000000,0.000000,-1903.435070])
    "LC0484|3t":#(#floor,[0.000000,-0.000005,-1903.598010])
    "LC0495|10001":#(#wall,[0.066645,63.008090,-1193.248325])
    "LC0495|10002":#(#wall,[-0.000415,63.008000,-1036.010525])
    "LC0495|10003":#(#wall,[-0.049295,63.008110,-2067.432125])
    "LC0495|10004":#(#wall,[0.000040,63.008060,-1326.030520])
    "LC0495|10005":#(#wall,[-0.000005,63.008040,-1343.247210])
    "LC0506|1q0000":#(#wall,[-0.000155,66.085420,-1139.866425])
    "LC0506|1q0002":#(#wall,[-0.007010,66.085420,-1193.043740])
    "LC0506|1q0003":#(#wall,[-0.006850,66.085410,-979.182170])
    "LC0506|1q0004":#(#wall,[-0.017645,66.085410,-1090.171290])
    "LC0506|1q0005":#(#wall,[0.000000,66.085410,-915.181245])
    "LC0506|1q0006":#(#wall,[-0.000080,66.085400,-860.277185])
    "LC0506|1q0007":#(#wall,[0.000020,66.085390,-783.695655])
    "LC0543|decor0001":#(#wall,[0.000000,50.349060,-718.871735])
    "LC0543|decor0002":#(#wall,[0.000000,50.349060,-718.871735])
    "LC0543|decor0004":#(#wall,[0.000005,100.365440,-1001.293610])
    "LC0543|decor0005":#(#wall,[0.000005,100.365440,-1001.293610])
    "LC0543-1|1new0001":#(#wall,[0.000000,50.349050,-718.871735])
    "LC0543-1|1w0000":#(#wall,[0.000000,50.349050,-718.871735])
    "LC0558|1":#(#floor,[0.000005,0.068850,-2269.260010])
    "LC0558|1a":#(#floor,[0.000005,0.068850,-2269.260010])
    "LC0559|1":#(#floor,[0.071350,0.000000,-2048.998290])
    "LC0559|1a":#(#floor,[0.071350,0.000000,-2048.998290])
    "LC0560|1":#(#floor,[0.000000,-0.129290,-2270.013920])
    "LC0560|1a":#(#floor,[0.000000,-0.129290,-2270.013920])
    "LC0561|10000":#(#wall,[0.000250,94.033410,-1630.816710])
    "LC0561|10001":#(#wall,[-0.000095,55.201870,-1630.816695])
    "LC0561|10002":#(#wall,[-0.000020,61.092440,-1218.675755])
    "LC0561|10003":#(#wall,[0.000565,76.425610,-1066.553610])
    "LC0561|10004":#(#wall,[-0.000070,70.823880,-1091.713735])
    "LC0561|1s0000":#(#wall,[0.000250,94.033410,-1630.816710])
    "LC0561|1s0001":#(#wall,[-0.000095,55.201870,-1630.816695])
    "LC0561|1s0002":#(#wall,[-0.000020,61.092440,-1218.675755])
    "LC0561|1s0003":#(#wall,[0.000565,76.425610,-1066.553610])
    "LC0561|1s0004":#(#wall,[-0.000070,70.823880,-1091.713735])
    "LC0562|10000":#(#floor,[-0.000025,0.000010,-2269.732420])
    "LC0562|10001":#(#floor,[0.000000,-0.000010,-2266.543060])
    "LC0562|10002":#(#floor,[0.000015,-0.000045,-2266.818360])
    "LC0563|1a0000":#(#wall,[-0.000195,59.617160,-755.308770])
    "LC0563|1a0001":#(#wall,[-0.000005,59.617120,-643.863865])
    "LC0563|1a0002":#(#wall,[0.000065,37.294740,-733.038935])
    "LC0563|1a0003":#(#wall,[0.000085,59.617120,-668.819200])
    "LC0563|1a0004":#(#wall,[-0.000030,37.294870,-1062.101810])
    "LC0563|1a0005":#(#wall,[-0.000170,37.294780,-845.561770])
    "LC0564|1":#(#wall,[-0.000005,30.305890,-741.877705])
    "LC0564|2":#(#wall,[-0.000005,30.305890,-741.877705])
    "LC0565|1a":#(#wall,[0.005780,63.509830,-988.505200])
    "LC0565|2a":#(#wall,[0.005780,63.509830,-988.505200])
    "LC0565|3a":#(#wall,[0.005780,63.509830,-988.505200])
    "LC0567|1":#(#wall,[-0.000005,43.740750,-881.202970])
    "LC0567|1a":#(#wall,[0.000000,43.740750,-881.202970])
    "LC0567|2a":#(#wall,[-0.000005,43.740750,-881.202970])
    "LC0569|2a":#(#floor,[0.000005,0.000000,-728.133510])
    "LC0572|10000":#(#ceiling,[0.021095,-0.002180,-500.000050])
    "LC0572|10001":#(#ceiling,[0.001575,0.021050,-500.000040])
    "LC0572|10002":#(#wall,[-0.028780,85.550150,-901.688965])
    "LC0572|10003":#(#wall,[0.002170,86.497170,-1099.217250])
    "LC0572|10004":#(#ceiling,[0.027500,-0.000030,-500.000050])
    "LC0572|10005":#(#ceiling,[0.000010,-0.004795,-500.000040])
    "LC0572|1a0000":#(#ceiling,[0.021095,-0.002180,-500.000050])
    "LC0572|1a0001":#(#ceiling,[0.001575,0.021050,-500.000040])
    "LC0572|1a0002":#(#wall,[-0.028780,85.550150,-901.688965])
    "LC0572|1a0003":#(#wall,[0.002170,86.497170,-1099.217250])
    "LC0572|1a0004":#(#ceiling,[0.027500,-0.000030,-500.000050])
    "LC0572|1a0005":#(#ceiling,[0.000010,-0.004795,-500.000040])
    "LC0575|10010":#(#wall,[0.000035,86.281190,-1291.365480])
    "LC0575|10011":#(#wall,[-0.000035,86.281160,-1019.971210])
    "LC0582|10013":#(#floor,[0.000010,0.000000,-3645.611940])
    "LC0582|1z0013":#(#floor,[0.000010,0.000000,-3645.611940])
    "LC0583|10015":#(#wall,[0.000000,24.465850,-799.902890])
    "LC0583|10016":#(#wall,[0.000000,24.465850,-799.902890])
    "LC0583|1z0015":#(#wall,[0.000000,24.465850,-799.902890])
    "LC0583|1z0016":#(#wall,[0.000000,24.465850,-799.902890])
    "LC0586|0":#(#floor,[-0.000010,0.000000,-2328.418240])
    "LC0586|1":#(#floor,[0.000000,0.007090,-2328.504390])
    "LC0586|2":#(#floor,[-0.000015,-0.000005,-2328.418250])
    "LC0593|10000":#(#floor,[0.000005,-0.026830,-2142.384380])
    "LC0593|1s0000":#(#floor,[0.000005,-0.026830,-2142.384380])
    "LC0593-1|10001":#(#floor,[-0.017190,-0.003055,-2149.350340])
    "LC0593-1|1s0001":#(#floor,[-0.017190,-0.003055,-2149.350340])
    "LC0593-2|10002":#(#floor,[0.000005,0.048895,-2182.001120])
    "LC0593-2|1s0002":#(#floor,[0.000005,0.048895,-2182.001120])
    "LC0594|10000":#(#wall,[0.000070,46.389400,-962.342930])
    "LC0594|10001":#(#wall,[-0.000020,46.389370,-1257.257430])
    "LC0594|10002":#(#wall,[0.000000,46.389370,-1372.925460])
    "LC0594|10003":#(#wall,[0.000080,46.389380,-1019.823955])
    "LC0594|1a0000":#(#wall,[0.000070,46.389400,-962.342930])
    "LC0594|1a0001":#(#wall,[-0.000020,46.389370,-1257.257430])
    "LC0594|1a0002":#(#wall,[0.000000,46.389370,-1372.925460])
    "LC0594|1a0003":#(#wall,[0.000080,46.389380,-1019.823955])
    "LC0594|1b0000":#(#wall,[0.000070,46.389400,-962.342930])
    "LC0594|1b0001":#(#wall,[-0.000020,46.389370,-1257.257430])
    "LC0594|1b0002":#(#wall,[0.000000,46.389370,-1372.925460])
    "LC0594|1b0003":#(#wall,[0.000080,46.389380,-1019.823955])
    "LC0595|10000":#(#floor,[0.028075,-0.000010,-944.719810])
    "LC0600|10004":#(#wall,[-0.000065,59.729020,-1136.682285])
    "LC0600|10008":#(#wall,[0.076720,63.461240,-1136.682190])
    "LC0600|1a0000":#(#wall,[-0.076715,63.461260,-1136.682235])
    "LC0600|1a0001":#(#wall,[-0.000030,63.726640,-1136.682220])
    "LC0600|1a0002":#(#wall,[-0.000065,59.729020,-1136.682285])
    "LC0600|1b0000":#(#wall,[-0.076715,63.461260,-1136.682235])
    "LC0600|1b0001":#(#wall,[-0.000030,63.726640,-1136.682220])
    "LC0600|1b0002":#(#wall,[-0.000065,59.729020,-1136.682285])
    "LC0600|1c0000":#(#wall,[-0.000030,63.726660,-1136.682220])
    "LC0600|1c0001":#(#wall,[-0.000030,63.726660,-1136.682220])
    "LC0600|1c0002":#(#wall,[-0.000030,63.726660,-1136.682220])
    "LC0602|1":#(#floor,[-0.000135,-0.000030,-2336.049100])
    "LC0602|1a":#(#floor,[-0.000135,-0.000030,-2336.049100])
    "LC0602|1b":#(#floor,[-0.000135,-0.000030,-2336.049100])
    "LC0602|1c":#(#floor,[-0.000135,-0.000030,-2336.049100])
    default:undefined
  )
)

fn VG3DInsertReady sku offset ru variant:"ready" archiveName:"scenes.bin" = (
  if VG3DAuthoredActive!=undefined do throw "Vargov 3D | Another placement is active."
  if (classOf offset)!=Integer and (classOf offset)!=Integer64 do throw "Vargov 3D | Invalid ready model index."
  if offset<0 or offset>2147483639 do throw "Vargov 3D | Invalid index."
  if (classOf sku)!=String or (classOf variant)!=String do throw "Vargov 3D | Invalid model key."
  if (findString sku "|")!=undefined or (findString variant "|")!=undefined do throw "Vargov 3D | Invalid model key."
  local source=undefined, surface=undefined, anchor=[0,0,0]
  if archiveName=="scenes.bin" and variant=="ready" then (
    local expected=case sku of (
      "LC0009":67992
      "LC0014":222612
      "LC0015":332192
      "LC0052":408856
      "LC0062":436292
      "LC0104":489048
      "LC0105":618604
      "LC0106":1073464
      "LC0126":1131128
      "LC0127":1149244
      "LC0142":1189124
      "LC0164":1312484
      "LC0217":1320652
      "LC0217-1":1421732
      "LC0228":1524924
      "LC0231":1638940
      "LC0273":1853040
      "LC0279":1863240
      "LC0280":1970080
      "LC0284":2217440
      "LC0287":2427868
      "LC0326":2441044
      "LC0327":2555900
      "LC0328":2649636
      "LC0329":2774332
      "LC0358":3001748
      "LC0406":3029900
      "LC0406-1":3114676
      "LC0433":3162420
      "LC0434":3316292
      "LC0463":3507404
      "LC0468":3537056
      "LC0487":3608200
      "LC0516":4501276
      "LC0537":4550608
      "LC0556":4831876
      "LC0579":4983904
      "LC0591":5199092
      "LC0597":5203716
      "LC0598":5232668
      "LC0606":5324688
      "LC0619":6151152
      "LC0620":6376912
      "LC0623":6746864
      default:undefined
    )
    if expected==undefined or expected!=offset do throw "Vargov 3D | Unknown ready model."
    source="scenes.bin"
    surface=case sku of (
      "LC0406-1":#wall
      "LC0606":#floor
      default:#ceiling
    )
  ) else (
    if archiveName!="authored.bin" do throw "Vargov 3D | Unknown scene source."
    local spec=VG3DReadyArchiveAnchor sku variant
    if spec==undefined do throw "Vargov 3D | Unknown fixed model."
    source="authored.bin"
    surface=spec[1]
    anchor=spec[2]
  )
  if theHold.Holding() or (theHold.SuperLevel())!=0 or theHold.RestoreOrRedoing() do throw "Finish the current operation first."
  local job=VG3DArchiveJob sku:sku variant:variant ru:ru archiveName:source
  local pivot=undefined
  VG3DReadyBasis=undefined
  VG3DAuthoredActive=job
  try (
    local chosen=if surface==#wall or surface==#floor then (
      VG3DReadyPick (surface==#wall) ru
    ) else (
      local p=VargovPlace2020.pickCeiling russian:ru
      if p==undefined then undefined else #(p,undefined)
    )
    if chosen!=undefined do (
      local basis=if chosen[2]==undefined then (matrix3 1) else chosen[2]
      -- Max uses row vectors. Translate contact point to zero, rotate, then
      -- apply system-unit scaling and the world pick through placement.insert.
      if anchor!=[0,0,0] or chosen[2]!=undefined do VG3DReadyBasis=(transMatrix (-anchor))*basis
      job.loadScene (offset as integer)
      pivot=VargovPlace2020.insert VG3DReadyBuild point:chosen[1] label:("Vargov "+sku+" "+variant) russian:ru
    )
  ) catch (
    VG3DReadyBasis=undefined
    VG3DAuthoredActive=undefined
    throw()
  )
  VG3DReadyBasis=undefined
  VG3DAuthoredActive=undefined
  pivot!=undefined
)
