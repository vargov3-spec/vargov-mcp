-- Native, modeless editing. No scene scripts or persistent callbacks.
global VG3DPrepared, VargovPlace2020
fn VG3DPick russian = (VargovPlace2020.pickCeiling russian:russian)
fn VG3DSelected = (
  if selection.count!=1 do return undefined
  local n=selection[1]
  if (getUserProp n "VDGroup")!=undefined do return n
  if (getUserProp n "VDOwner")==undefined do return undefined
  n.parent
)
-- A replacement marker makes the parameter revision part of native undo/redo.
-- Save slot numbers because child order can change after scene reload.
fn VG3DMembers head = (
  if not (isValidNode head) do return undefined
  if (classOf head.baseObject)!=Dummy do return undefined
  local owner=getUserProp head "VDGroup"
  if (classOf owner)!=String or head.children.count<3 do return undefined
  local parts=#(), marker=undefined, j=0
  parts.count=head.children.count-1
  for n in head.children do (
    if n.children.count!=0 or (getUserProp n "VDOwner")!=owner do return undefined
    j=getUserProp n "VDSlot"
    if (classOf j)!=Integer or j<0 or j>parts.count do return undefined
    if j==0 then (
      if marker!=undefined do return undefined
      marker=n
    ) else (
      if parts[j]!=undefined do return undefined
      parts[j]=n
    )
  )
  if marker==undefined or (getUserProp marker "VDCount")!=parts.count do return undefined
  if (classOf marker.baseObject)!=Dummy do return undefined
  #(parts,marker,owner)
)
fn VG3DRead head = (
  local info=VG3DMembers head
  if info==undefined then undefined else (getUserProp info[2] "VDState")
)
fn VG3DCheck head revision = (
  local info=VG3DMembers head
  if info==undefined do throw "Vargov: object has changed"
  if (getUserProp info[2] "VDState")!=revision do throw "Vargov: changed revision"
  local tm=(in coordsys world head.transform)
  if (distance tm.row3 [0,0,1])>0.0001 or (abs ((length tm.row1)-1))>0.0001 or (distance (cross tm.row3 tm.row1) tm.row2)>0.0001 or (abs tm.row1.z)>0.0001 do throw "Vargov: reset the group scale and tilt first."
  for obj in (info[1]+#(info[2],head)) do (
    if obj.modifiers.count!=0 or obj.position.isAnimated or obj.rotation.isAnimated or obj.scale.isAnimated do throw "Vargov: modified or animated object."
    if obj!=head and obj!=info[2] do (
      local kind=classOf obj.baseObject
      if kind!=Editable_Mesh and kind!=Cylinder do throw "Vargov: changed geometry."
      if kind==Cylinder and obj.height.isAnimated do throw "Vargov: animated wire."
      if (getUserProp obj "VDKind")!=(kind as string) do throw "Vargov: changed part."
    )
  )
  info
)
fn VG3DGuard = (
  if theHold.Holding() or (theHold.SuperLevel())!=0 or theHold.RestoreOrRedoing() or (theHold.getMaxUndoLevels())<1 do throw "Finish the current operation and enable Undo."
  if (units.decodeValue "1mm")<=0 do throw "Check system units."
)
fn VG3DRemoveNew head revision = (
  VG3DGuard()
  local info=VG3DCheck head revision
  theHold.SuperBegin()
  try (
    undo "Vargov 3D - cancel" on with redraw off (
      delete (info[1]+#(info[2],head))
      if isValidNode head do throw "Vargov: cannot remove preview."
    )
    theHold.SuperAccept "Vargov 3D - cancel"
  ) catch (
    theHold.SuperCancel()
    throw()
  )
  redrawViews()
  true
)
fn VG3DPreflight job parts = (
  local i=0
  for pair in job.positions do (
    local m=pair[1]
    for piece in m[2] do (
      i+=1
      if i>parts.count or (classOf parts[i].baseObject)!=Editable_Mesh do throw "Modified module"
    )
    for wire in m[3] do (
      if (pair[2]+wire[1]).z>=-8 do throw "Check drop height"
      i+=2
      if i>parts.count or (classOf parts[i-1].baseObject)!=Editable_Mesh or (classOf parts[i].baseObject)!=Cylinder do throw "Modified suspension"
    )
  )
  if i!=parts.count do throw "Invalid geometry count"
)
fn VG3DShift job parts tm = (
  local i=0
  for pair in job.positions do (
    local m=pair[1], base=pair[2]
    for piece in m[2] do (
      i+=1
      parts[i].transform=pair[3]*tm
    )
    for wire in m[3] do (
      local p=base+wire[1]
      if p.z>=-8 do throw "Check drop height"
      i+=1
      parts[i].transform=(transMatrix [p.x,p.y,0])*tm
      i+=1
      local lead=parts[i]
      if (classOf lead.baseObject)!=Cylinder do throw "Modified suspension"
      lead.transform=(transMatrix (p-[0,0,0.25]))*tm
      lead.height=(-p.z-0.75)
    )
  )
  if i!=parts.count do throw "Invalid geometry count"
)
fn VG3DLiveWrite head revision encoded layoutKey target = (
  VG3DGuard()
  local job=VG3DPrepared, info=undefined, reuse=false, owner=undefined
  local mm=units.decodeValue "1mm"
  if revision!="" then (
    info=VG3DCheck head revision
    owner=info[3]
    reuse=((getUserProp info[2] "VDLayout")==layoutKey)
  ) else (
    if (classOf target)!=Point3 do throw "Missing ceiling point"
    local guid=(dotNetClass "System.Guid").NewGuid()
    owner="V"+(guid.ToString "N")
  )
  job.prepare loadFinish:(not reuse)
  if reuse do VG3DPreflight job info[1]
  local failure=undefined
  with redraw off with animate off in coordsys world (
    theHold.SuperBegin()
    try (
      undo "Vargov 3D" on (
      if info==undefined do head=dummy name:(uniqueName ("Vargov "+job.sku+" ")) boxsize:([30,30,30]*mm) pos:target
      if info==undefined do setUserProp head "VDGroup" owner
      local tm=(scaleMatrix [mm,mm,mm])*head.transform
      local parts=#()
      if reuse then (
        parts=info[1]
        VG3DShift job parts tm
      ) else (
        parts=job.build()
        for i=1 to parts.count do (
          local obj=parts[i]
          obj.transform=obj.transform*tm
          obj.parent=head
          setUserProp obj "VDOwner" owner
          setUserProp obj "VDSlot" i
          setUserProp obj "VDKind" ((classOf obj.baseObject) as string)
        )
      )
      local marker=dummy name:(uniqueName "VD Settings ") boxsize:([1,1,1]*mm) pos:head.pos
      marker.parent=head
      setUserProp marker "VDOwner" owner
      setUserProp marker "VDSlot" 0
      setUserProp marker "VDCount" parts.count
      setUserProp marker "VDState" encoded
      setUserProp marker "VDLayout" layoutKey
      if info!=undefined do (
        if not reuse do delete info[1]
        delete info[2]
      )
      if (VG3DRead head)!=encoded do throw "Cannot store composition parameters"
      )
      theHold.SuperAccept "Vargov 3D"
    ) catch (
      failure=getCurrentException() as string
      theHold.SuperCancel()
    )
  )
  redrawViews()
  if failure!=undefined do throw failure
  head
)
