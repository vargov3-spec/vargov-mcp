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


def plan(folder, article, form, dims, ru=True, sizes=None, density='medium', count=None, seed=0):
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
