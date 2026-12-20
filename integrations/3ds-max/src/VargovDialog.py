# -*- coding: utf-8 -*-
"""Modeless Vargov 3D dialog. Shared module with VargovCloud in Max."""
from __future__ import division, unicode_literals
import os
import io
import json
import re
from PySide2 import QtCore as C, QtGui as G, QtWidgets as W
from PySide2 import QtSvg

STYLE = """
QDialog#Vargov3D {background-color:#0c0c0e;}
QDialog#Vargov3D QWidget {font-family:"Montserrat VD";font-size:13px;color:#f2efe9;}
QDialog#Vargov3D QLabel {background:transparent;border:none;}
QDialog#Vargov3D QLabel#section {font-size:13px;color:#D28200;font-weight:400;}
QDialog#Vargov3D QLabel#dimension {font-size:12px;color:#a6a19a;}
QDialog#Vargov3D QLineEdit#sku, QDialog#Vargov3D QSpinBox {
  background:#131316;border:1px solid #303032;padding:1px 14px;
  font-size:14px;border-radius:14px;selection-background-color:#D28200;selection-color:#0c0c0e;}
QDialog#Vargov3D QSpinBox QLineEdit {border:none;background:transparent;font-size:14px;selection-background-color:#D28200;selection-color:#0c0c0e;}
QDialog#Vargov3D QLineEdit#sku:hover, QDialog#Vargov3D QSpinBox:hover {border-color:#555458;}
QDialog#Vargov3D QLineEdit#sku:focus, QDialog#Vargov3D QSpinBox:focus {border-color:#D28200;}
QDialog#Vargov3D QToolButton {background:#131316;border:1px solid #29292a;border-radius:15px;color:#a6a19a;font-size:@caption;padding:1px;}
QDialog#Vargov3D QToolButton:hover, QDialog#Vargov3D QToolButton:focus {background:#1a1a1f;border-color:#59585a;color:#f2efe9;}
QDialog#Vargov3D QToolButton:checked {background:#201b14;border:1px solid #D28200;color:#f2efe9;}
QDialog#Vargov3D QPushButton#language {font-size:12px;background:transparent;color:#a6a19a;border:none;}
QDialog#Vargov3D QPushButton#language:hover, QDialog#Vargov3D QPushButton#language:focus {color:#D28200;}
QDialog#Vargov3D QPushButton#place {font-size:13px;font-weight:600;background:#D28200;color:#0c0c0e;border:1px solid #D28200;border-radius:22px;}
QDialog#Vargov3D QPushButton#place:hover, QDialog#Vargov3D QPushButton#place:focus {border-color:#f2efe9;}
QDialog#Vargov3D QPushButton#place:pressed {border:2px solid #0c0c0e;}
QDialog#Vargov3D QScrollArea, QDialog#Vargov3D QWidget#contents {background:transparent;border:0px;}
QDialog#Vargov3D QScrollBar:vertical {background:#131316;width:6px;margin:0;}
QDialog#Vargov3D QScrollBar::handle:vertical {background:#555458;border-radius:3px;min-height:24px;}
QDialog#Vargov3D QScrollBar::add-line:vertical, QDialog#Vargov3D QScrollBar::sub-line:vertical {height:0px;}
QDialog#Vargov3D QScrollBar::add-page:vertical, QDialog#Vargov3D QScrollBar::sub-page:vertical {background:transparent;}
QDialog#Vargov3D QFrame#divider {background:#222224;max-height:1px;}
"""
SUGGESTIONS = "QListView {font-family:'Montserrat VD'; font-size:13px;background:#131316;color:#f2efe9;border:1px solid #303032;outline:0px;padding:4px;selection-background-color:#201b14;selection-color:#D28200;} QListView::item {padding:6px 10px;}"
BASE = 638
SIZE_KEY = 'vargov3D_client_size_v1'

def openingSize(area, previous=None):
    # Qt gives us logical pixels. Windows display scaling is applied by Qt.
    width = max(BASE, area.width()-40)
    height = max(400, area.height()-80)
    if isinstance(previous, C.QSize) and previous.isValid():
        return C.QSize(min(previous.width(),width), min(previous.height(),height))
    side = max(BASE, min(1020, int(area.width()*0.47), height))
    return C.QSize(side, min(side,height))

def scaledStyle(css, scale):
    def sub(match):
        value = int(match.group(1))
        return '%dpx' % (round(value*scale) if value>1 else value)
    # Retain the compact 6 px caption at the original window size. Give
    # captions a little more of the free space as each tile grows.
    caption = min(9*scale, 6+14*(scale-1))
    return re.sub(r'(\d+)px',sub,css).replace('@caption','%dpx' % round(caption))

def loadFonts(folder):
    # Private to this process. Never change the Max application font.
    app = W.QApplication.instance()
    prop = 'vargov3D_montserrat_v1'
    if app.property(prop):
        return
    ids = []
    try:
        for name in ('Light','Regular','SemiBold'):
            path = os.path.join(folder,'fonts','Montserrat-'+name+'.ttf')
            with open(path,'rb') as src:
                handle = G.QFontDatabase.addApplicationFontFromData(C.QByteArray(src.read()))
            if handle < 0:
                raise RuntimeError('Montserrat '+name)
            ids.append(handle)
        app.setProperty(prop,True)
    except Exception:
        for handle in ids:
            G.QFontDatabase.removeApplicationFont(handle)
        raise

def spaced(widget, pixels):
    font = widget.font()
    font.setLetterSpacing(G.QFont.AbsoluteSpacing, pixels)
    widget.setFont(font)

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

    def paintEvent(self, event):
        opts = W.QStyleOptionToolButton()
        self.initStyleOption(opts)
        opts.text = ''
        opts.icon = G.QIcon()
        painter = W.QStylePainter(self)
        painter.drawComplexControl(W.QStyle.CC_ToolButton,opts)
        painter.setRenderHint(G.QPainter.SmoothPixmapTransform)
        scale = self.height()/74.0
        imageBox = C.QRectF((self.width()-62*scale)/2,3*scale,62*scale,44*scale)
        painter.drawPixmap(imageBox,self.picture,C.QRectF(self.picture.rect()))
        bright = self.isChecked() or self.underMouse() or self.hasFocus()
        painter.setPen(G.QColor('#f2efe9' if bright else '#a6a19a'))
        painter.drawText(C.QRect(0,int(47*scale),self.width(),int(21*scale)),C.Qt.AlignCenter,self.text())
        painter.end()

def normalize(text):
    t = text.strip().upper()
    if t.startswith('LC'):
        t = t[2:]
    if 1 <= len(t) <= 4 and all(c in '0123456789' for c in t):
        return 'LC' + t.zfill(4)
    return ''

def label(style=''):
    obj = W.QLabel()
    obj.setObjectName(style)
    return obj

class Dialog(W.QDialog):
    def __init__(self, folder, insert, parent=None):
        W.QDialog.__init__(self, parent)
        self.setObjectName('Vargov3D')
        self.setWindowTitle('Vargov®Design  |  3D')
        self.setWindowFlags(C.Qt.Dialog | C.Qt.WindowTitleHint | C.Qt.WindowCloseButtonHint)
        self.setAttribute(C.Qt.WA_DeleteOnClose)
        loadFonts(folder)
        self.scaleFactor = None
        self.folder = folder
        self.insert = insert
        self.ru, self.busy = True, False
        with io.open(os.path.join(folder,'catalog.json'), encoding='utf-8') as src:
            self.data = json.load(src)
        self.articles = {a['sku']:a for a in self.data['articles']}
        self.forms = self.data['forms']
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
        line = W.QFrame()
        line.setObjectName('divider')
        line.setFixedHeight(1)
        box.addWidget(line)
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
        hints = W.QCompleter(sorted(self.articles), self)
        hints.setCaseSensitivity(C.Qt.CaseInsensitive)
        hints.setFilterMode(C.Qt.MatchContains)
        hints.setCompletionMode(W.QCompleter.PopupCompletion)
        self.sku.setCompleter(hints)
        self.sku.textChanged.connect(self.typed)
        self.sku.editingFinished.connect(self.resolve)
        self.sku.returnPressed.connect(self.resolve)
        skuRow.addWidget(self.sku, 1)
        stack.addLayout(skuRow)
        self.dimTitle = label('section')
        stack.addSpacing(3)
        stack.addWidget(self.dimTitle)
        grid = W.QGridLayout()
        self.dimLabels = []
        self.spins = []
        for i,limit in enumerate((15000,15000,20000,20000)):
            row, col = divmod(i,2)
            cap = label('dimension')
            value = W.QSpinBox()
            value.setButtonSymbols(W.QAbstractSpinBox.NoButtons)
            value.setRange(0,limit)
            value.setSingleStep(10)
            value.setKeyboardTracking(False)
            value.setAccelerated(True)
            value.installEventFilter(self)
            value.lineEdit().installEventFilter(self)
            cap.setBuddy(value)
            self.dimLabels.append(cap)
            self.spins.append(value)
            grid.addWidget(cap,2*row,col)
            grid.addWidget(value,2*row+1,col)
            grid.setColumnStretch(col,1)
        stack.addLayout(grid)
        self.title = label('section')
        stack.addSpacing(4)
        stack.addWidget(self.title)
        tiles = W.QGridLayout()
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
            tiles.addWidget(button,i//7,i%7)
            tiles.setColumnStretch(i%7,1)
        stack.addLayout(tiles)
        stack.addSpacing(4)
        stack.addStretch(1)
        self.scroll.setWidget(content)
        box.addWidget(self.scroll,1)
        self.place = W.QPushButton()
        self.place.setObjectName('place')
        self.place.setCursor(C.Qt.PointingHandCursor)
        self.place.setAutoDefault(False)
        self.place.clicked.connect(self.pick)
        box.addWidget(self.place)
        self.sku.setText(self.data['articles'][0]['sku'])
        self.translate()
        self.stack, self.skuRow, self.grid, self.tiles = stack, skuRow, grid, tiles
        self.grip = W.QSizeGrip(self)
        self.setMinimumSize(BASE,400)
        screen = W.QApplication.desktop().availableGeometry(parent or self)
        self.resize(openingSize(screen, W.QApplication.instance().property(SIZE_KEY)))
        self.applyScale()
        self.ensurePolished()
        self.sku.setFocus()
        self.sku.selectAll()

    def resizeEvent(self, event):
        W.QDialog.resizeEvent(self,event)
        if hasattr(self,'grip'):
            self.applyScale()

    def done(self, result):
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
        # Qt 5.12 can retain the initial stylesheet on the scroll viewport.
        self.scroll.widget().setStyleSheet(style)
        self.sku.completer().popup().setStyleSheet(scaledStyle(SUGGESTIONS,factor))
        self.layout().setContentsMargins(px(22),px(14),px(22),px(20))
        self.layout().setSpacing(px(12))
        self.brand.setFixedSize(px(206),px(26))
        self.lang.setFixedSize(px(38),px(32))
        spaced(self.lang,2.2*factor)
        self.stack.setSpacing(px(10))
        self.skuRow.setSpacing(px(15))
        self.grid.setHorizontalSpacing(px(14))
        self.grid.setVerticalSpacing(px(6))
        self.tiles.setSpacing(px(7))
        for title in (self.skuLabel,self.dimTitle,self.title):
            spaced(title,1.9*factor)
        for field in [self.sku]+self.spins:
            field.setFixedHeight(px(36))
        for button in self.buttons:
            button.setFixedHeight(px(74))
        # Qt 5 draws square corners if the rounded radius exceeds half the height.
        self.place.setFixedHeight(2*px(22))
        spaced(self.place,1.4*factor)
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

    def translate(self):
        self.lang.setText(self.langText('EN','RU'))
        self.skuLabel.setText(self.langText('АРТИКУЛ','ARTICLE'))
        self.sku.setAccessibleName(self.skuLabel.text())
        self.dimTitle.setText(self.langText('РАЗМЕРЫ, ММ','DIMENSIONS, MM'))
        for i,text in enumerate(self.langText(
            ['Длина','Ширина','Высота облака элементов','От потолка до верхнего элемента'],
            ['Length','Width','Element cloud height','Ceiling to topmost element'])):
            self.dimLabels[i].setText(text)
            self.spins[i].setAccessibleName(text)
        self.title.setText(self.langText('ФОРМА КОМПОЗИЦИИ','COMPOSITION SHAPE'))
        for b, f in zip(self.buttons, self.forms):
            name = f['name'][0 if self.ru else 1]
            b.setText(name.split(' / ')[0])
            b.setToolTip(name)
            b.setAccessibleName(name)
        self.choose(self.shape)
        self.place.setText(self.langText('ВЫБРАТЬ ТОЧКУ НА ПОТОЛКЕ','PICK A POINT ON THE CEILING'))

    def choose(self, idx):
        self.shape = idx
        self.buttons[idx].setChecked(True)

    def typed(self, text):
        sku = normalize(text)
        if sku in self.articles and sku != self.current:
            self.current = sku
            a = self.articles[sku]
            for b,v in zip(self.spins,a['dims']):
                b.setValue(v)
            self.choose(next(i for i,f in enumerate(self.forms) if f['key']==a['shape']))
        self.sku.setToolTip('')

    def resolve(self):
        sku = normalize(self.sku.text())
        if sku not in self.articles:
            return False
        if self.sku.text()!=sku:
            self.sku.setText(sku)
        return True

    def pick(self):
        if self.busy:
            return
        if not self.resolve():
            self.sku.setFocus()
            self.sku.selectAll()
            tips = self.langText('Доступные артикулы','Available articles')+'\n'+', '.join(sorted(self.articles))
            self.sku.setToolTip(tips)
            if self.isVisible():
                W.QToolTip.showText(self.sku.mapToGlobal(self.sku.rect().bottomLeft()),tips,self.sku)
            return
        self.busy = True
        self.place.setEnabled(False)
        error = None
        try:
            for s in self.spins:
                s.interpretText()
            dims = [v.value() for v in self.spins]
            points = plan(self.folder,self.articles[self.current],self.forms[self.shape],dims,self.ru)
            self.hide()
            self.insert(self.current,dims,self.ru,points)
        except Exception as exc:
            error = exc
        finally:
            self.busy = False
            self.place.setEnabled(True)
            self.show()
            self.raise_()
            self.activateWindow()
        if error is not None:
            try:
                msg = type('')(error)
            except Exception:
                msg = self.langText('Проверьте параметры и точку на потолке.','Check the settings and the ceiling point.')
            W.QMessageBox.warning(self,'Vargov 3D',msg)
