-- Vargov Design | local 3ds Max 2020 positioning module
-- buildFn creates scene-local nodes only. It must not import/merge/reset the scene.
-- Return every new root in an array. Nested nodes need not be listed.
-- Model coordinates: millimetres, Z up. Supplied target: world coordinates in scene units.
global VargovPlace2020
struct VargovPlacement2020 (
  fn surfacePoint worldRay = (
    local best = undefined
    local limit = 1.0e30
    for h in (intersectRayScene worldRay) where not h[1].isHidden do (
      local d = distance worldRay.pos h[2].pos
      if d < limit do (best=h[2]; limit=d)
    )
    if best == undefined or (abs best.dir.z) < 0.999 then undefined else best.pos
  ),
  fn pickCeiling = (
    if maxOps.isInNonInteractiveMode() do throw "A world point is required in batch mode."
    local p = pickPoint snap:#3D prompt:"Vargov 3D | Pick a point on the ceiling. Right-click to cancel."
    if classOf p != Point3 do return undefined
    if snapMode.active and snapMode.hit==true and snapMode.node!=undefined do (
      if (distance snapMode.worldHitPoint p) < (units.decodeValue "0.1mm") do return p
    )
    local target = surfacePoint (mapScreenToWorldRay mouse.pos)
    if target == undefined do throw "Pick a visible horizontal ceiling face or use a 3D object snap."
    target
  ),
  fn insert buildFn anchorMM:[0,0,0] point:undefined label:"Vargov 3D" = (
    local target = if point==undefined then pickCeiling() else point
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
