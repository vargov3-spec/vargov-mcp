-- Vargov Design | local 3ds Max 2020 positioning module
-- buildFn creates scene-local nodes only. It must not import/merge/reset the scene.
-- Return every new root in an array. Nested nodes need not be listed.
-- Model coordinates: millimetres, Z up. Supplied target: world coordinates in scene units.
global VargovPlace2020, VG3DPointMiss
struct VargovPlacement2020 (
  -- World-space normals only. Allow numerical noise (0.01 mm per metre).
  -- Testing Z alone loses small slopes when a float rounds Z to 1.
  fn levelNormal n = (
    local v = normalize n
    (abs v.z)>0.9999 and (v.x*v.x + v.y*v.y)<1.0e-10
  ),
  fn snappedCeiling obj p = (
    if obj==undefined or not (isValidNode obj) do return undefined
    if obj.isHidden or (superClassOf obj)!=GeometryClass do return undefined
    local eps = (units.decodeValue "1mm") * 0.1
    local delta = units.decodeValue "2mm"
    -- Verify the actual snapped object, including single-sided planes.
    for axis in #([0,0,1],[0,0,-1]) do (
      local hit = try(intersectRay obj (ray (p-axis*delta) axis))catch(undefined)
      if hit!=undefined and (distance hit.pos p)<=eps do (
        if not (levelNormal hit.dir) do return undefined
        return hit.pos
      )
    )
    undefined
  ),
  fn surfacePoint worldRay ortho:false = (
    if geometry.count==0 do return undefined
    -- A single-sided Plane can face either way. Trace both directions across
    -- the world bounds, then order all hits from the original view, not the
    -- back of the scene. Never look through a closer wall for a ceiling.
    local axis = normalize worldRay.dir
    local lo = geometry.min, hi = geometry.max
    local radius = (distance lo hi)*0.501 + (units.decodeValue "1mm")
    local along = dot (((lo+hi)*0.5)-worldRay.pos) axis
    local nearPos = if ortho then (worldRay.pos + axis*(along-radius)) else worldRay.pos
    local farPos = worldRay.pos + axis*(along+radius)
    local best = undefined
    local limit = 1.0e30
    for probe in #((ray nearPos axis),(ray farPos (-axis))) do (
      for h in (intersectRayScene probe) where (isValidNode h[1] and not h[1].isHidden) do (
        local d = dot (h[2].pos-nearPos) axis
        if d>=0 and d<limit do (best=h[2]; limit=d)
      )
    )
    if best==undefined do return undefined
    if (levelNormal best.dir) then best.pos else undefined
  ),
  -- pickPoint already gives us a point on the sight line. Projecting it
  -- to a rounded device pixel and back may displace it in a scaled viewport.
  fn pointRay p = (
    local tm = inverse (getViewTM())
    local forward = normalize (-tm.row3)
    if not (viewport.IsPerspView()) do return (ray p forward)
    local axis = p - tm.row4
    local depth = dot axis forward
    if (abs depth)<1.0e-8 do return undefined
    if depth<0 do axis = -axis
    ray tm.row4 (normalize axis)
  ),
  fn pickCeiling russian:false = (
    if maxOps.isInNonInteractiveMode() do throw "A world point is required in batch mode."
    local hint = if russian then "Укажите точку на горизонтальном потолке. ПКМ или Esc для отмены." else "Pick a point on a horizontal ceiling. Right-click or Esc to cancel."
    -- One user action, one pick. Return to the existing dialog on a miss.
    VG3DPointMiss=0
    displayTempPrompt hint 5000
    local p = in coordsys world (pickPoint snap:#3D prompt:("Vargov 3D | "+hint))
    if (classOf p)!=Point3 do return undefined
    if snapMode.active and snapMode.hit==true and snapMode.node!=undefined then (
      -- Never fall through to geometry behind a rejected snap.
      local pt = in coordsys world (snappedCeiling snapMode.node snapMode.worldHitPoint)
      if pt!=undefined and (distance pt p)<((units.decodeValue "1mm") * 0.1) do return pt
    ) else if geometry.count==0 then (
      if (levelNormal (getCPTM()).row3) do return p
    ) else (
      local viewRay = in coordsys world (pointRay p)
      if viewRay==undefined do (VG3DPointMiss=1; return undefined)
      local target = in coordsys world (surfacePoint viewRay ortho:(viewport.IsPerspView()==false))
      if target!=undefined do return target
    )
    VG3DPointMiss=1
    undefined
  ),
  fn insert buildFn anchorMM:[0,0,0] point:undefined label:"Vargov 3D" russian:false = (
    local target = if point==undefined then (pickCeiling russian:russian) else point
    if target==undefined or target==#rightClick or target==#escape do return undefined
    if (classOf anchorMM)!=Point3 or (classOf target)!=Point3 do throw "Invalid anchor or target."
    local scaleMM = units.decodeValue "1mm"
    if scaleMM<=0 or (theHold.getMaxUndoLevels()) < 1 do throw "Check system units and enable Undo."
    local prior = (selection as array)
    local existing = dotNetObject "System.Collections.Hashtable"
    for n in objects do existing.Add n.handle true
    local pivot = undefined
    local failure = undefined
    local roots = #()
    local xform = (transMatrix (-anchorMM)) * (scaleMatrix [scaleMM,scaleMM,scaleMM]) * (transMatrix target)
    undo "Vargov 3D" on with redraw off with animate off in coordsys world (
      try (
        local made = buildFn()
        if (classOf made)!=Array or made.count==0 do throw "Builder must return all new roots."
        local declared = dotNetObject "System.Collections.Hashtable"
        for n in made do (
          if not isValidNode n or (existing.ContainsKey n.handle) do throw "Builder returned an existing or invalid node."
          if not (declared.ContainsKey n.handle) do declared.Add n.handle true
        )
        for n in objects where not (existing.ContainsKey n.handle) do (
          if n.parent==undefined then (
            if not (declared.ContainsKey n.handle) do throw "Undeclared root in composition."
            append roots n
          ) else (
            if (existing.ContainsKey n.parent.handle) do throw "New node is parented to an existing object."
          )
        )
        if roots.count==0 do throw "No new roots."
        pivot = dummy name:(uniqueName (label+" ")) boxsize:([30,30,30]*scaleMM) pos:target
        for obj in roots do (
          obj.transform = obj.transform * xform
          obj.parent = pivot
        )
      ) catch (
        failure = getCurrentException() as string
        local added = for n in objects where not (existing.ContainsKey n.handle) collect n
        if added.count>0 do delete added
      )
      local now = selection as array
      local same = (now.count == prior.count)
      if same do for i=1 to prior.count where now[i]!=prior[i] do same=false
      if not same do (
        if prior.count==0 then clearSelection() else select prior
      )
    )
    if failure!=undefined do throw failure
    pivot
  )
)
VargovPlace2020 = VargovPlacement2020()
