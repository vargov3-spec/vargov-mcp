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

def plan(folder, article, form, dims, ru=True):
    sx, sy, height, gap = dims
    parts = article['parts']
    w, d, h = [max(p[k] for p in parts) for k in range(3)]
    limits = [int(math.ceil(2*w+12)), int(math.ceil(2*d+12)), int(math.ceil(h)), 100]
    if any(v < minimum for v,minimum in zip(dims,limits)):
        msg = ('Минимальные размеры для %s, мм\nДлина %d, ширина %d, высота облака %d.\nОтступ от потолка от %d мм.'
               if ru else 'Minimum dimensions for %s, mm\nLength %d, width %d, cloud height %d.\nCeiling gap at least %d mm.')
        raise ValueError(msg % tuple([article['sku']] + limits))
    if sx>15000 or sy>15000 or height>20000 or gap>20000:
        raise ValueError('Проверьте размеры.' if ru else 'Check the dimensions.')
    with open(os.path.join(folder, 'forms', 'cloud.bin'), 'rb') as src:
        src.seek(form['offset'])
        raw = src.read(form['count']*8)
    if len(raw) != form['count']*8:
        raise ValueError('Повреждены данные формы.' if ru else 'Incomplete shape data.')
    # Coordinates are scaled in units of a bounding box with clearance.
    # A single grid cell never contains two accepted points.
    fx = (sx-w) / ((w+12)*65535)
    fy = (sy-d) / ((d+12)*65535)
    used, samples = {}, []
    for pos in range(0, len(raw), 8):
        u, v, a, b = struct.unpack_from(b'<4H', raw, pos)
        x, y = u*fx, v*fy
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
        samples.append((u,v,_profile(form['key'],a,b,len(samples))))
        if len(samples) == 144:
            break
    xs, ys, zs = zip(*samples)
    if len(samples)<2 or max(xs)==min(xs) or max(ys)==min(ys):
        raise ValueError('Для этой формы увеличьте длину или ширину.' if ru else 'Increase length or width for this shape.')
    if max(zs)==min(zs):
        zs = list(range(len(samples)))
    def norm(values):
        start, end = min(values), max(values)
        return [(v-start)/(end-start) for v in values]
    result = []
    for i,(x,y,t) in enumerate(zip(norm(xs),norm(ys),norm(zs))):
        idx = i % len(parts)
        pw,pd,ph = parts[idx]
        # Z=0 of each template is its bottom, excluding cables and ceiling caps.
        # Clamp the two extreme bodies, independent of their different heights.
        z = -gap - ph - (height-ph)*t
        result.append((idx+1, (x-0.5)*(sx-pw), (y-0.5)*(sy-pd), z))
    return result
