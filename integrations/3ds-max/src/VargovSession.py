# -*- coding: utf-8 -*-
"""One active edit. The scene, not a file or a callback, owns committed settings."""
from __future__ import division, unicode_literals
import binascii
import json
import os

def packVD(state):
    raw = json.dumps(state, separators=(',',':'), sort_keys=True, ensure_ascii=True)
    return 'VD1'+binascii.hexlify(os.urandom(8)+raw.encode('ascii')).decode('ascii')

def unpackVD(value):
    if not value or len(value)>4096 or not value.startswith('VD1'):
        raise ValueError('Vargov 3D')
    s = json.loads(binascii.unhexlify(value[19:].encode('ascii')).decode('ascii'))
    required=set(('count','density','dims','seed','shape','sizes','sku'))
    optional=set(('orient','spin','axis','t0','t1','diodes'))
    if not isinstance(s,dict) or not required.issubset(s) or set(s)-required-optional:
        raise ValueError('Vargov 3D')
    if (s.get('orient') not in (None,'vertical','horizontal','mix') or
            s.get('spin') not in (None,'random','radial','rows','left','right','leftRight') or
            s.get('axis','x') not in ('x','y','z') or
            any(type(s.get(k,0)) is not int or abs(s.get(k,0))>180 for k in ('t0','t1')) or
            s.get('t0',0)>s.get('t1',0) or
            type(s.get('diodes',0)) is not int or not 0<=s.get('diodes',0)<=144):
        raise ValueError('Vargov 3D')
    if not isinstance(s['dims'],list) or len(s['dims'])!=4 or not all(type(v) is int for v in s['dims']):
        raise ValueError('Vargov 3D')
    if not isinstance(s['sizes'],list) or not s['sizes'] or type(s['seed']) is not int or not 0<=s['seed']<1000000:
        raise ValueError('Vargov 3D')
    if type(s['count']) is not int or not 2<=s['count']<=144:
        raise ValueError('Vargov 3D')
    return s

class Session(object):
    def __init__(self,rt):
        self.rt = rt
        self.finish()

    def finish(self):
        self.root = self.original = self.current = None
        self.revision = ''

    def selected(self,ru):
        root = self.rt.VG3DSelected()
        try:
            rev = self.rt.VG3DRead(root) if root is not None else ''
            state = unpackVD(rev)
        except Exception:
            raise ValueError('Выберите один элемент композиции, созданной в этой версии.' if ru else
                             'Select one part of a composition created in this version.')
        self.root, self.revision = root, rev
        self.current = self.original = state
        return state

    def check(self,ru):
        if self.root is None:
            return
        try:
            if self.rt.VG3DRead(self.root)==self.revision:
                return
        except Exception:
            pass
        self.finish()
        raise ValueError('Сцена изменилась. Выберите композицию заново.' if ru else
                         'Scene changed. Select the composition again.')

    def write(self,s,points,ru):
        rt = self.rt
        self.check(ru)
        if s['density']!='custom':
            s = dict(s, count=sum(p[0]!=0 for p in points))
        if self.current==s:
            return True
        target = False
        if self.root is None:
            target = rt.VG3DPick(ru)
            if target is None or target is False:
                return False
        encoded = packVD(s)
        layout = 'T'+s['sku']+'_'+''.join(str(p[0]) for p in points)
        try:
            x,y,h,gap = s['dims']
            if not rt.VG3DStart(s['sku'],x,y,h,gap,ru):
                raise RuntimeError('Cannot read model geometry.')
            for p in points:
                if len(p)==4:
                    idx,a,b,c = p
                    valid = rt.VG3DPush(idx,float(a),float(b),float(c))
                else:
                    valid = pushVD(rt,p)
                if not valid:
                    raise RuntimeError('Invalid attachment.')
            head = rt.VG3DLiveWrite(self.root if self.root is not None else False,
                                   self.revision,encoded,layout,target)
            if head is None or head is False:
                raise RuntimeError('Vargov 3D')
            self.root, self.revision, self.current = head,encoded,s
            return True
        finally:
            rt.VG3DClear()

    def cancel(self,calculate,ru):
        self.check(ru)
        if self.original is not None:
            if self.current!=self.original:
                self.write(self.original,calculate(self.original),ru)
        elif self.root is not None:
            if not self.rt.VG3DRemoveNew(self.root,self.revision):
                raise RuntimeError('Vargov 3D')
        self.finish()
