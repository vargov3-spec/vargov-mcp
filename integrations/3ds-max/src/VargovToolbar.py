"""Vargov 3D toolbar binding for 3ds Max 2020 / PySide2.
One registration per application, no writes to the user's CUIX.
"""
from __future__ import print_function
import os, sys, types
from pymxs import runtime as rt
from PySide2 import QtCore, QtGui, QtWidgets, QtSvg
import shiboken2

def _vg_attach():
    key='Vargov3D_Toolbar'
    if key in sys.modules:
        sys.modules[key].detach()
    try:
        import qtmax
        frame=qtmax.GetQMaxMainWindow()
    except ImportError:
        import MaxPlus
        frame=MaxPlus.GetQMaxMainWindow()
    if not frame:
        raise RuntimeError('3ds Max window unavailable')
    mod=types.ModuleType(key)
    sys.modules[key]=mod
    source=os.path.join(rt.getDir(rt.Name('userScripts')), 'Vargov3D')
    svg=os.path.join(source,'logo-vargov.design-5.svg')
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

    def invoke(checked=False):
        rt.macros.run('Vargov Design','Vargov3D')

    class Binding(QtCore.QObject):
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
            if self.action is not None and shiboken2.isValid(self.action) and self.action in tb.actions():return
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
            allActions=tb.actions()
            after=None
            for i,current in enumerate(allActions):
                if 'XSMP' in (current.text()+' '+current.toolTip()).upper():
                    if i+1<len(allActions):after=allActions[i+1]
                    break
            self.action=action
            if after is not None:tb.insertAction(after,action)
            else:tb.addAction(action)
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

    mod.binding=Binding()
    mod.invoke=invoke
    mod.icon=icon
    def detach():
        mod.binding.stop()
        sys.modules.pop(key,None)
    mod.detach=detach
    mod.binding.refresh()

_vg_attach()
