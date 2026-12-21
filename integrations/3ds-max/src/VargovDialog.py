# -*- coding: utf-8 -*-
"""Modeless Vargov 3D dialog. Shared module with VargovCloud in Max."""
from __future__ import division, unicode_literals
import os
import io
import json
import re
import sys
if globals().get('_vg_qt6', 'PySide6' in sys.modules):
    from PySide6 import QtCore as C, QtGui as G, QtWidgets as W, QtSvg
else:
    from PySide2 import QtCore as C, QtGui as G, QtWidgets as W, QtSvg

STYLE = """
QDialog#Vargov3D {background:#444444;}
QDialog#Vargov3D QWidget {font-family:"Segoe UI";font-size:14px;color:#f4f4f4;}
QDialog#Vargov3D QLabel {background:transparent;border:0px;}
QDialog#Vargov3D QFrame#rollout {background:#505050;border:1px solid #393939;border-radius:4px;}
QDialog#Vargov3D QWidget#body {background:transparent;}
QDialog#Vargov3D QLabel#readyPhoto {background:#131316;border-radius:3px;}
QDialog#Vargov3D QToolButton#authorPhoto {background:#444444;border:1px solid #393939;border-radius:3px;padding:2px;font-size:12px;}
QDialog#Vargov3D QToolButton#authorPhoto:focus, QDialog#Vargov3D QToolButton#authorPhoto:hover {background:#545454;border-color:#D28200;}
QDialog#Vargov3D QToolButton#authorPhoto:pressed {background:#393939;border-color:#D28200;}
QDialog#Vargov3D QGroupBox {border:1px solid #383838;border-radius:3px;margin-top:10px;background:transparent;}
QDialog#Vargov3D QGroupBox::title {subcontrol-origin:margin;subcontrol-position:top left;left:7px;padding:0px 4px;background:#505050;}
QDialog#Vargov3D QCheckBox, QDialog#Vargov3D QRadioButton {background:transparent;spacing:6px;}
QDialog#Vargov3D QCheckBox::indicator, QDialog#Vargov3D QRadioButton::indicator {width:14px;height:14px;background:#696969;border:1px solid #424242;}
QDialog#Vargov3D QRadioButton::indicator {border-radius:8px;}
QDialog#Vargov3D QRadioButton::indicator:checked {background:qradialgradient(cx:0.5,cy:0.5,radius:0.5,fx:0.5,fy:0.5,stop:0 #eee,stop:0.56 #eee,stop:0.65 #696969,stop:1 #696969);}
QDialog#Vargov3D QCheckBox::indicator:hover, QDialog#Vargov3D QRadioButton::indicator:hover, QDialog#Vargov3D QCheckBox::indicator:focus, QDialog#Vargov3D QRadioButton::indicator:focus {border-color:#bbb;}
QDialog#Vargov3D QPushButton {background:#646464;color:#f5f5f5;border:1px solid #393939;border-radius:4px;padding:1px 8px;}
QDialog#Vargov3D QPushButton:hover, QDialog#Vargov3D QPushButton:focus {background:#747474;border-color:#949494;}
QDialog#Vargov3D QLabel#hint {color:#dddddd;font-size:13px;}
QDialog#Vargov3D QPlainTextEdit, QDialog#Vargov3D QListWidget {background:#414141;color:#eee;border:1px solid #343434;padding:3px;}
QDialog#Vargov3D QListWidget::item:selected {background:#343434;border:1px solid #D28200;}
QDialog#Vargov3D QPushButton:checked {background:#343434;border-color:#bbb;}
QDialog#Vargov3D QPushButton:pressed {background:#484848;}
QDialog#Vargov3D QPushButton:disabled {background:#4b4b4b;color:#929292;border-color:#393939;}
QDialog#Vargov3D QLineEdit#sku, QDialog#Vargov3D QSpinBox {
  background:#646464;border:1px solid #3a3a3a;padding:0px 7px;
  font-size:14px;border-radius:1px;selection-background-color:#315582;selection-color:#fff;}
QDialog#Vargov3D QSpinBox QLineEdit {border:none;background:transparent;padding:0px;}
QDialog#Vargov3D QLineEdit#sku:hover, QDialog#Vargov3D QSpinBox:hover {border-color:#999;}
QDialog#Vargov3D QLineEdit#sku:focus, QDialog#Vargov3D QSpinBox:focus {border-color:#eee;background:#484848;}
QDialog#Vargov3D QToolButton {background:transparent;border:1px solid transparent;border-radius:3px;font-size:@caption;padding:0px;}
QDialog#Vargov3D QToolButton:hover, QDialog#Vargov3D QToolButton:focus {background:#636363;border-color:#737373;}
QDialog#Vargov3D QToolButton:checked {background:#3b3b3b;border:1px solid #D28200;}
QDialog#Vargov3D QToolButton#rollHeader {font-size:14px;font-weight:600;background:transparent;border:none;text-align:left;padding:0px 5px;}
QDialog#Vargov3D QToolButton#rollHeader:hover, QDialog#Vargov3D QToolButton#rollHeader:focus {background:#585858;}
QDialog#Vargov3D QPushButton#language {font-size:13px;}
QDialog#Vargov3D QPushButton#place {font-weight:600;background:#D28200;color:#fff;border-color:#D28200;}
QDialog#Vargov3D QPushButton#place:hover, QDialog#Vargov3D QPushButton#place:focus {border-color:#f5f5f5;}
QDialog#Vargov3D QPushButton#place:pressed {border-color:#101010;}
QDialog#Vargov3D QPushButton#place:disabled {background:#646464;color:#aaa;border-color:#393939;}
QDialog#Vargov3D QScrollArea, QDialog#Vargov3D QWidget#contents {background:transparent;border:0px;}
QDialog#Vargov3D QScrollBar:vertical {background:#414141;width:7px;margin:0;}
QDialog#Vargov3D QScrollBar::handle:vertical {background:#686868;border-radius:3px;min-height:24px;}
QDialog#Vargov3D QScrollBar::add-line:vertical, QDialog#Vargov3D QScrollBar::sub-line:vertical {height:0px;}
QDialog#Vargov3D QScrollBar::add-page:vertical, QDialog#Vargov3D QScrollBar::sub-page:vertical {background:transparent;}
"""
SUGGESTIONS = "QListView {font-family:'Segoe UI';font-size:14px;background:#505050;color:#fff;border:1px solid #333;selection-background-color:#696969;selection-color:#fff;} QListView::item {padding:4px 8px;}"
BASE = 638
SIZE_KEY = 'vargov3D_client_size_v3'

def openingSize(area, previous=None):
    # Qt gives us logical pixels. Windows display scaling is applied by Qt.
    width = max(BASE, area.width()-40)
    height = max(400, area.height()-80)
    if isinstance(previous, C.QSize) and previous.isValid():
        return C.QSize(min(previous.width(),width), min(previous.height(),height))
    side = max(BASE, min(900, int(area.width()*0.41), height))
    return C.QSize(side, min(int(side*1.34),height))

def scaledStyle(css, scale):
    def sub(match):
        value = int(match.group(1))
        return '%dpx' % (round(value*scale) if value>1 else value)
    return re.sub(r'(\d+)px',sub,css).replace('@caption','%dpx' % round(11*scale))

def rollout(stack):
    panel = W.QFrame()
    panel.setObjectName('rollout')
    row = W.QVBoxLayout(panel)
    row.setContentsMargins(1,1,1,1)
    row.setSpacing(0)
    header = W.QToolButton()
    header.setObjectName('rollHeader')
    header.setToolButtonStyle(C.Qt.ToolButtonTextBesideIcon)
    header.setSizePolicy(W.QSizePolicy.Expanding,W.QSizePolicy.Fixed)
    header.setCursor(C.Qt.PointingHandCursor)
    header.setCheckable(True)
    header.setChecked(True)
    header.setArrowType(C.Qt.DownArrow)
    row.addWidget(header)
    body = W.QWidget()
    body.setObjectName('body')
    row.addWidget(body)
    def toggle(opened):
        body.setVisible(opened)
        header.setArrowType(C.Qt.DownArrow if opened else C.Qt.RightArrow)
        row.invalidate()
        stack.invalidate()
    header.toggled.connect(toggle)
    stack.addWidget(panel)
    return header,body

class SizeChoice(W.QCheckBox):
    def paintEvent(self,event):
        W.QCheckBox.paintEvent(self,event)
        if self.isChecked():
            opt = W.QStyleOptionButton()
            self.initStyleOption(opt)
            box = self.style().subElementRect(W.QStyle.SE_CheckBoxIndicator,opt,self)
            p = G.QPainter(self)
            p.setRenderHint(G.QPainter.Antialiasing)
            p.translate(box.topLeft())
            p.scale(box.width()/16.0,box.height()/16.0)
            pen = G.QPen(G.QColor('#eee'))
            pen.setWidthF(2)
            p.setPen(pen)
            p.drawLine(3,8,7,12)
            p.drawLine(6,12,13,4)
            p.end()

class Wordmark(W.QWidget):
    def __init__(self, folder):
        W.QWidget.__init__(self)
        self.svg = QtSvg.QSvgRenderer(os.path.join(folder,'Brand.svg'),self)
        if not self.svg.isValid():
            raise RuntimeError('Missing brand artwork')
        self.setAccessibleName('Vargov®Design PRO')

    def paintEvent(self,event):
        painter = G.QPainter(self)
        painter.setRenderHint(G.QPainter.Antialiasing)
        self.svg.render(painter)
        painter.end()

class ShapeButton(W.QToolButton):
    # Qt 5 on Max 2020 can stretch 1x raster icons at fractional monitor scales.
    # Draw from the 2x original in logical units, keeping the native focus state.
    def __init__(self, image):
        W.QToolButton.__init__(self)
        self.picture = image
        self.setIcon(G.QIcon(image))
        # Tint only the unselected state. The original artwork retains its
        # transparent wireframe and brass highlights on hover and selection.
        self.muted = image.copy()
        brush = G.QPainter(self.muted)
        brush.setCompositionMode(G.QPainter.CompositionMode_SourceIn)
        brush.fillRect(self.muted.rect(), G.QColor('#e3e3e3'))
        brush.end()

    def paintEvent(self, event):
        opts = W.QStyleOptionToolButton()
        self.initStyleOption(opts)
        opts.text = ''
        opts.icon = G.QIcon()
        painter = W.QStylePainter(self)
        painter.drawComplexControl(W.QStyle.CC_ToolButton,opts)
        painter.setRenderHint(G.QPainter.SmoothPixmapTransform)
        scale = self.height()/72.0
        imageBox = C.QRectF((self.width()-62*scale)/2,3*scale,62*scale,44*scale)
        bright = self.isChecked() or self.underMouse() or self.hasFocus()
        painter.drawPixmap(imageBox,self.picture if bright else self.muted,C.QRectF(self.picture.rect()))
        painter.setPen(G.QColor('#ffffff' if bright else '#efefef'))
        painter.drawText(C.QRect(0,int(47*scale),self.width(),int(21*scale)),C.Qt.AlignCenter,self.text())
        painter.end()

class AuthorButton(ShapeButton):
    """Keep the first tile in place. Show an external destination before a click."""
    external = False

    def paintEvent(self,event):
        option = W.QStyleOptionToolButton()
        self.initStyleOption(option)
        option.text, option.icon = '', G.QIcon()
        p = W.QStylePainter(self)
        p.drawComplexControl(W.QStyle.CC_ToolButton,option)
        p.setRenderHint(G.QPainter.SmoothPixmapTransform)
        p.setRenderHint(G.QPainter.Antialiasing)
        s = self.height()/65.0
        w = self.width()
        if self.external:
            p.save()
            p.translate(w/2.0,18*s)
            p.scale(s,s)
            p.setPen(C.Qt.NoPen)
            p.setBrush(G.QColor('#383838'))
            p.drawRoundedRect(C.QRectF(-27,-11,54,22),4,4)
            font = p.font()
            font.setPixelSize(12)
            font.setBold(True)
            p.setFont(font)
            p.setPen(G.QColor('#ffffff'))
            p.drawText(C.QRect(-25,-11,36,22),C.Qt.AlignCenter,'3ddd')
            p.setPen(G.QPen(G.QColor('#D28200'),1.6))
            p.drawLine(11,4,19,-4)
            p.drawLine(12,-4,19,-4)
            p.drawLine(19,-4,19,3)
            p.restore()
        else:
            image = self.picture if self.underMouse() or self.hasFocus() else self.muted
            p.drawPixmap(C.QRectF((w-45*s)/2,2*s,45*s,32*s),image,C.QRectF(image.rect()))
        p.setPen(G.QColor('#f4f4f4'))
        for i,line in enumerate(self.text().split(' ',1)):
            p.drawText(C.QRect(0,int((33+13*i)*s),w,int(16*s)),C.Qt.AlignCenter,line)
        p.end()

def normalize(text):
    t = text.strip().upper()
    if t.startswith('LC'):
        t = t[2:]
    if re.match(r'^[0-9]{4}-[0-9]{1,3}$',t):
        return 'LC'+t
    if 1 <= len(t) <= 4 and all(c in '0123456789' for c in t):
        return 'LC' + t.zfill(4)
    return ''

def label(style=''):
    obj = W.QLabel()
    obj.setObjectName(style)
    return obj

def _vg_x(event):
    if hasattr(event, 'globalPosition'):
        return event.globalPosition().toPoint().x()
    return event.globalX()

class DragLabel(W.QLabel):
    """Drag a dimension label horizontally. No extra spin arrows in the fields."""
    start = None

    def mousePressEvent(self,event):
        if event.button()==C.Qt.LeftButton:
            self.start = (_vg_x(event),self.buddy().value())
            event.accept()
        else:
            W.QLabel.mousePressEvent(self,event)

    def mouseMoveEvent(self,event):
        if self.start is not None and event.buttons() & C.Qt.LeftButton:
            delta = _vg_x(event)-self.start[0]
            step = 1 if event.modifiers() & C.Qt.ShiftModifier else 10
            self.buddy().setValue(self.start[1]+step*delta)
            event.accept()
        else:
            W.QLabel.mouseMoveEvent(self,event)

    def mouseReleaseEvent(self,event):
        if self.start is not None:
            self.start = None
            self.window().preview()
        event.accept()

class Dialog(W.QDialog):
    def __init__(self, folder, insert, parent=None):
        W.QDialog.__init__(self, parent)
        self.setObjectName('Vargov3D')
        self.setWindowTitle('Vargov®Design Configurator')
        self.setWindowFlags(C.Qt.Dialog | C.Qt.WindowTitleHint | C.Qt.WindowCloseButtonHint)
        self.setAttribute(C.Qt.WA_DeleteOnClose)
        self.scaleFactor = None
        self.folder = folder
        self.session = insert
        self.editing = False
        self.seed = 0
        self.timer = C.QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.setInterval(220)
        self.timer.timeout.connect(self.preview)
        self.options = []
        self.ru, self.busy = True, False
        with io.open(os.path.join(folder,'catalog.json'), encoding='utf-8') as src:
            self.data = json.load(src)
        with io.open(os.path.join(folder,'library.json'), encoding='utf-8') as ref:
            self.data['library'] = json.load(ref)
        self.articles = {a['sku']:a for a in self.data['articles']}
        with io.open(os.path.join(folder,'authors.json'),encoding='utf-8') as src:
            photos = json.load(src)
        with io.open(os.path.join(folder,'authored.json'),encoding='utf-8') as src:
            self.installations = json.load(src)
        with io.open(os.path.join(folder,'ready.json'),encoding='utf-8') as src:
            self.fixedScenes = json.load(src)
        self.authors = {}
        for sku, offsets in self.installations.items():
            variants = [v for v in photos.get(sku,[]) if v['id'] in offsets]
            if len(variants)!=len(offsets) or not variants:
                raise ValueError('Incomplete gallery for '+sku)
            if variants:
                self.authors[sku] = variants
        self.available = set(self.articles) | set(self.fixedScenes) | set(self.authors)
        self.authorLinks = self.data.get('authorLinks',{})
        self.forms = self.data['forms']
        self.authorPlaced = None
        self.current = None
        self.shape = 0
        box = W.QVBoxLayout(self)
        head = W.QHBoxLayout()
        head.setSpacing(9)
        svg = os.path.join(folder,'VargovDesign3D.svg')
        renderer = QtSvg.QSvgRenderer(svg)
        if renderer.isValid():
            pix = G.QPixmap(64,64)
            pix.fill(C.Qt.transparent)
            painter = G.QPainter(pix)
            renderer.render(painter)
            painter.end()
            self.setWindowIcon(G.QIcon(pix))
        self.brand = Wordmark(folder)
        head.addWidget(self.brand)
        head.addStretch(1)
        self.lang = W.QPushButton()
        self.lang.setObjectName('language')
        self.lang.setCursor(C.Qt.PointingHandCursor)
        self.lang.setAutoDefault(False)
        self.lang.clicked.connect(self.switch)
        head.addWidget(self.lang)
        box.addLayout(head)
        self.scroll = W.QScrollArea()
        self.scroll.setFrameShape(W.QFrame.NoFrame)
        self.scroll.setWidgetResizable(True)
        self.scroll.setHorizontalScrollBarPolicy(C.Qt.ScrollBarAlwaysOff)
        content = W.QWidget()
        content.setObjectName('contents')
        stack = W.QVBoxLayout(content)
        stack.setContentsMargins(0,0,0,0)
        stack.setSizeConstraint(W.QLayout.SetMinAndMaxSize)
        skuRow = W.QHBoxLayout()
        self.skuLabel = label('section')
        skuRow.addWidget(self.skuLabel)
        self.sku = W.QLineEdit()
        self.sku.setObjectName('sku')
        self.sku.setPlaceholderText('LC0631')
        self.sku.installEventFilter(self)
        self.skuLabel.setBuddy(self.sku)
        hints = W.QCompleter(sorted(self.available), self)
        hints.setCaseSensitivity(C.Qt.CaseInsensitive)
        hints.setFilterMode(C.Qt.MatchContains)
        hints.setCompletionMode(W.QCompleter.PopupCompletion)
        self.sku.setCompleter(hints)
        self.sku.textChanged.connect(self.typed)
        self.sku.editingFinished.connect(self.resolve)
        self.sku.returnPressed.connect(self.resolve)
        skuRow.addWidget(self.sku, 1)
        stack.addLayout(skuRow)
        self.fixedInfo = label('section')
        self.fixedInfo.setWordWrap(True)
        self.fixedInfo.setTextFormat(C.Qt.PlainText)
        self.fixedInfo.hide()
        self.fixedPanel = W.QFrame()
        self.fixedPanel.setObjectName('rollout')
        self.fixedStack = W.QVBoxLayout(self.fixedPanel)
        self.fixedStack.addWidget(self.fixedInfo)
        self.readyPhoto = label('readyPhoto')
        self.readyPhoto.setAlignment(C.Qt.AlignCenter)
        self.readyPhoto.setSizePolicy(W.QSizePolicy.Ignored,W.QSizePolicy.Fixed)
        self.fixedStack.addWidget(self.readyPhoto)
        self.fixedAuthors = W.QPushButton()
        self.fixedAuthors.setAutoDefault(False)
        self.fixedAuthors.setCursor(C.Qt.PointingHandCursor)
        self.fixedAuthors.clicked.connect(self.openAuthors)
        self.fixedStack.addWidget(self.fixedAuthors)
        self.thumbs = W.QWidget()
        self.thumbGrid = W.QGridLayout(self.thumbs)
        self.thumbGrid.setContentsMargins(0,0,0,0)
        self.fixedStack.addWidget(self.thumbs)
        self.thumbButtons = []
        self.previewKey = None
        self.fixedPanel.hide()
        stack.addWidget(self.fixedPanel)
        self.paramsHeader,self.paramsBody = rollout(stack)
        params = self.paramsLayout = W.QVBoxLayout(self.paramsBody)
        self.sizeLabel = W.QGroupBox()
        params.addWidget(self.sizeLabel)
        self.sizeRow = W.QGridLayout(self.sizeLabel)
        self.sizes = []
        for i in range(max(len(set(a['sizes'])) for a in self.articles.values())):
            btn = SizeChoice()
            btn.setCursor(C.Qt.PointingHandCursor)
            btn.clicked.connect(self.toggleSize)
            self.sizeRow.addWidget(btn,i//3,i%3)
            self.sizes.append(btn)
        self.sizeRow.setColumnStretch(3,1)
        self.dimTitle = W.QGroupBox()
        params.addWidget(self.dimTitle)
        grid = W.QGridLayout(self.dimTitle)
        self.dimLabels = []
        self.spins = []
        for i,limit in enumerate((15000,15000,20000,20000)):
            row, col = divmod(i,2)
            cap = DragLabel()
            cap.setObjectName('dimension')
            cap.setCursor(C.Qt.SizeHorCursor)
            value = W.QSpinBox()
            value.setButtonSymbols(W.QAbstractSpinBox.NoButtons)
            value.setRange(0,limit)
            value.setSingleStep(10)
            value.setAlignment(C.Qt.AlignRight)
            value.setKeyboardTracking(True)
            value.valueChanged.connect(self.changed)
            value.lineEdit().textEdited.connect(self.changed)
            value.setAccelerated(True)
            value.installEventFilter(self)
            value.lineEdit().installEventFilter(self)
            cap.setBuddy(value)
            self.dimLabels.append(cap)
            self.spins.append(value)
            grid.addWidget(cap,row,2*col)
            grid.addWidget(value,row,2*col+1)
            grid.setColumnStretch(2*col+1,1)
        self.densityLabel = W.QGroupBox()
        params.addWidget(self.densityLabel)
        row = self.densityRow = W.QHBoxLayout(self.densityLabel)
        self.modes = ('airy','medium','dense','custom')
        self.storedCount = 20
        self.densities = []
        self.densityGroup = W.QButtonGroup(self)
        for i in range(len(self.modes)):
            btn = W.QRadioButton()
            btn.setCursor(C.Qt.PointingHandCursor)
            btn.clicked.connect(self.changed)
            self.densityGroup.addButton(btn,i)
            self.densities.append(btn)
            row.addWidget(btn)
        self.densities[1].setChecked(True)
        self.quantity = self.number(2,144,20)
        self.quantity.hide()
        row.addWidget(self.quantity)
        self.densities[-1].toggled.connect(self.quantity.setVisible)
        row.addStretch(1)
        self.title,self.formsBody = rollout(stack)
        self.title.toggled.connect(self.formTitle)
        self.tiles = W.QGridLayout(self.formsBody)
        self.hasGallery = None
        self.authorButton = AuthorButton(G.QPixmap(os.path.join(folder,'forms','author.png')))
        self.authorButton.setCursor(C.Qt.PointingHandCursor)
        self.authorButton.setSizePolicy(W.QSizePolicy.Ignored, W.QSizePolicy.Fixed)
        self.authorButton.clicked.connect(self.openAuthors)
        self.tiles.addWidget(self.authorButton,0,0)
        self.buttons = []
        self.group = W.QButtonGroup(self)
        self.group.setExclusive(True)
        for i,f in enumerate(self.forms):
            image = G.QPixmap(os.path.join(folder,'forms',f['key']+'.png'))
            if image.isNull():
                raise RuntimeError('Missing icon '+f['key'])
            button = ShapeButton(image)
            button.setCheckable(True)
            button.setCursor(C.Qt.PointingHandCursor)
            button.setSizePolicy(W.QSizePolicy.Ignored, W.QSizePolicy.Fixed)
            self.group.addButton(button,i)
            self.buttons.append(button)
            button.clicked.connect(lambda checked=False, idx=i: self.choose(idx))
        self.newControls(stack)
        stack.addStretch(1)
        self.scroll.setWidget(content)
        box.addWidget(self.scroll,1)
        self.status = label('status')
        self.status.setWordWrap(True)
        self.status.setVisible(False)
        self.status.setTextFormat(C.Qt.PlainText)
        box.addWidget(self.status)
        actions = W.QHBoxLayout()
        self.secondary = self.option(self.secondaryAction)
        self.secondary.setObjectName('secondary')
        self.secondary.setEnabled(False)
        self.selectionTimer = C.QTimer(self)
        self.selectionTimer.setInterval(350)
        self.selectionTimer.timeout.connect(self.refreshSelection)
        actions.addWidget(self.secondary,2)
        self.place = W.QPushButton()
        self.place.setObjectName('place')
        self.place.setCursor(C.Qt.PointingHandCursor)
        self.place.setAutoDefault(False)
        self.place.clicked.connect(self.pick)
        actions.addWidget(self.place,3)
        box.addLayout(actions)
        self.sku.setText(self.data['articles'][0]['sku'])
        self.translate()
        self.stack, self.skuRow, self.grid = stack, skuRow, grid
        self.grip = W.QSizeGrip(self)
        self.setMinimumSize(BASE,400)
        if hasattr(W.QWidget, 'screen'):
            monitor = (parent or self).screen() or G.QGuiApplication.primaryScreen()
            screen = monitor.availableGeometry()
        else:
            screen = W.QApplication.desktop().availableGeometry(parent or self)
        self.resize(openingSize(screen, W.QApplication.instance().property(SIZE_KEY)))
        self.applyScale()
        self.ensurePolished()
        self.sku.setFocus()
        self.sku.selectAll()
        self.preview()

    def option(self,callback,check=False):
        b = W.QPushButton()
        b.setObjectName('option')
        b.setCursor(C.Qt.PointingHandCursor)
        b.setAutoDefault(False)
        b.setCheckable(check)
        b.clicked.connect(callback)
        self.options.append(b)
        return b

    def number(self,low,high,initial=0):
        n = W.QSpinBox()
        n.setRange(low,high)
        n.setValue(initial)
        n.setButtonSymbols(W.QAbstractSpinBox.NoButtons)
        n.setAlignment(C.Qt.AlignRight)
        n.valueChanged.connect(self.changed)
        n.lineEdit().textEdited.connect(self.changed)
        n.installEventFilter(self)
        n.lineEdit().installEventFilter(self)
        return n

    def radios(self,layout,values):
        group = W.QButtonGroup(self)
        for i,text in enumerate(values):
            b = W.QRadioButton(text)
            b.setCursor(C.Qt.PointingHandCursor)
            group.addButton(b,i)
            layout.addWidget(b)
            b.clicked.connect(self.changed)
        group.button(0).setChecked(True)
        return group

    def newControls(self,stack):
        self.poseHead,self.poseBody = rollout(stack)
        self.poseHead.setChecked(False)
        body = self.poseLayout = W.QVBoxLayout(self.poseBody)
        self.orientation = W.QGroupBox()
        body.addWidget(self.orientation)
        self.orientRow = W.QHBoxLayout(self.orientation)
        self.orientKeys = (None,'vertical','horizontal','mix')
        self.orients = self.radios(self.orientRow,['']*4)
        self.orientRow.addStretch(1)
        self.fixedLabel = label('hint')
        body.addWidget(self.fixedLabel)
        self.rotation = W.QGroupBox()
        body.addWidget(self.rotation)
        self.rotationLayout = W.QVBoxLayout(self.rotation)
        self.spinRow = W.QHBoxLayout()
        self.rotationLayout.addLayout(self.spinRow)
        self.spinKeys = (None,'random','radial','rows')
        self.spinModes = self.radios(self.spinRow,['']*4)
        for b in self.spinModes.buttons():
            b.clicked.connect(self.resetArrows)
        self.spinRow.addStretch(1)
        self.turns = W.QHBoxLayout()
        self.rotationLayout.addLayout(self.turns)
        self.axisLabel = label('axis')
        self.turns.addWidget(self.axisLabel)
        self.axes = self.radios(self.turns,['X','Y','Z'])
        self.turns.addStretch(1)
        self.fromLabel = label('from')
        self.toLabel = label('to')
        self.t0,self.t1 = self.number(-180,180),self.number(-180,180)
        for cap,v in [(self.fromLabel,self.t0),(self.toLabel,self.t1)]:
            v.setSuffix('°')
            cap.setBuddy(v)
            self.turns.addWidget(cap)
            self.turns.addWidget(v)
        self.turns.addStretch(1)
        self.arrows = [self.option(self.direction,True) for _ in range(2)]
        for b,t in zip(self.arrows,['←','→']):
            b.setText(t)
            self.turns.addWidget(b)
        self.g4 = W.QWidget()
        self.g4Row = W.QHBoxLayout(self.g4)
        self.addG4 = SizeChoice()
        self.addG4.setCursor(C.Qt.PointingHandCursor)
        self.g4Row.addWidget(self.addG4)
        self.g4Row.addStretch(1)
        self.g4Count = self.number(1,144,1)
        self.g4Label = label('g4')
        self.g4Row.addWidget(self.g4Label)
        self.g4Row.addWidget(self.g4Count)
        self.addG4.toggled.connect(self.g4Count.setVisible)
        self.addG4.toggled.connect(self.g4Label.setVisible)
        self.addG4.toggled.connect(self.changed)
        self.g4Count.hide()
        self.g4Label.hide()
        self.paramsLayout.insertWidget(1,self.g4)
        W.QWidget.setTabOrder(self.sizes[-1],self.addG4)
        W.QWidget.setTabOrder(self.addG4,self.g4Count)
        W.QWidget.setTabOrder(self.g4Count,self.spins[0])
        self.authorSummary = label('section')
        self.authorSummary.setWordWrap(True)
        self.authorSummary.setTextFormat(C.Qt.PlainText)
        self.authorSummary.hide()
        stack.addWidget(self.authorSummary)
        self.quoteHead,self.quoteBody = rollout(stack)
        self.quoteHead.setChecked(False)
        self.quoteLayout = W.QVBoxLayout(self.quoteBody)
        self.draft = W.QPlainTextEdit()
        self.draft.setReadOnly(True)
        self.draft.setTabChangesFocus(True)
        self.quoteLayout.addWidget(self.draft)
        self.quoteHead.toggled.connect(self.changed)
        self.quoteText = label('hint')
        self.quoteText.setWordWrap(True)
        self.quoteLayout.addWidget(self.quoteText)
        self.quoteRow = W.QHBoxLayout()
        self.quoteLayout.addLayout(self.quoteRow)
        self.channels = []
        for channel in ('telegram','whatsapp','max','email'):
            btn = self.option(lambda checked=False,key=channel:self.openQuote(key))
            self.quoteRow.addWidget(btn,1)
            self.channels.append(btn)
        self.quoteInfo = label('hint')
        self.quoteInfo.setWordWrap(True)
        self.quoteInfo.hide()
        self.quoteLayout.addWidget(self.quoteInfo)
        for head in (self.poseHead,self.quoteHead):
            head.toggled.connect(self.reveal)

    def reveal(self,opened):
        if opened:
            panel = self.sender().parentWidget()
            C.QTimer.singleShot(0, lambda: self.scroll.ensureWidgetVisible(panel,0,2) if self.isVisible() else None)

    def resetArrows(self,*args):
        for b in self.arrows:
            b.setChecked(False)
        self.changed()

    def direction(self,*args):
        self.spinModes.setExclusive(False)
        for b in self.spinModes.buttons():
            b.setChecked(False)
        self.spinModes.setExclusive(True)
        if not any(b.isChecked() for b in self.arrows):
            self.spinModes.button(1).setChecked(True)
        self.changed()

    def availableOptions(self):
        a = self.articles.get(self.current,{})
        fixed = a.get('fixed')
        self.orientation.setVisible(not fixed)
        self.fixedLabel.setVisible(bool(fixed))
        if fixed:
            names = self.langText(['Исходное','Вертикально','Горизонтально','Микс'],
                                  ['Original','Vertical','Horizontal','Mix'])
            self.fixedLabel.setText(self.langText('Фиксированное положение. ','Fixed orientation. ')+names[self.orientKeys.index(fixed)])
            self.orients.button(0).setChecked(True)
            self.axes.button(2).setChecked(True)
        for i in (0,1):
            self.axes.button(i).setEnabled(not fixed)
        offer = a.get('offer','never')
        ok = offer=='always' or (offer=='bySize' and not any(
            b.isChecked() and b.text() in a.get('noG4',[]) for b in self.sizes))
        if not ok:
            self.addG4.setChecked(False)
        self.g4.setVisible(ok)

    def openQuote(self,channel):
        if self.busy:
            return
        self.quoteInfo.hide()
        try:
            if self.authorPlaced:
                sku,item = self.authorPlaced
                q = quoteAuthorVD(sku,item,self.ru)
            elif self.fixedMode():
                sku=normalize(self.sku.text())
                q=quoteAuthorVD(sku,self.fixedItem(sku),self.ru)
            else:
                s = self.settings()
                points = self.calculate(s)
                s['count'] = sum(row[0]!=0 for row in points)
                q = quoteVD(s,self.ru)
            url = C.QUrl.fromEncoded(q[channel].encode('utf-8'))
            if not url.isValid() or url.scheme()!=('mailto' if channel=='email' else 'https'):
                raise ValueError(self.langText('Проверьте адрес.','Check the address.'))
            if channel=='max':
                W.QApplication.clipboard().setText(q['text'])
            # Open a draft only on a deliberate click. No submission from Max.
            if not G.QDesktopServices.openUrl(url):
                self.quoteInfo.setText(self.langText('Не удалось открыть приложение. Проверьте настройки Windows.',
                    'Cannot open the app. Check Windows settings.'))
            elif channel=='max':
                self.quoteInfo.setText(self.langText('Текст скопирован. Вставьте его в MAX и отправьте.',
                    'Text copied. Paste it in MAX and send.'))
            else:
                self.quoteInfo.setText(self.langText('Проверьте черновик и нажмите «Отправить» в приложении.',
                    'Review the draft and press Send in the app.'))
            self.quoteInfo.show()
        except Exception as exc:
            self.failed(exc)

    def modelLink(self,sku):
        if sku not in self.available or sku in self.authors:
            return ''
        url = self.authorLinks.get(sku,'')
        prefix = 'https://3ddd.ru/users/vargov/models?'
        series = 'order=relevance&subquery=%D1%81%D1%82%D0%B5%D1%80%D0%B6%D0%B5%D0%BD%D1%8C%20%D0%BF%D0%BE%D0%BB%D0%BE%D1%82%D0%BD%D0%BE'
        if url == prefix+'tag='+sku.lower() or (sku in self.fixedScenes and url==prefix+series):
            return url
        return ''

    def openAuthors(self,*args):
        if self.busy or self.authorPlaced:
            return
        sku = normalize(self.sku.text())
        if sku in self.authors:
            return self.authorAt(0)
        link = self.modelLink(sku)
        if not link:
            return
        # A public collection, never a file import or an automatic download.
        url = C.QUrl.fromEncoded(link.encode('ascii'))
        if not url.isValid() or not G.QDesktopServices.openUrl(url):
            W.QMessageBox.warning(self,'3ddd',self.langText(
                'Не удалось открыть 3ddd. Проверьте браузер по умолчанию.',
                'Could not open 3ddd. Check your default browser.'))

    def authorAt(self,initial):
        sku = normalize(self.sku.text())
        if self.busy or self.authorPlaced or sku not in self.authors:
            return
        tr = self.langText
        gallery = W.QDialog(self)
        gallery.setObjectName('Vargov3D')
        gallery.setWindowTitle(tr('Авторские композиции','Author compositions')+' · '+sku)
        scale = self.scaleFactor
        def px(x):
            return int(round(x*scale))
        gallery.setStyleSheet(scaledStyle(STYLE,scale))
        layout = W.QVBoxLayout(gallery)
        view = W.QListWidget()
        view.setViewMode(W.QListView.IconMode)
        view.setMovement(W.QListView.Static)
        view.setResizeMode(W.QListView.Adjust)
        view.setHorizontalScrollBarPolicy(C.Qt.ScrollBarAlwaysOff)
        view.setVerticalScrollMode(W.QAbstractItemView.ScrollPerPixel)
        view.setUniformItemSizes(True)
        view.setGridSize(C.QSize(px(133),px(132)))
        view.setIconSize(C.QSize(px(100),px(100)))
        layout.addWidget(view,1)
        details = label()
        note = label('hint')
        note.setWordWrap(True)
        layout.addWidget(details)
        layout.addWidget(note)
        actions = W.QHBoxLayout()
        layout.addLayout(actions)
        cancel = W.QPushButton(tr('Отмена','Cancel'))
        use = W.QPushButton(tr('Выбрать точку на потолке','Pick a point on the ceiling'))
        use.setObjectName('place')
        for button in (cancel,use):
            button.setMinimumHeight(px(34))
            button.setAutoDefault(False)
            actions.addWidget(button,1)
        pending = W.QWidget()
        decisions = W.QHBoxLayout(pending)
        decisions.setContentsMargins(0,0,0,0)
        discard = W.QPushButton(tr('Отменить правку и выбрать точку','Discard edits and pick a point'))
        applyEdit = W.QPushButton(tr('Применить и выбрать точку','Apply and pick a point'))
        applyEdit.setObjectName('place')
        for button in (discard,applyEdit):
            button.setAutoDefault(False)
            button.setMinimumHeight(px(34))
            decisions.addWidget(button,1)
        pending.hide()
        layout.addWidget(pending)
        variants = self.authors[sku]
        offsets = self.installations.get(sku,{})
        atlasNo = -1
        for v in variants:
            index = v['tile']
            if atlasNo!=index//400:
                atlasNo = index//400
                fileName = 'authors.jpg' if not atlasNo else 'authors-%d.jpg' % (atlasNo+1)
                sheet = G.QPixmap(os.path.join(self.folder,fileName))
            icon = G.QIcon(sheet.copy(index%20*100,index%400//20*100,100,100))
            title = os.path.splitext(os.path.basename(v['photo']))[0]
            item = W.QListWidgetItem(icon, title)
            item.setTextAlignment(C.Qt.AlignCenter)
            view.addItem(item)
        def select(row):
            if row<0:
                return
            v = variants[row]
            details.setText(sku+'    '+(' × '.join(str(n) for n in v['dims']))+
                            tr(' мм    ',' mm    ')+str(v['count'])+tr(' шт.',' pcs.'))
            pending.hide()
            use.show()
            use.setText(self.pointLabel(v.get('place')))
            note.setText(tr('Готовая авторская расстановка. Параметры зафиксированы.',
                            'Original composition with a fixed layout.'))
        def requestPoint():
            if not self.editing:
                gallery.accept()
                return
            use.hide()
            note.setText(tr('Что сделать с изменениями текущей композиции?',
                            'What should happen to your current edits?'))
            pending.show()
        cancel.clicked.connect(gallery.reject)
        use.clicked.connect(requestPoint)
        applyEdit.clicked.connect(gallery.accept)
        discard.clicked.connect(lambda: gallery.done(2))
        view.currentRowChanged.connect(select)
        view.setCurrentRow(initial)
        gallery.resize(self.width(), min(self.height(),px(565)))
        if initial:
            view.scrollToItem(view.currentItem(),W.QAbstractItemView.PositionAtCenter)
        self.timer.stop()
        self.busy = True
        result = 0
        missed = False
        try:
            result = getattr(gallery,'exec')() if hasattr(gallery,'exec') else gallery.exec_()
            if not result or view.currentRow()<0:
                return
            item = variants[view.currentRow()]
            variant = item['id']
            if variant not in offsets:
                return
            if self.editing:
                if result==2:
                    original = self.session.original
                    self.session.cancel(self.calculate,self.ru)
                    self.editing = False
                    if original is not None:
                        self.restore(original)
                else:
                    s = self.settings()
                    self.session.write(s,self.calculate(s),self.ru)
                    self.session.finish()
                    self.editing = False
                self.actionsText()
            self.hide()
            if item.get('place'):
                inserted=self.session.rt.VG3DInsertReady(sku,offsets[variant],self.ru,variant=variant,archiveName='authored.bin')
            else:
                inserted=self.session.rt.VG3DInsertAuthored(sku,variant,offsets[variant],self.ru)
            if inserted:
                self.authorResult((sku,item))
            else:
                self.status.hide()
                result = 0
                missed = self.pointFeedback()
        except Exception as exc:
            self.failed(exc)
        finally:
            gallery.deleteLater()
            self.busy = False
            self.show()
            self.raise_()
            self.activateWindow()
            if self.editing or (not result and not missed):
                self.changed()

    def pointLabel(self,anchor):
        if anchor=='wall':
            return self.langText('Выбрать точку на стене','Pick a point on the wall')
        if anchor=='floor':
            return self.langText('Выбрать точку на поверхности','Pick a point on the surface')
        return self.langText('Выбрать точку на потолке','Pick a point on the ceiling')

    def fixedPreviews(self,sku):
        self.fixedPanel.setVisible(bool(sku))
        if not sku:
            return
        factor = self.scaleFactor or 1.0
        def px(v):
            return int(round(v*factor))
        isReady = sku in self.fixedScenes
        self.readyPhoto.setVisible(isReady)
        self.thumbs.setVisible(not isReady)
        self.readyPhoto.setAccessibleName(self.langText('Готовая модель ','Ready model ')+sku)
        key=(sku,factor,self.ru)
        if key==self.previewKey:
            return
        self.previewKey = key
        self.fixedStack.setContentsMargins(px(12),px(9),px(12),px(12))
        self.fixedStack.setSpacing(px(8))
        self.thumbGrid.setSpacing(px(6))
        for b in self.thumbButtons:
            self.thumbGrid.removeWidget(b)
            b.hide()
            b.deleteLater()
        self.thumbButtons = []
        self.readyPhoto.clear()
        if isReady:
            # The atlas follows the same sorted catalogue as ready.json.
            number = sorted(self.fixedScenes).index(sku)
            sheet = G.QPixmap(os.path.join(self.folder,'ready.jpg'))
            side = px(222 if sku in self.authors else 256)
            image = sheet.copy(number%8*256,number//8*256,256,256)
            self.readyPhoto.setFixedHeight(side)
            self.readyPhoto.setPixmap(image.scaled(side,side,C.Qt.KeepAspectRatio,C.Qt.SmoothTransformation))
            return
        variants = self.authors[sku]
        total = len(variants)
        columns = 2 if total==4 else min(total, 5 if total>12 else 4 if total>6 else 3)
        side = px(186 if columns<3 else 154 if columns==3 else 127 if columns==4 else 100)
        for i in range(5):
            self.thumbGrid.setColumnStretch(i,1 if i<columns else 0)
        atlasNo = -1
        for i,v in enumerate(variants):
            tile = v['tile']
            if atlasNo!=tile//400:
                atlasNo = tile//400
                name = 'authors.jpg' if not atlasNo else 'authors-%d.jpg' % (atlasNo+1)
                sheet = G.QPixmap(os.path.join(self.folder,name))
            thumb = sheet.copy(tile%20*100,tile%400//20*100,100,100)
            b = W.QToolButton()
            b.setObjectName('authorPhoto')
            b.setToolButtonStyle(C.Qt.ToolButtonTextUnderIcon)
            b.setCursor(C.Qt.PointingHandCursor)
            b.setSizePolicy(W.QSizePolicy.Ignored,W.QSizePolicy.Fixed)
            b.setFixedHeight(side+px(27 if total>12 else 33))
            caption = v['id']
            if columns<=2:
                caption += '    ·    '+' × '.join(str(n) for n in v['dims'])+self.langText(' мм',' mm')
            b.setText(caption)
            b.setAccessibleName(self.langText('Открыть в галерее ','Open in gallery ')+sku+' '+v['id'])
            b.setIcon(G.QIcon(thumb.scaled(side,side,C.Qt.KeepAspectRatio,C.Qt.SmoothTransformation)))
            b.setIconSize(C.QSize(side,side))
            b.clicked.connect(lambda checked=False,index=i:self.authorAt(index))
            self.thumbGrid.addWidget(b,i//columns,i%columns)
            self.thumbButtons.append(b)

    def fixedMode(self):
        sku=normalize(self.sku.text())
        return sku in self.available and sku not in self.articles

    def fixedItem(self,sku):
        info=self.fixedScenes[sku]
        return dict(id='ready',code=info['code'],place=info['place'],
                    dims=[int(round(info[a])) for a in ('lengthMm','widthMm','heightMm')],
                    count=int(info['elements']))

    def fixedPreview(self,sku):
        self.status.hide()
        self.status.setToolTip('')
        self.draft.clear()
        for channel in self.channels:
            channel.setEnabled(sku in self.fixedScenes)
        if sku in self.fixedScenes:
            item=self.fixedItem(sku)
            self.fixedInfo.setText(self.langText('Готовая модель','Ready model')+'   ·   '+
                ' × '.join(str(v) for v in item['dims'])+self.langText(' мм',' mm'))
            self.draft.setPlainText(quoteAuthorVD(sku,item,self.ru)['text'])
        else:
            self.fixedInfo.setText(self.langText('Авторские композиции','Original compositions')+
                '   ·   '+str(len(self.authors[sku])))
        self.actionsText()
        return True

    def insertReady(self,sku):
        if self.editing or self.busy:
            return
        if sku not in self.fixedScenes:
            self.openAuthors()
            return
        self.busy=True
        self.timer.stop()
        try:
            item=self.fixedItem(sku)
            self.hide()
            if self.session.rt.VG3DInsertReady(sku,self.fixedScenes[sku]['offset'],self.ru):
                self.authorResult((sku,item))
            else:
                self.pointFeedback()
        except Exception as exc:
            self.failed(exc)
        finally:
            self.busy=False
            self.show()
            self.raise_()
            self.activateWindow()

    def authorResult(self,placed):
        self.authorPlaced = placed
        for widget in (self.skuLabel,self.sku,self.paramsHeader.parentWidget(),
                       self.title.parentWidget(),self.poseHead.parentWidget()):
            widget.setVisible(not placed)
        self.authorSummary.setVisible(bool(placed))
        self.showMode()
        self.status.hide()
        self.status.setToolTip('')
        self.quoteInfo.hide()
        self.draft.clear()
        self.scroll.verticalScrollBar().setValue(0)
        self.actionsText()
        if placed:
            self.renderAuthor()
        else:
            self.preview()

    def renderAuthor(self):
        sku,item = self.authorPlaced
        tr = self.langText
        name=(tr(' · Готовая модель',' · Ready model') if item['id']=='ready' else
              tr(' · Авторская композиция ',' · Author composition ')+item['id'])
        self.authorSummary.setText(sku+name+'\n'+
            ' × '.join(str(n) for n in item['dims'])+tr(' мм · ',' mm · ')+str(item['count'])+tr(' шт.',' pcs.'))
        self.draft.setPlainText(quoteAuthorVD(sku,item,self.ru)['text'])
        for button in self.channels:
            button.setEnabled(True)

    def refreshSelection(self):
        if self.authorPlaced:
            self.secondary.setEnabled(False)
            return
        if self.editing:
            self.secondary.setEnabled(True)
            return
        available = False
        if self.session is not None:
            try:
                rt = self.session.rt
                head = rt.VG3DSelected()
                if head is not None:
                    available = unpackVD(rt.VG3DRead(head))['sku'] in self.articles
            except Exception:
                pass
        self.secondary.setEnabled(available)

    def showEvent(self,event):
        W.QDialog.showEvent(self,event)
        self.refreshSelection()
        self.selectionTimer.start()

    def hideEvent(self,event):
        self.selectionTimer.stop()
        W.QDialog.hideEvent(self,event)

    def resizeEvent(self, event):
        W.QDialog.resizeEvent(self,event)
        if hasattr(self,'grip'):
            self.applyScale()

    def done(self, result):
        if self.busy:
            return
        self.timer.stop()
        if self.editing:
            self.secondaryAction()
            if self.editing:
                return
        W.QApplication.instance().setProperty(SIZE_KEY,self.size())
        W.QDialog.done(self,result)

    def applyScale(self):
        # Width drives text and control size. Short windows scroll only the
        # form, leaving the language and placement controls within reach.
        self.grip.setGeometry(self.width()-17,self.height()-17,17,17)
        factor = max(1.0, min(2.5, int(40*self.width()/BASE)/40))
        if factor == self.scaleFactor:
            return
        self.scaleFactor = factor
        def px(n):
            return int(round(n*factor))
        style = scaledStyle(STYLE,factor)
        self.setStyleSheet(style)
        # Older Qt keeps the font from first polish on grandchildren
        # inside the viewport. Re-resolve all rules on each scale step.
        for w in self.scroll.widget().findChildren(W.QWidget):
            w.style().unpolish(w)
            w.style().polish(w)
            w.updateGeometry()
        self.sku.completer().popup().setStyleSheet(scaledStyle(SUGGESTIONS,factor))
        self.layout().setContentsMargins(px(7),px(8),px(8),px(9))
        self.layout().setSpacing(px(7))
        self.brand.setFixedSize(px(191),px(24))
        self.lang.setFixedSize(px(42),px(26))
        self.stack.setSpacing(px(5))
        self.skuRow.setContentsMargins(px(9),px(5),px(9),px(7))
        self.skuRow.setSpacing(px(16))
        self.paramsLayout.setContentsMargins(px(21),0,px(14),px(9))
        self.paramsLayout.setSpacing(px(7))
        for head in [self.paramsHeader,self.title,self.poseHead,self.quoteHead]:
            head.setFixedHeight(px(32))
            head.setIconSize(C.QSize(px(14),px(14)))
        for row in [self.sizeRow,self.grid,self.densityRow,self.orientRow,self.rotationLayout]:
            row.setContentsMargins(px(12),px(16),px(12),px(8))
            row.setSpacing(px(20))
        self.densityRow.setSpacing(px(10))
        self.orientRow.setSpacing(px(13))
        self.spinRow.setSpacing(px(15))
        self.turns.setSpacing(px(7))
        self.rotationLayout.setSpacing(px(10))
        for layout in (self.poseLayout,self.quoteLayout):
            layout.setContentsMargins(px(21),0,px(14),px(9))
            layout.setSpacing(px(7))
        self.g4Row.setContentsMargins(px(12),px(1),px(12),px(1))
        self.g4Row.setSpacing(px(8))
        self.quoteRow.setSpacing(px(6))
        self.sizeRow.setVerticalSpacing(px(5))
        self.grid.setHorizontalSpacing(px(12))
        self.grid.setVerticalSpacing(px(8))
        self.tiles.setContentsMargins(px(7),px(2),px(7),px(8))
        self.tiles.setSpacing(px(2))
        self.sku.setFixedHeight(px(29))
        for field in self.spins:
            field.setFixedHeight(px(26))
        for button in [self.authorButton]+self.buttons:
            button.setFixedHeight(px(65))
        for b in self.options+[self.secondary,self.place,self.fixedAuthors]:
            b.setFixedHeight(px(34))
        for b in self.arrows:
            b.setFixedSize(px(38),px(26))
        self.draft.setFixedHeight(px(112))
        for b in [self.quantity,self.g4Count,self.t0,self.t1]:
            b.setFixedSize(px(72),px(26))
        if self.fixedMode() and not self.authorPlaced:
            self.fixedPreviews(normalize(self.sku.text()))
        self.stack.activate()

    def eventFilter(self, obj, event):
        if event.type()==C.QEvent.ShortcutOverride:
            event.accept()
            return True
        return W.QDialog.eventFilter(self,obj,event)

    def langText(self,ru,en):
        return ru if self.ru else en

    def switch(self):
        self.ru = not self.ru
        self.translate()

    def formTitle(self,*args):
        text = self.langText('Форма композиции','Composition shape')
        if not self.title.isChecked() and not self.fixedMode():
            text += '   ·   '+self.buttons[self.shape].text()
        self.title.setText(text)

    def translate(self):
        self.paramsHeader.setText(self.langText('Параметры','Parameters'))
        self.authorButton.setText(self.langText('Авторские композиции','Original compositions'))
        self.draft.setAccessibleName(self.langText('Текст заявки','Request text'))
        self.lang.setText(self.langText('EN','RU'))
        self.skuLabel.setText(self.langText('Артикул','Article'))
        self.sku.setAccessibleName(self.skuLabel.text())
        self.dimTitle.setTitle(self.langText('Размер композиции, мм','Composition size, mm'))
        for i,text in enumerate(self.langText(
            ['Длина','Ширина','Высота облака','Отступ от потолка'],
            ['Length','Width','Cloud height','Ceiling gap'])):
            self.dimLabels[i].setText(text)
            self.dimLabels[i].setToolTip(self.langText(
                'Потяните влево или вправо. С Shift шаг 1 мм.',
                'Drag left or right. Hold Shift for 1 mm steps.'))
            self.spins[i].setAccessibleName(text)
            if i>=2:
                helpText = self.langText(
                    ['Высота облака элементов без подвесов.','От потолка до верхнего элемента.'],
                    ['Element cloud height without suspension cables.','Ceiling to topmost element.'])[i-2]
                self.dimLabels[i].setToolTip(helpText+' '+self.dimLabels[i].toolTip())
                self.spins[i].setToolTip(helpText)
        for b, f in zip(self.buttons, self.forms):
            name = f['name'][0 if self.ru else 1]
            b.setText(name.split(' / ')[0])
            b.setToolTip(name)
            b.setAccessibleName(name)
        self.formTitle()
        self.sizeLabel.setTitle(self.langText('Размер элемента, мм','Element size, mm'))
        self.densityLabel.setTitle(self.langText('Плотность','Density'))
        for b,text in zip(self.densities,self.langText(
                ['Воздушная','Средняя','Насыщенная','Настроить'],['Airy','Medium','Dense','Custom'])):
            b.setText(text)
        tr = self.langText
        self.quantity.setAccessibleName(tr('Количество элементов','Element count'))
        self.quantity.setToolTip(tr('Количество элементов без дополнительных диодов. От 2 до 144.',
                                     'Elements excluding additional G4 lamps. From 2 to 144.'))
        self.poseHead.setText(tr('Расположение элементов','Element placement'))
        self.orientation.setTitle(tr('Положение','Orientation'))
        self.rotation.setTitle(tr('Вращение','Rotation'))
        for i,text in enumerate(tr(['Исходное','Вертикально','Горизонтально','Микс'],
                                   ['Original','Vertical','Horizontal','Mix'])):
            self.orients.button(i).setText(text)
        for i,text in enumerate(tr(['Исходное','Хаотично','Из центра','Рядно'],
                                    ['Original','Random','Radial','Rows'])):
            self.spinModes.button(i).setText(text)
        self.axisLabel.setText(tr('Ось','Axis'))
        self.fromLabel.setText(tr('от','from'))
        self.toLabel.setText(tr('до','to'))
        for v,txt in zip([self.t0,self.t1],tr(['Начальный угол','Конечный угол'],['Start angle','End angle'])):
            v.setAccessibleName(txt)
            v.setToolTip(txt+tr(' от −180° до 180°.',' from −180° to 180°.'))
        for b,txt in zip(self.arrows,tr(['Влево','Вправо'],['Left','Right'])):
            b.setAccessibleName(txt)
            b.setToolTip(txt+tr('. Включите обе стрелки для двух направлений.','. Select both arrows for both directions.'))
        self.addG4.setText(tr('Добавить диоды в композицию','Add G4 lamps to the composition'))
        self.g4Label.setText(tr('G4, шт.','G4 count'))
        self.g4Count.setAccessibleName(self.g4Label.text())
        self.quoteHead.setText(tr('Узнать стоимость','Request a quote'))
        self.quoteText.setText(tr('Выберите, где открыть заявку. Проверьте параметры и отправьте её сами. В MAX вставьте текст из буфера.',
                                 'Choose an app, review the draft and send it. For MAX, paste the text from the clipboard.'))
        for b,txt in zip(self.channels,['Telegram','WhatsApp','MAX',tr('Почта','Email')]):
            b.setText(txt)
        self.availableOptions()
        self.showMode()
        self.actionsText()
        self.changed()

    def actionsText(self):
        self.refreshSelection()
        if self.authorPlaced:
            self.secondary.setText(self.langText('Изменить выбранную','Edit selected'))
            self.place.setText(self.langText('К параметрам','Back to settings'))
        elif self.editing:
            self.secondary.setText(self.langText('Отменить','Cancel'))
            self.place.setText(self.langText('Применить','Apply'))
        else:
            self.secondary.setText(self.langText('Изменить выбранную','Edit selected'))
            sku=normalize(self.sku.text())
            if self.fixedMode() and sku not in self.fixedScenes:
                self.place.setText(self.authorButton.text())
            else:
                self.place.setText(self.pointLabel(self.fixedScenes.get(sku,{}).get('place')))

    def choose(self, idx):
        self.shape = idx
        self.buttons[idx].setChecked(True)
        self.formTitle()
        self.changed()

    def typed(self, text):
        sku = normalize(text)
        self.scroll.verticalScrollBar().setValue(0)
        self.showMode()
        self.actionsText()
        if sku in self.articles and sku != self.current:
            if self.densityGroup.checkedId() in (-1,3):
                self.densities[1].setChecked(True)
            self.current = sku
            a = self.articles[sku]
            self.seed = 0
            labels = []
            for tag in a['sizes']:
                if tag not in labels:
                    labels.append(tag)
            for i,b in enumerate(self.sizes):
                b.setText(labels[i] if i<len(labels) else '')
                b.setChecked(i<len(labels))
                b.setVisible(i<len(labels))
            for b,v in zip(self.spins,a['dims']):
                b.setValue(v)
            self.resetPose({})
            self.availableOptions()
            self.choose(next(i for i,f in enumerate(self.forms) if f['key']==a['shape']))
        self.sku.setToolTip('')
        self.changed()

    def showMode(self):
        sku = normalize(self.sku.text())
        fixed=self.fixedMode()
        hidden=bool(self.authorPlaced)
        fixedOnly=fixed and sku not in self.fixedScenes
        self.fixedInfo.setVisible(fixed and not hidden)
        self.fixedPreviews(sku if fixed and not hidden else None)
        for panel in (self.paramsHeader,self.poseHead):
            panel.parentWidget().setVisible(not hidden and not fixed)
        self.title.parentWidget().setVisible(not hidden and not fixed)
        self.quoteHead.parentWidget().setVisible(hidden or not fixedOnly)
        link = self.modelLink(sku)
        show = sku in self.authors or bool(link)
        caption = self.authorButton.text()
        if link:
            caption += self.langText(' · Ленты на 3ddd',' · Ribbon series on 3ddd') if 'subquery=' in link else ' · 3ddd'
        self.authorButton.external = bool(link)
        self.authorButton.setAccessibleName(caption)
        self.authorButton.update()
        self.fixedAuthors.setVisible(sku in self.fixedScenes and show)
        self.fixedAuthors.setText(caption+('  ↗' if link else ''))
        self.formTitle()
        if (show,fixed) == self.hasGallery:
            return
        self.hasGallery = (show,fixed)
        # Keep the 21 form IDs stable. Opening the gallery must not change the current form.
        for b in self.buttons:
            self.tiles.removeWidget(b)
            b.setVisible(not fixed)
        self.authorButton.setVisible(show)
        columns = 6 if show else 7
        for i in range(7):
            self.tiles.setColumnStretch(i,1 if i<columns else 0)
        for i,b in enumerate(self.buttons,int(show)):
            self.tiles.addWidget(b,i//columns,i%columns)

    def resolve(self):
        sku = normalize(self.sku.text())
        if sku not in self.available:
            return False
        if self.sku.text()!=sku:
            self.sku.setText(sku)
        return True

    def toggleSize(self,*args):
        if not any(b.isChecked() for b in self.sizes):
            self.sender().setChecked(True)
        self.availableOptions()
        self.changed()

    def changed(self,*args):
        if hasattr(self,'quoteInfo'):
            self.quoteInfo.hide()
        if self.authorPlaced:
            self.renderAuthor()
            return
        if not self.busy:
            if any(cap.start is not None for cap in self.dimLabels):
                if not self.timer.isActive():
                    self.timer.start(80)
            else:
                self.timer.start(220)

    def settings(self):
        sku = normalize(self.sku.text())
        if sku not in self.articles:
            if sku in self.data.get('library',[]):
                raise ValueError(self.langText('Этот артикул пока недоступен в 3ds Max.',
                                               'This article is not yet available in 3ds Max.'))
            raise ValueError(self.langText('Выберите доступный артикул.','Choose an available article.'))
        if not all(b.hasAcceptableInput() for b in self.spins if b.isEnabled()):
            raise ValueError(self.langText('Проверьте введённые значения.','Check the values entered.'))
        mode = self.densityGroup.checkedId()
        if not all(v.hasAcceptableInput() for v in (self.t0,self.t1,self.quantity,self.g4Count) if not v.isHidden()):
            raise ValueError(self.langText('Проверьте количество и углы.','Check quantities and angles.'))
        if self.t0.value()>self.t1.value():
            raise ValueError(self.langText('Начальный угол должен быть не больше конечного.','The start angle must not exceed the end angle.'))
        turns = sum(1<<i for i,b in enumerate(self.arrows) if b.isChecked())
        spin = (None,'left','right','leftRight')[turns] if turns else self.spinKeys[self.spinModes.checkedId()]
        orient = self.orientKeys[self.orients.checkedId()]
        axis = 'xyz'[self.axes.checkedId()]
        diodes = self.g4Count.value() if self.addG4.isChecked() else 0
        extra = {}
        if orient or spin or self.t0.value() or self.t1.value() or diodes or (axis!='x' and not self.articles[sku].get('fixed')):
            extra.update(orient=orient,spin=spin,axis=axis,t0=self.t0.value(),t1=self.t1.value(),diodes=diodes)
        return dict(sku=sku, dims=[b.value() for b in self.spins], seed=self.seed,
                    sizes=[b.text() for b in self.sizes if b.isChecked()],
                    density=self.modes[mode], count=self.quantity.value() if mode==3 else self.storedCount,
                    shape=self.forms[self.shape]['key'], **extra)

    def calculate(self,s):
        form = next(f for f in self.forms if f['key']==s['shape'])
        return plan(self.folder,self.articles[s['sku']],form,s['dims'],self.ru,
                    s['sizes'],s['density'],s['count'],s['seed'],
                    **{k:s[k] for k in ('orient','spin','axis','t0','t1','diodes') if k in s})

    def resetPose(self,s):
        self.orients.button(self.orientKeys.index(s.get('orient'))).setChecked(True)
        self.axes.button('xyz'.index(s.get('axis','x'))).setChecked(True)
        spin = s.get('spin')
        for b,side in zip(self.arrows,['left','right']):
            b.setChecked(spin in (side,'leftRight'))
        if spin in self.spinKeys:
            self.spinModes.button(self.spinKeys.index(spin)).setChecked(True)
        else:
            self.direction()
        self.t0.setValue(s.get('t0',0))
        self.t1.setValue(s.get('t1',0))
        self.addG4.setChecked(bool(s.get('diodes')))
        self.g4Count.setValue(s.get('diodes') or 1)

    def restore(self,s):
        self.sku.setText(s['sku'])
        for field,v in zip(self.spins,s['dims']):
            field.setValue(v)
        for b in self.sizes:
            b.setChecked(b.text() in s['sizes'])
        self.storedCount = s['count']
        self.quantity.setValue(s['count'])
        self.densities[self.modes.index(s['density'])].setChecked(True)
        self.resetPose(s)
        self.availableOptions()
        self.seed = s['seed']
        self.choose(next(i for i,f in enumerate(self.forms) if f['key']==s['shape']))

    def report(self,points):
        self.storedCount = sum(p[0]!=0 for p in points)
        if self.densityGroup.checkedId()!=3:
            self.quantity.setValue(self.storedCount)
        messages = []
        lamps = len(points)-self.storedCount
        if lamps:
            messages.append(self.langText('Дополнительные G4','Extra G4')+' × %d · %d ' % (lamps,2*lamps)+self.langText('Вт','W'))
        if self.editing:
            messages.append(self.langText('Обновление во вьюпорте','Live in viewport'))
        if self.articles[self.current].get('finish')=='standard':
            messages.append(self.langText('Типовые материалы Corona','Standard Corona materials'))
        if not lamps and self.articles[self.current].get('autoG4'):
            messages.append(self.langText('Без дополнительных G4','Without extra G4 lamps'))
        self.status.setText('   ·   '.join(messages))
        self.status.setVisible(bool(messages))

    def pointFeedback(self):
        miss = getattr(self.session.rt, 'VG3DPointMiss', 0)
        if not miss:
            return
        self.timer.stop()
        if miss == 2:
            msg = self.langText('Щёлкните по вертикальной грани стены.',
                                'Click a vertical wall face.')
        elif miss == 3:
            msg = self.langText('Щёлкните по горизонтальной грани пола.',
                                'Click a horizontal floor face.')
        else:
            msg = self.langText('Выберите точку внутри горизонтальной грани потолка.',
                                'Pick a point inside a horizontal ceiling face.')
        self.status.setText(self.langText('Точка не выбрана. ', 'No point selected. ') + msg)
        self.status.setToolTip(self.status.text())
        self.status.show()
        return True

    def failed(self,error):
        if self.editing and self.session.root is None:
            self.editing = False
            self.actionsText()
        try:
            msg = type('')(error)
        except Exception:
            msg = ''
        self.status.setText(msg[:240] or self.langText('Проверьте параметры.','Check settings.'))
        self.status.setToolTip(msg)
        self.status.show()

    def preview(self):
        if self.busy:
            return
        self.timer.stop()
        self.busy = True
        try:
            if self.authorPlaced:
                self.renderAuthor()
                return True
            if self.fixedMode():
                if self.editing:
                    raise ValueError(self.langText('Завершите редактирование перед вставкой готовой модели.',
                                                   'Finish editing before placing a ready model.'))
                return self.fixedPreview(normalize(self.sku.text()))
            s = self.settings()
            points = self.calculate(s)
            if self.quoteHead.isChecked():
                current = dict(s,count=sum(p[0]!=0 for p in points))
                self.draft.setPlainText(quoteVD(current,self.ru)['text'])
                for b in self.channels:
                    b.setEnabled(True)
            if self.editing:
                self.session.write(s,points,self.ru)
            self.report(points)
            self.status.setToolTip('')
            return True
        except Exception as exc:
            self.draft.clear()
            for b in self.channels:
                b.setEnabled(False)
            self.failed(exc)
            return False
        finally:
            self.busy = False

    def secondaryAction(self):
        if self.busy or self.authorPlaced:
            return
        self.busy = True
        self.timer.stop()
        try:
            if self.editing:
                saved = self.session.original
                self.session.cancel(self.calculate,self.ru)
                self.editing = False
                if saved is not None:
                    self.restore(saved)
            else:
                s = self.session.selected(self.ru)
                try:
                    self.calculate(s)
                    self.restore(s)
                    self.editing = True
                except Exception:
                    self.session.finish()
                    raise
            self.actionsText()
        except Exception as exc:
            self.failed(exc)
            return
        finally:
            self.busy = False
        self.preview()

    def pick(self):
        if self.busy:
            return
        if self.authorPlaced:
            self.authorResult(None)
            return
        if not self.resolve():
            self.sku.setFocus()
            self.sku.selectAll()
            self.sku.setToolTip(self.langText('Начните вводить артикул для поиска.','Start typing an article code to search.'))
            self.preview()
            return
        if not self.preview():
            return
        if self.fixedMode():
            self.insertReady(normalize(self.sku.text()))
            return
        if self.editing:
            # Keep the committed composition ready for Edit selected.
            try:
                self.session.rt.select(self.session.root)
            except Exception:
                pass
            self.session.finish()
            self.editing = False
            self.actionsText()
            self.preview()
            return
        self.busy = True
        self.place.setEnabled(False)
        try:
            s = self.settings()
            points = self.calculate(s)
            self.hide()
            if self.session.write(s,points,self.ru):
                self.editing = True
                self.actionsText()
                self.report(points)
            else:
                self.pointFeedback()
        except Exception as exc:
            self.failed(exc)
        finally:
            self.busy = False
            self.place.setEnabled(True)
            self.show()
            self.raise_()
            self.activateWindow()
