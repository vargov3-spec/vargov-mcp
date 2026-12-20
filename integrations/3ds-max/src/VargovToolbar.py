"""Vargov 3D toolbar binding for 3ds Max 2020 / PySide2.
One registration per application, no writes to the user's CUIX.
"""
from __future__ import print_function
import os, sys, types
from pymxs import runtime as rt
from PySide2 import QtCore, QtGui, QtWidgets, QtSvg
import shiboken2

def _vg_icon():
    source=os.path.join(rt.getDir(rt.Name('userScripts')), 'Vargov3D')
    svg=os.path.join(source,'VargovDesign3D.svg')
    renderer=QtSvg.QSvgRenderer(svg)
    if not renderer.isValid():
        raise RuntimeError('Vargov 3D: invalid SVG')
    icon=QtGui.QIcon()
    for px in (16,24,32,48,64):
        pix=QtGui.QPixmap(px,px)
        pix.fill(QtCore.Qt.transparent)
        painter=QtGui.QPainter(pix)
        renderer.render(painter)
        painter.end()
        icon.addPixmap(pix)
    return icon

def _vg_attach():
    key='Vargov3D_Toolbar'
    try:
        only_icons=bool(rt.Vargov3D_RefreshOnly)
    except Exception:
        only_icons=False
    mod=sys.modules.get(key)
    prior=getattr(mod,'binding',None)
    if prior is not None:
        # Preserve the QIcon and every existing button, including a moved one.
        icon=mod.icon
        icon.swap(_vg_icon())
        action=getattr(prior,'action',None)
        if action is not None and shiboken2.isValid(action):
            action.setIcon(icon)
        if getattr(prior,'appends_only',False) or not hasattr(prior,'parent'):
            return
        frame=prior.parent()
        if not frame or not shiboken2.isValid(frame):
            return
    else:
        if only_icons:
            return
        try:
            import qtmax
            frame=qtmax.GetQMaxMainWindow()
        except ImportError:
            import MaxPlus
            frame=MaxPlus.GetQMaxMainWindow()
        if not frame:
            raise RuntimeError('3ds Max window unavailable')
        icon=_vg_icon()
        mod=types.ModuleType(key)
        sys.modules[key]=mod

    def invoke(checked=False):
        rt.macros.run('Vargov Design','Vargov3D')

    class Binding(QtCore.QObject):
        appends_only=True
        def __init__(self):
            super(Binding,self).__init__(frame)
            self.timer=QtCore.QTimer(self)
            self.timer.setSingleShot(True)
            self.timer.timeout.connect(self.refresh)
            self.action=None
            self.toolbar=None
            self.status=None
            self.failures=0
            self.active=True
            frame.installEventFilter(self)

        def eventFilter(self,watched,event):
            if self.active and event.type() in (QtCore.QEvent.ChildAdded,QtCore.QEvent.Show,QtCore.QEvent.ShowToParent):
                if not self.timer.isActive():self.timer.start(600)
            return False

        def refresh(self):
            if not self.active or not shiboken2.isValid(frame):return
            tb=frame.findChild(QtWidgets.QToolBar,'Main Toolbar')
            if not tb:
                self.failures+=1
                if self.failures<8:self.timer.start(1200)
                return
            if self.toolbar is not tb:
                if self.toolbar is not None and shiboken2.isValid(self.toolbar):
                    self.toolbar.removeEventFilter(self)
                self.toolbar=tb
                tb.installEventFilter(self)
            actions=tb.actions()
            if self.action is not None and shiboken2.isValid(self.action) and self.action in actions:return
            for current in actions:
                if current.objectName()=='VargovDesign_3D_Action':
                    self.action=current
                    self.status='qt'
                    current.setIcon(icon)
                    return
            self.status='pending'
            try:
                result=rt.Vargov3D_Native.run(rt.Name('add'))
                if result is not None and (int(result[1])>=0 or len(result)>4 and int(result[4])!=0):
                    self.status='native'
                    return
            except Exception as exc:
                print('Vargov 3D: using Qt toolbar. '+str(exc))
            # Fallback for nonstandard workspaces and SDK revisions.
            action=QtWidgets.QAction(icon,'Vargov 3D',tb)
            action.setObjectName('VargovDesign_3D_Action')
            action.setToolTip('Vargov 3D')
            action.triggered.connect(invoke)
            self.action=action
            tb.addAction(action)
            self.status='qt'

        def stop(self):
            self.active=False
            self.timer.stop()
            frame.removeEventFilter(self)
            if self.toolbar is not None and shiboken2.isValid(self.toolbar):
                self.toolbar.removeEventFilter(self)
                if self.action is not None and shiboken2.isValid(self.action):
                    self.toolbar.removeAction(self.action)
                    self.action.deleteLater()
            self.deleteLater()

    if prior is not None:
        # Refresh the event filter for future workspace changes in this session.
        # Prior.stop() must not remove the action that we are retaining.
        replacement=Binding()
        replacement.action=action
        replacement.toolbar=prior.toolbar
        replacement.status=prior.status
        prior.action=None
        prior.stop()
        if replacement.toolbar is not None and shiboken2.isValid(replacement.toolbar):
            replacement.toolbar.installEventFilter(replacement)
        mod.binding=replacement
        return
    mod.binding=Binding()
    mod.invoke=invoke
    mod.icon=icon
    def detach():
        mod.binding.stop()
        sys.modules.pop(key,None)
    mod.detach=detach
    mod.binding.refresh()

_vg_attach()
