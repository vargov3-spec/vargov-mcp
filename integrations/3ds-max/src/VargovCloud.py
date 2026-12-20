# -*- coding: utf-8 -*-
"""Placement in mm. The origin is at the ceiling, +Z points upwards."""
from __future__ import division, unicode_literals
import math
import os
import struct

def _profile(key, lo, hi, i):
    # The three open shells follow the lower surface. Other forms use
    # the available thickness of the envelope at this particular XY.
    t = (0.5 + i * 0.618033988749895) % 1.0
    if key in ('dome', 'cone', 'pyramid'):
        return hi
    if key in ('bowl', 'bio', 'drop', 'cascade'):
        t = 0.76 + 0.24 * t
    elif key in ('wave', 'tiers', 'helix', 'spiral', 'vortex', 'wedge'):
        t = 0.38 + 0.24 * t
    elif key in ('sphere', 'ring', 'lens'):
        t = 0.16*t if i % 2 else 1.0 - 0.16*t
    return lo + (hi - lo) * t

_MAX_COUNT = 144
# Keep one shape and one XY layout per dialog. Z controls and custom counts can
# then reuse the placement work. Return fresh result tuples on every request.
_cloud_grid = {}
_cloud_cache = {}


def _samples(folder, form, ru):
    path = os.path.join(folder, 'forms', 'cloud.bin')
    key = (path, form['offset'], form['count'], os.path.getmtime(path))
    if key not in _cloud_grid:
        with open(path, 'rb') as src:
            src.seek(form['offset'])
            raw = src.read(form['count']*8)
        unpack = struct.Struct(b'<4H')
        if len(raw) != form['count']*8 or form['count'] < 2:
            raise ValueError('Повреждены данные формы.' if ru else 'Incomplete shape data.')
        _cloud_grid.clear()
        _cloud_grid[key] = [unpack.unpack_from(raw, pos) for pos in range(0, len(raw), 8)]
    return key, _cloud_grid[key]


def _spread(grid, sx, sy, w, d):
    # Preserve the original medium layout. Coordinates are in cells the size
    # of the largest selected part (including its caps), plus 12 mm clearance.
    fx = (sx-w) / ((w+12)*65535)
    fy = (sy-d) / ((d+12)*65535)
    used, samples = {}, []
    for point in grid:
        x, y = point[0]*fx, point[1]*fy
        ix, iy = int(x), int(y)
        if (ix,iy) in used:
            continue
        collision = False
        for k in range(ix-1,ix+2):
            for j in range(iy-1,iy+2):
                other = used.get((k,j))
                if other and abs(x-other[0]) < 1 and abs(y-other[1]) < 1:
                    collision = True
                    break
            if collision:
                break
        if collision:
            continue
        used[ix,iy] = x,y
        samples.append(point)
        if len(samples) == _MAX_COUNT:
            break
    return samples


def _norm(values):
    start, end = min(values), max(values)
    span = end-start
    if not span:
        return [i/(len(values)-1) for i in range(len(values))]
    return [(v-start)/span for v in values]


def _fit(chosen, n, ids, parts, sx, sy):
    # A short prefix can contain only one row or column. Swap in another
    # accepted point rather than stacking mounts on top of each other.
    subset = chosen[:n]
    for axis in (0,1):
        if all(p[axis] == subset[0][axis] for p in subset):
            for p in chosen[n:]:
                if p[axis] != subset[0][axis] and (n > 2 or p[1-axis] != subset[0][1-axis]):
                    subset[-1] = p
                    break
    xs, ys, aa, bb = zip(*subset)
    layout = []
    for i, (x,y) in enumerate(zip(_norm(xs), _norm(ys))):
        idx = ids[i % len(ids)]
        pw,pd,ph = parts[idx]
        layout.append((idx, (x-0.5)*(sx-pw), (y-0.5)*(sy-pd), aa[i], bb[i]))
    return layout


def _fill(layout, grid, ids, parts, sx, sy, w, d):
    # Fit extra pendants into unused areas of the shape. Check each template
    # with the same XY boxes as assembly.ms, leaving 0.5 mm over its 4 mm
    # requirement for numeric round-off. No overlap is allowed even at
    # different heights. The original extremes stay fixed.
    pitch_x, pitch_y = w+4.5, d+4.5
    cells = {}
    for idx,x,y,_,_ in layout:
        pw,pd,ph = parts[idx]
        cell = (int((x+sx*0.5)/pitch_x), int((y+sy*0.5)/pitch_y))
        cells.setdefault(cell, []).append((x,y,pw*0.5,pd*0.5))
    idx = None
    for u,v,a,b in grid:
        if len(layout) == _MAX_COUNT:
            break
        if idx is None:
            idx = ids[len(layout) % len(ids)]
            pw,pd,ph = parts[idx]
            rx,ry = pw*0.5+4.5, pd*0.5+4.5
            dx,dy = sx-pw, sy-pd
        x,y = (u/65535-0.5)*dx, (v/65535-0.5)*dy
        ix,iy = int((x+sx*0.5)/pitch_x), int((y+sy*0.5)/pitch_y)
        collision = False
        for k in (ix,ix-1,ix+1):
            for j in (iy,iy-1,iy+1):
                for ox,oy,ow,od in cells.get((k,j), ()):
                    if abs(x-ox) < rx+ow and abs(y-oy) < ry+od:
                        collision = True
                        break
                if collision:
                    break
            if collision:
                break
        if collision:
            continue
        layout.append((idx,x,y,a,b))
        cells.setdefault((ix,iy), []).append((x,y,pw*0.5,pd*0.5))
        idx = None
    return layout


def _integer(v):
    # In Python 2.7 an integer may also be a long.
    return isinstance(v, type(1)) or isinstance(v, type(1 << 66))


def _classic_plan(folder, article, form, dims, ru=True, sizes=None, density='medium', count=None, seed=0):
    """Return (one-based template, x, y, bottom z) per suspension assembly."""
    sx, sy, height, gap = dims
    parts = article['parts']
    ids = list(range(len(parts)))
    if sizes is not None:
        labels = article.get('sizes', [])
        if (not isinstance(sizes, (list, tuple, set)) or not sizes or len(labels) != len(parts)
                or any(size not in labels for size in sizes)):
            raise ValueError('Выберите доступный размер элемента.' if ru else 'Select an available element size.')
        ids = [i for i in ids if labels[i] in sizes]
    if density not in ('airy','medium','dense','custom'):
        raise ValueError('Выберите плотность.' if ru else 'Select a density.')
    if density == 'custom' and (not _integer(count) or isinstance(count,bool) or count < 2):
        raise ValueError('Введите целое число от 2 до 144.' if ru else 'Enter a whole number from 2 to 144.')
    if not _integer(seed) or isinstance(seed,bool):
        raise ValueError('Проверьте номер варианта.' if ru else 'Check the layout number.')
    w, d, h = [max(parts[i][k] for i in ids) for k in range(3)]
    limits = [int(math.ceil(2*w+12)), int(math.ceil(2*d+12)), int(math.ceil(h)), 100]
    if any(v < minimum for v,minimum in zip(dims,limits)):
        msg = ('Минимальные размеры для %s, мм\nДлина %d, ширина %d, высота облака %d.\nОтступ от потолка от %d мм.'
               if ru else 'Minimum dimensions for %s, mm\nLength %d, width %d, cloud height %d.\nCeiling gap at least %d mm.')
        raise ValueError(msg % tuple([article['sku']] + limits))
    if any(not (0 < v <= limit) for v, limit in zip(dims, (15000,15000,20000,20000))):
        raise ValueError('Проверьте размеры.' if ru else 'Check the dimensions.')

    key, grid = _samples(folder, form, ru)
    key = (key, sx, sy, tuple(ids), tuple(tuple(parts[i]) for i in ids), seed)
    state = _cloud_cache.get(key)
    if state is None:
        if seed:
            # Preserve the boundary samples. Rotate the remainder of the
            # configurator's shape sequence without touching the host RNG.
            pivot = min(16, len(grid)-1)
            shift = pivot + ((seed*2654435761) % (len(grid)-pivot))
            grid = grid[:pivot]+grid[shift:]+grid[pivot:shift]
            shift = seed % len(ids)
            ids = ids[shift:]+ids[:shift]
        chosen = _spread(grid, sx, sy, w, d)
        if len(chosen)<2 or len(set(p[0] for p in chosen))<2 or len(set(p[1] for p in chosen))<2:
            raise ValueError('Для этой формы увеличьте длину или ширину.' if ru else 'Increase length or width for this shape.')
        state = {'chosen':chosen, 'ids':ids, 'grid':grid}
        _cloud_cache.clear()
        _cloud_cache[key] = state
    chosen, ids = state['chosen'], state['ids']
    medium = len(chosen)
    n = max(2, int(medium*0.62+0.5)) if density == 'airy' else medium
    if density == 'custom':
        n = count
    if density == 'dense' or n > medium:
        if 'full' not in state:
            core = _fit(chosen, medium, ids, parts, sx, sy)
            state['full'] = _fill(core, state['grid'], ids, parts, sx, sy, w, d)
        full = state['full']
        if density == 'dense':
            n = len(full)
        if n > len(full):
            msg = ('Для выбранной формы и размеров максимум %d. Уменьшите количество или увеличьте длину или ширину.'
                   if ru else 'Maximum for this shape and size is %d. Reduce the count or increase the length or width.')
            raise ValueError(msg % len(full))
        layout = full[:n]
    else:
        layout = _fit(chosen, n, ids, parts, sx, sy)
    zs = _norm([_profile(form['key'],a,b,i) for i,(_,x,y,a,b) in enumerate(layout)])
    result = []
    for (idx,x,y,_,_),t in zip(layout,zs):
        ph = parts[idx][2]
        z = -gap - ph - (height-ph)*t
        result.append((idx+1, x, y, z))
    return result


# Physical settings. Max matrix rows are expressed in the packaged, Z-up
# millimetre coordinate system. No DCC, NumPy or user profile dependency.
_pose_geometry = {}
_pose_ui_cache = {}
_ID3 = ((1.,0.,0.),(0.,1.,0.),(0.,0.,1.))


def _pose_box(vertices):
    x, y, z = zip(*vertices)
    return min(x), min(y), min(z), max(x), max(y), max(z)


def _pose_read(folder, sku):
    if not (sku.startswith('LC') and sku[2:].replace('-','').isdigit()):
        raise ValueError('Invalid SKU')
    path = os.path.join(folder, 'data', sku+'.bin')
    key = path, os.path.getmtime(path), os.path.getsize(path)
    if key in _pose_geometry:
        return _pose_geometry[key]
    with open(path, 'rb') as f:
        def take(fmt):
            return struct.unpack(fmt, f.read(struct.calcsize(fmt)))
        def number(hi, lo=1):
            n = take(b'<i')[0]
            if not lo <= n <= hi:
                raise ValueError('Invalid Vargov geometry')
            return n
        def mesh():
            nv,nf = number(20000,3),number(40000)
            vv = [take(b'<3f') for _ in range(nv)]
            faces = [take(b'<3i') for _ in range(nf)]
            return vv, faces
        number(20261220,20261220)
        n,nh = number(8),number(2)
        caps = []
        for unused in range(nh):
            r = take(b'<f')[0]
            if r not in (.25,1.5):
                raise ValueError('Invalid wire radius')
            caps.append((r,_pose_box(mesh()[0])))
        items = []
        for unused in range(n):
            bounds = take(b'<3f')
            verts, faces, kinds = [], [], []
            for part in range(number(8)):
                kinds.append(number(4))
                vv, ff = mesh()
                offset = len(verts)-1
                verts.extend(vv)
                faces.extend((i+offset,j+offset,k+offset) for i,j,k in ff)
            drops = [(take(b'<3f'),caps[number(nh)-1]) for wire in range(number(6))]
            items.append(dict(verts=verts,faces=faces,drops=drops,bounds=bounds,kinds=kinds))
        if f.read(1):
            raise ValueError('Unexpected mesh trailer')
    if len(_pose_geometry)>=2:
        _pose_geometry.clear()
    _pose_geometry[key] = items
    return items


def _heading(item):
    # Unlike raw catalogue meshes these templates already include individual
    # authored rotations. Measure the principal axis of the assembled body
    # instead of assuming an extra 90 degrees would stand every model up.
    if 'direction' in item:
        return item['direction']
    points=item['verts']
    cx,cy,cz=[sum(col)/len(points) for col in zip(*points)]
    xx=xy=xz=yy=yz=zz=0.
    for a,b,c in points:
        x,y,z=a-cx,b-cy,c-cz
        xx+=x*x; xy+=x*y; xz+=x*z; yy+=y*y; yz+=y*z; zz+=z*z
    x,y,z=_ID3[max(range(3),key=lambda i:(xx,yy,zz)[i])]
    for unused in range(18):
        x,y,z=xx*x+xy*y+xz*z,xy*x+yy*y+yz*z,xz*x+yz*y+zz*z
        length=max(1e-12,math.sqrt(x*x+y*y+z*z))
        x,y,z=x/length,y/length,z/length
    if z<0:
        x,y,z=-x,-y,-z
    yaw=math.atan2(y,x)
    pitch=math.atan2(z,math.hypot(x,y))
    planar=.5*math.atan2(2*xy,xx-yy)
    item['direction']=yaw,pitch,planar
    return item['direction']


def _rotated(rows,axis,angle):
    if not angle:
        return rows
    c,s=math.cos(angle),math.sin(angle)
    if axis=='z':
        return tuple((x*c-y*s,x*s+y*c,z) for x,y,z in rows)
    if axis=='x':
        return tuple((x,y*c-z*s,y*s+z*c) for x,y,z in rows)
    return tuple((x*c+z*s,y,z*c-x*s) for x,y,z in rows)


def _pose_rows(item, orient, spin, axis, t0, t1, i, seed):
    if orient=='mix':
        orient='vertical' if (i+seed)%2==0 else 'horizontal'
    yaw,pitch,planar=_heading(item)
    rows=_ID3
    if orient:
        rows=_rotated(rows,'z',-yaw)
        rows=_rotated(rows,'y',pitch-(math.pi*.5 if orient=='vertical' else 0))
        if not spin:
            rows=_rotated(rows,'z',yaw)
    elif spin:
        rows=_rotated(rows,'z',-planar)
    # Low discrepancy and deterministic across Python versions. No random
    # state is shared with the host. Axis angles are in Max coordinates.
    turn=((i+1)*.618033988749895+seed*.414213562373095)%1.
    tilt=((i+1)*.754877666246693+seed*.317837245195782)%1.
    angle=math.radians(t0+(t1-t0)*tilt)
    if axis!='z':
        rows=_rotated(rows,axis,angle)
    yaw=0.
    if spin=='random' and not (axis=='z' and (t0 or t1)):
        yaw=turn*2*math.pi
    elif spin=='left' or (spin=='leftRight' and (i+seed)%2):
        yaw=math.pi
    return _rotated(rows,'z',yaw+(angle if axis=='z' else 0.))


def _projected_contact(verts,faces,px,py,pz):
    # A tilt can hide the original connector behind another part of the
    # body. Terminate a vertical lead on the uppermost actual triangle.
    top=pz
    for ia,ib,ic in faces:
        ax,ay,az=verts[ia]
        bx,by,bz=verts[ib]
        cx,cy,cz=verts[ic]
        if (px<ax and px<bx and px<cx) or (px>ax and px>bx and px>cx):
            continue
        if (py<ay and py<by and py<cy) or (py>ay and py>by and py>cy):
            continue
        bx-=ax; by-=ay; cx-=ax; cy-=ay
        det=bx*cy-by*cx
        if abs(det)<1e-10:
            continue
        u=((px-ax)*cy-(py-ay)*cx)/det
        v=((py-ay)*bx-(px-ax)*by)/det
        if u>=-1e-7 and v>=-1e-7 and u+v<=1.0000001:
            top=max(top,az+u*(bz-az)+v*(cz-az))
    return top


def _pose_template(item,rows,ru):
    if rows==_ID3:
        heights=[p[2] for p,cap in item['drops']]
        return rows+((0.,0.,0.),tuple(heights+[0.]*(6-len(heights)))),item['bounds']
    a,b,c=rows
    ax,ay,az=a; bx,by,bz=b; cx,cy,cz=c
    rotated=[(ax*x+bx*y+cx*z,ay*x+by*y+cy*z,az*x+bz*y+cz*z) for x,y,z in item['verts']]
    lx,ly,lz,hx,hy,hz=_pose_box(rotated)
    heights,footprints=[],[]
    for (x,y,z),(radius,cap) in item['drops']:
        px=ax*x+bx*y+cx*z
        py=ay*x+by*y+cy*z
        pz=az*x+bz*y+cz*z
        if abs(cz-1)>1e-12:
            pz=_projected_contact(rotated,item['faces'],px,py,pz)
        heights.append(max(0.,min(hz-lz,pz-lz)))
        # The ceiling fixing never follows the element's rotation.
        left,bottom,right,top=px+cap[0],py+cap[1],px+cap[3],py+cap[4]
        for x0,y0,x1,y1 in footprints:
            if max(left-x1,x0-right,bottom-y1,y0-top)<4.01:
                raise ValueError('После поворота крепления пересекаются. Измените угол.' if ru else
                                 'Mounts conflict after rotation. Change the angle.')
        footprints.append((left,bottom,right,top))
        lx,ly,hx,hy=min(lx,left),min(ly,bottom),max(hx,right),max(hy,top)
    shift=(-(lx+hx)/2,-(ly+hy)/2,-lz)
    return rows+(shift,tuple(heights+[0.]*(6-len(heights)))),(hx-lx,hy-ly,hz-lz)


def _pose_grid(form, grid, sx, sy, w, d):
    # Keep only cells occupied by the selected cloud, retaining their
    # vertical profile. Every accepted point is on an orthogonal grid.
    nx=max(2,min(72,int((sx+4.5)/(w+4.5))))
    ny=max(2,min(72,int((sy+4.5)/(d+4.5))))
    seen=set()
    result=[]
    for u,v,a,b in grid:
        ix=int(u*(nx-1)/65535+.5)
        iy=int(v*(ny-1)/65535+.5)
        if (ix,iy) in seen:
            continue
        seen.add((ix,iy))
        result.append((ix/(nx-1),iy/(ny-1),a,b))
        if len(result)>=_MAX_COUNT:
            break
    return result


def _g4_allowed(article,sizes):
    mode=article.get('offer','never')
    return mode=='always' or (mode=='bySize' and not set(sizes).intersection(article.get('noG4',[])))


def _g4_points(folder,form,dims,points,count,seed,ru):
    # A separate LC0587 socket + light tip, powered by its own 3 mm wire.
    item=_pose_read(folder,'LC0587')[0]
    if sorted(item['kinds'])!=[3,4] or len(item['drops'])!=1 or item['drops'][0][1][0]!=1.5:
        raise ValueError('Invalid LC0587')
    matrix,bounds=_pose_template(item,_ID3,ru)
    w,d,h=bounds
    sx,sy,height,gap=dims
    if h>height or w>sx or d>sy:
        raise ValueError('Увеличьте размеры композиции для G4.' if ru else 'Increase the dimensions to fit G4 lamps.')
    _,grid=_samples(folder,form,ru)
    # Spatial index for the entire vertical span of each assembly. Each
    # rectangular reservation includes every body, wire and ceiling fitting.
    pitch=max(w,d,math.sqrt(sx*sy/(len(points)+count))*.5)
    def cells(x,y,hx,hy):
        for i in range(int(math.floor((x-hx)/pitch)),int(math.floor((x+hx)/pitch))+1):
            for j in range(int(math.floor((y-hy)/pitch)),int(math.floor((y+hy)/pitch))+1):
                yield i,j
    used={}
    def reserve(x,y,bw,bd):
        rx=(bw+w)*.5+4.5
        ry=(bd+d)*.5+4.5
        for cell in cells(x,y,rx,ry):
            used.setdefault(cell,[]).append((x,y,rx,ry))
    for _,x,y,_,_,bd in points:
        reserve(x,y,bd[0],bd[1])
    result=[]
    start=(seed*2971+11)%len(grid)
    samples=grid[start:]+grid[:start]
    for separation in (math.sqrt(sx*sy/count)*.46,0.):
        for u,v,a,b in samples:
            x=(u/65535-.5)*(sx-w)
            y=(v/65535-.5)*(sy-d)
            key=int(math.floor(x/pitch)),int(math.floor(y/pitch))
            if any(abs(x-ox)<rx and abs(y-oy)<ry for ox,oy,rx,ry in used.get(key,())):
                continue
            if separation and any((x-q[1])**2+(y-q[2])**2<separation**2 for q in result):
                continue
            t=_profile(form['key'],a/65535,b/65535,len(result))
            z=-gap-h-(height-h)*max(0,min(1,t))
            result.append((0,x,y,z,matrix,bounds))
            reserve(x,y,w,d)
            if len(result)==count:
                return result
    msg=('Свободных мест для отдельных G4 — %d. Уменьшите число диодов или плотность.' if ru else
         'Available G4 positions: %d. Reduce the number of lamps or the density.')
    raise ValueError(msg%len(result))


def _oriented_layout(folder,article,form,dims,ru,sizes,density,count,seed,orient,spin,axis,t0,t1):
    sx,sy,height,gap=dims
    items=_pose_read(folder,article['sku'])
    ids=[i for i,label in enumerate(article['sizes']) if label in sizes]
    if len(items)!=len(article['parts']) or not ids:
        raise ValueError('Invalid templates')
    slots=len(ids)
    if orient=='mix' or spin=='leftRight':
        slots*=2
    if spin=='random' or t0!=t1:
        slots*=max(1,min(6,24//slots))
    entries,parts=[],[]
    for i in range(slots):
        idx=ids[i%len(ids)]
        item=items[idx]
        rows=_pose_rows(item,orient,spin,axis,t0,t1,i,seed)
        matrix,bounds=_pose_template(item,rows,ru)
        entries.append((idx,matrix,bounds))
        if spin=='radial':
            # Rotations about Z stay inside this enclosing circle. A final
            # exact fit below restores the outer edges of the footprint.
            diameter=math.hypot(bounds[0],bounds[1])+1.
            parts.append((diameter,diameter,bounds[2]))
        else:
            parts.append(bounds)
    w,d,h=[max(p[i] for p in parts) for i in range(3)]
    if spin=='rows':
        _,grid=_samples(folder,form,ru)
        samples=_pose_grid(form,grid,sx,sy,w,d)
        if sx<2*w+4.5 or sy<2*d+4.5 or h>height or len(samples)<2:
            raise ValueError('Увеличьте размеры для рядной расстановки.' if ru else 'Increase the dimensions for rows.')
        limit=len(samples)
        n={'airy':max(2,int(limit*.43+.5)),'medium':max(2,int(limit*.70+.5)),
           'dense':limit,'custom':count}[density]
        if n>limit:
            raise ValueError(('Для этой сетки максимум %d.' if ru else 'Maximum for this grid: %d.')%limit)
        # Use shared row/column coordinates across mixed element sizes.
        chosen=samples[:n]
        us,vs,aa,bb=zip(*chosen)
        ts=_norm([_profile(form['key'],aa[i],bb[i],i) for i in range(n)])
        poses=[]
        for i,(u,v) in enumerate(zip(_norm(us),_norm(vs))):
            slot=i%slots
            poses.append((slot+1,(u-.5)*(sx-w),(v-.5)*(sy-d),-gap-parts[slot][2]-(height-parts[slot][2])*ts[i]))
    else:
        proxy=dict(article,parts=parts)
        poses=_classic_plan(folder,proxy,form,dims,ru,None,density,count,seed)
    layout=[]
    for j,x,y,z in poses:
        idx,matrix,bounds=entries[j-1]
        if spin=='radial':
            u,v=x/(sx-parts[j-1][0]),y/(sy-parts[j-1][1])
            rows=matrix[:3]
            angle=math.atan2(y,x)
            for unused in range(4):
                matrix,bounds=_pose_template(items[idx],_rotated(rows,'z',angle),ru)
                x,y=u*(sx-bounds[0]),v*(sy-bounds[1])
                heading=math.atan2(y,x)
                if abs(heading-angle)<1e-4:
                    break
                angle=heading
        layout.append((idx+1,x,y,z,matrix,bounds))
    if spin=='rows':
        # Uniform affine stretch preserves alignment, never reducing any gap.
        for axisIndex,span in ((1,sx),(2,sy)):
            lo=min(p[axisIndex]-p[5][axisIndex-1]*.5 for p in layout)
            hi=max(p[axisIndex]+p[5][axisIndex-1]*.5 for p in layout)
            if hi-lo<span-.0001:
                left=min(p[axisIndex] for p in layout)
                right=max(p[axisIndex] for p in layout)
                if right==left:
                    raise ValueError('Недостаточно рядов.' if ru else 'Insufficient rows.')
                # The outer columns on a regular grid define its extents.
                factor=1+(span-hi+lo)/(right-left)
                layout=[p[:axisIndex]+((p[axisIndex]-left)*factor+left-span/2-lo,)+p[axisIndex+1:] for p in layout]
    for i,p in enumerate(layout):
        pw,pd,ph=p[5]
        if abs(p[1])+pw*.5>sx*.5+.01 or abs(p[2])+pd*.5>sy*.5+.01 or p[3]+ph>-gap+.01 or p[3]<-gap-height-.01:
            raise ValueError('Проверьте габариты после поворота.' if ru else 'Review the dimensions after rotation.')
        for q in layout[:i]:
            if abs(p[1]-q[1])<(pw+q[5][0])*.5+4.05 and abs(p[2]-q[2])<(pd+q[5][1])*.5+4.05:
                raise ValueError('После поворота элементы слишком близко. Уменьшите плотность.' if ru else
                                 'Not enough clearance after rotation. Reduce the density.')
    return layout


def plan(folder, article, form, dims, ru=True, sizes=None, density='medium', count=None, seed=0,
         orient=None, spin=None, axis='x', t0=0, t1=0, diodes=0):
    """Original four-tuples for legacy jobs. Posed jobs include matrix and bounds.
    Index zero represents the dedicated first template from LC0587.bin."""
    if orient not in (None,'vertical','horizontal','mix') or spin not in (
            None,'random','radial','rows','left','right','leftRight') or axis not in ('x','y','z'):
        raise ValueError('Проверьте ориентацию.' if ru else 'Check the orientation.')
    if not all(isinstance(v,(int,float)) and not isinstance(v,bool) and -180<=v<=180 for v in (t0,t1)) or t0>t1:
        raise ValueError('Укажите углы от –180 до 180° по возрастанию.' if ru else 'Angles must increase from -180 to 180 degrees.')
    if isinstance(diodes,bool) or not _integer(diodes) or not 0<=diodes<=_MAX_COUNT:
        raise ValueError('Допустимо от 0 до 144 G4.' if ru else 'Enter 0 to 144 G4 lamps.')
    fixed=article.get('fixed')
    if fixed:
        if orient not in (None,fixed) or (axis!='z' and (t0 or t1)):
            raise ValueError('Ориентация зафиксирована. Доступен поворот в плане.' if ru else
                             'Fixed orientation. Only plan rotation is available.')
        orient=None
    labels=article.get('sizes',[])
    if sizes is None:
        chosen=labels
    elif not isinstance(sizes,(list,tuple,set)) or not sizes or any(size not in labels for size in sizes):
        raise ValueError('Выберите доступный размер элемента.' if ru else 'Select an available element size.')
    else:
        chosen=sizes
    if diodes and not _g4_allowed(article,chosen):
        raise ValueError('Отдельные G4 недоступны для выбранного исполнения.' if ru else
                         'Separate G4 lamps are not available for this selection.')
    posed=bool(orient or spin or t0 or t1)
    if not posed and not diodes:
        return _classic_plan(folder,article,form,dims,ru,sizes,density,count,seed)
    if len(dims)!=4 or not all(lo<=v<=hi for v,lo,hi in zip(dims,(1,1,1,100),(15000,15000,20000,20000))):
        raise ValueError('Проверьте размеры.' if ru else 'Check the dimensions.')
    if not _integer(seed) or isinstance(seed,bool) or density not in ('airy','medium','dense','custom'):
        raise ValueError('Проверьте плотность.' if ru else 'Check the density.')
    if density=='custom' and (isinstance(count,bool) or not _integer(count) or not 2<=count<=144):
        raise ValueError('Количество от 2 до 144.' if ru else 'Enter 2 to 144 elements.')
    key=(folder,article['sku'],form['key'],tuple(dims),tuple(chosen),density,count,seed,orient,spin,axis,t0,t1)
    if key in _pose_ui_cache:
        result=_pose_ui_cache[key][:]
    else:
        if posed:
            result=_oriented_layout(folder,article,form,dims,ru,chosen,density,count,seed,orient,spin,axis,t0,t1)
        else:
            base=_classic_plan(folder,article,form,dims,ru,sizes,density,count,seed)
            items=_pose_read(folder,article['sku'])
            result=[p+_pose_template(items[p[0]-1],_ID3,ru) for p in base]
        _pose_ui_cache.clear()
        _pose_ui_cache[key]=result[:]
    if diodes:
        result.extend(_g4_points(folder,form,dims,result,diodes,seed,ru))
    return result


def pushVD(rt,point):
    """Pass only typed numbers and Point3 values into MAXScript."""
    idx,x,y,z=point[:4]
    if len(point)==4:
        return rt.VG3DPush(int(idx),float(x),float(y),float(z))
    matrix,bounds=point[4:]
    def vec(row):
        return rt.Point3(float(row[0]),float(row[1]),float(row[2]))
    return rt.VG3DPushPose(int(idx),float(x),float(y),float(z),
                           vec(matrix[0]),vec(matrix[1]),vec(matrix[2]),vec(matrix[3]),
                           vec(bounds),vec(matrix[4][:3]),vec(matrix[4][3:]))
