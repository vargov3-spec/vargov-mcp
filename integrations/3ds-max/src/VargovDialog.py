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
QDialog#Vargov3D {background:#101012;}
QDialog#Vargov3D QWidget {font-family:"Montserrat VD";font-size:13px;color:#F0EFEC;}
QDialog#Vargov3D QLabel {background:transparent;border:0px;}
QDialog#Vargov3D QLabel#section {font-size:11px;color:#c5c4c2;font-weight:600;}
QDialog#Vargov3D QLabel#dimension, QDialog#Vargov3D QLabel#status {font-size:12px;color:#b7b7ba;}
QDialog#Vargov3D QPushButton {font-size:12px;background:transparent;color:#d0cfd1;border:0px;padding:0px 5px;}
QDialog#Vargov3D QPushButton#option {border-bottom:2px solid #303033;}
QDialog#Vargov3D QPushButton#option:checked {background:#1b1916;color:#faf8f4;border-bottom:2px solid #D28200;}
QDialog#Vargov3D QPushButton#option:hover, QDialog#Vargov3D QPushButton#option:focus {background:#262629;color:#ffffff;}
QDialog#Vargov3D QPushButton#option:disabled {color:#77777a;}
QDialog#Vargov3D QLineEdit#sku, QDialog#Vargov3D QSpinBox {
  background:#1b1b1e;border:1px solid #29292d;padding:0px 11px;
  font-size:14px;border-radius:3px;selection-background-color:#D28200;selection-color:#101012;}
QDialog#Vargov3D QSpinBox QLineEdit {border:none;background:transparent;font-size:14px;selection-background-color:#D28200;selection-color:#101012;}
QDialog#Vargov3D QLineEdit#sku:hover, QDialog#Vargov3D QSpinBox:hover {border-color:#555458;}
QDialog#Vargov3D QLineEdit#sku:focus, QDialog#Vargov3D QSpinBox:focus {border-color:#D28200;}
QDialog#Vargov3D QToolButton {background:transparent;border:1px solid transparent;font-size:@caption;padding:0px;}
QDialog#Vargov3D QToolButton:hover, QDialog#Vargov3D QToolButton:focus {background:#1d1d20;border-color:#39393d;}
QDialog#Vargov3D QToolButton:checked {background:#211c15;border:1px solid #D28200;}
QDialog#Vargov3D QPushButton#language {font-size:12px;color:#c2c2c5;}
QDialog#Vargov3D QPushButton#language:hover, QDialog#Vargov3D QPushButton#language:focus,
QDialog#Vargov3D QPushButton#shuffle:hover, QDialog#Vargov3D QPushButton#shuffle:focus {color:#D28200;}
QDialog#Vargov3D QPushButton#secondary {font-size:13px;border:1px solid #404044;border-radius:3px;}
QDialog#Vargov3D QPushButton#secondary:hover, QDialog#Vargov3D QPushButton#secondary:focus {background:#212124;border-color:#77777A;}
QDialog#Vargov3D QPushButton#place {font-size:13px;font-weight:600;background:#D28200;color:#0c0c0e;border:1px solid #D28200;border-radius:3px;}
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
SIZE_KEY = 'vargov3D_client_size_v2'

def openingSize(area, previous=None):
    # Qt gives us logical pixels. Windows display scaling is applied by Qt.
    width = max(BASE, area.width()-40)
    height = max(400, area.height()-80)
    if isinstance(previous, C.QSize) and previous.isValid():
        return C.QSize(min(previous.width(),width), min(previous.height(),height))
    side = max(BASE, min(1020, int(area.width()*0.47), height))
    return C.QSize(side, min(int(side*1.075),height))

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
        # Tint only the unselected state. The original artwork retains its
        # transparent wireframe and brass highlights on hover and selection.
        self.muted = image.copy()
        brush = G.QPainter(self.muted)
        brush.setCompositionMode(G.QPainter.CompositionMode_SourceIn)
        brush.fillRect(self.muted.rect(), G.QColor('#c4c4c6'))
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
        painter.setPen(G.QColor('#f2efe9' if bright else '#bbbabe'))
        painter.drawText(C.QRect(0,int(47*scale),self.width(),int(21*scale)),C.Qt.AlignCenter,self.text())
        painter.end()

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
        loadFonts(folder)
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
        skuRow.insertWidget(0,self.dimTitle,1)
        skuRow.setStretch(2,0)
        grid = W.QGridLayout()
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
            value.setKeyboardTracking(True)
            value.valueChanged.connect(self.changed)
            value.lineEdit().textEdited.connect(self.changed)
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
        self.sizeLabel = label('section')
        self.sizeRow = W.QGridLayout()
        self.sizeRow.addWidget(self.sizeLabel,0,0)
        self.sizes = []
        for i in range(max(len(set(a['sizes'])) for a in self.articles.values())):
            btn = self.option(self.toggleSize, True)
            self.sizeRow.addWidget(btn,i//3,1+i%3)
            self.sizes.append(btn)
        stack.addLayout(self.sizeRow)
        row = W.QHBoxLayout()
        self.densityRow = row
        self.densityLabel = label('section')
        row.addWidget(self.densityLabel)
        self.modes = ('airy','medium','dense','custom')
        self.densities = []
        self.densityGroup = W.QButtonGroup(self)
        for i in range(4):
            btn = self.option(self.modeChanged, True)
            self.densityGroup.addButton(btn,i)
            self.densities.append(btn)
            row.addWidget(btn,1)
        self.densities[1].setChecked(True)
        self.count = W.QSpinBox()
        self.count.setButtonSymbols(W.QAbstractSpinBox.NoButtons)
        self.count.setRange(2,144)
        self.count.setValue(20)
        self.count.setEnabled(False)
        self.count.installEventFilter(self)
        self.count.lineEdit().installEventFilter(self)
        self.count.valueChanged.connect(self.changed)
        self.count.lineEdit().textEdited.connect(self.changed)
        self.count.setAlignment(C.Qt.AlignCenter)
        row.addWidget(self.count)
        stack.addLayout(row)
        self.title = label('section')
        stack.addSpacing(4)
        shapeLine = W.QHBoxLayout()
        shapeLine.addWidget(self.title,1)
        self.shuffle = self.option(self.vary)
        self.shuffle.setObjectName('shuffle')
        shapeLine.addWidget(self.shuffle)
        stack.addLayout(shapeLine)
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
        self.status = label('status')
        self.status.setWordWrap(True)
        self.status.setVisible(False)
        self.status.setTextFormat(C.Qt.PlainText)
        box.addWidget(self.status)
        self.catalogue = self.option(self.openCatalogue)
        self.catalogue.hide()
        box.addWidget(self.catalogue)
        actions = W.QHBoxLayout()
        self.secondary = self.option(self.secondaryAction)
        self.secondary.setObjectName('secondary')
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
        self.stack, self.skuRow, self.grid, self.tiles = stack, skuRow, grid, tiles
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
        # Qt 5.12 can retain the initial stylesheet on the scroll viewport.
        self.scroll.widget().setStyleSheet(style)
        self.sku.completer().popup().setStyleSheet(scaledStyle(SUGGESTIONS,factor))
        self.layout().setContentsMargins(px(22),px(13),px(22),px(20))
        self.layout().setSpacing(px(11))
        self.brand.setFixedSize(px(175),px(22))
        self.lang.setFixedSize(px(38),px(30))
        spaced(self.lang,1.1*factor)
        self.stack.setSpacing(px(12))
        self.skuRow.setSpacing(px(12))
        self.sku.setFixedWidth(px(118))
        self.grid.setHorizontalSpacing(px(16))
        self.grid.setVerticalSpacing(px(6))
        self.tiles.setSpacing(px(3))
        self.count.setFixedWidth(px(60))
        self.sizeRow.setSpacing(px(5))
        self.densityRow.setSpacing(px(5))
        for b in self.options+[self.count]:
            b.setFixedHeight(px(32))
        for title in (self.skuLabel,self.dimTitle,self.title,self.sizeLabel,self.densityLabel):
            spaced(title,1.0*factor)
        for t in (self.sizeLabel, self.densityLabel):
            t.setFixedWidth(px(152))
        for field in [self.sku]+self.spins:
            field.setFixedHeight(px(32))
        for button in self.buttons:
            button.setFixedHeight(px(72))
        self.secondary.setFixedHeight(px(40))
        self.place.setFixedHeight(px(40))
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
        self.catalogue.setText(self.langText('Открыть в библиотеке 3D','Open in the 3D library'))
        self.lang.setText(self.langText('EN','RU'))
        self.skuLabel.setText(self.langText('АРТИКУЛ','ARTICLE'))
        self.sku.setAccessibleName(self.skuLabel.text())
        self.dimTitle.setText(self.langText('РАЗМЕРЫ, ММ','DIMENSIONS, MM'))
        for i,text in enumerate(self.langText(
            ['Длина','Ширина','Высота облака элементов','От потолка до верхнего элемента'],
            ['Length','Width','Element cloud height','Ceiling to topmost element'])):
            self.dimLabels[i].setText(text)
            self.dimLabels[i].setToolTip(self.langText(
                'Потяните влево или вправо. С Shift шаг 1 мм.',
                'Drag left or right. Hold Shift for 1 mm steps.'))
            self.spins[i].setAccessibleName(text)
        self.title.setText(self.langText('ФОРМА КОМПОЗИЦИИ','COMPOSITION SHAPE'))
        for b, f in zip(self.buttons, self.forms):
            name = f['name'][0 if self.ru else 1]
            b.setText(name.split(' / ')[0])
            b.setToolTip(name)
            b.setAccessibleName(name)
        self.sizeLabel.setText(self.langText('РАЗМЕР ЭЛЕМЕНТА','ELEMENT SIZE'))
        self.densityLabel.setText(self.langText('ПЛОТНОСТЬ','DENSITY'))
        self.count.setAccessibleName(self.langText('Количество позиций','Number of positions'))
        for b,text in zip(self.densities,self.langText(
                ['Легко','Средне','Плотно','Вручную'],['Airy','Medium','Dense','Custom'])):
            b.setText(text)
        self.shuffle.setText(self.langText('Ещё вариант','Another layout'))
        self.actionsText()
        self.changed()

    def actionsText(self):
        if self.editing:
            self.secondary.setText(self.langText('Отменить','Cancel'))
            self.place.setText(self.langText('Применить','Apply'))
        else:
            self.secondary.setText(self.langText('Изменить выбранную','Edit selected'))
            self.place.setText(self.langText('Выбрать точку на потолке','Pick a point on the ceiling'))

    def choose(self, idx):
        self.shape = idx
        self.buttons[idx].setChecked(True)
        self.changed()

    def typed(self, text):
        sku = normalize(text)
        self.catalogue.setVisible(bool(sku and sku not in self.articles and sku in self.data.get('library',[])))
        if sku in self.articles and sku != self.current:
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
            for col in range(1,4):
                self.sizeRow.setColumnStretch(col,int(col<=len(labels)))
            for b,v in zip(self.spins,a['dims']):
                b.setValue(v)
            self.choose(next(i for i,f in enumerate(self.forms) if f['key']==a['shape']))
        self.sku.setToolTip('')
        self.changed()

    def resolve(self):
        sku = normalize(self.sku.text())
        if sku not in self.articles:
            return False
        if self.sku.text()!=sku:
            self.sku.setText(sku)
        return True

    def openCatalogue(self):
        sku = normalize(self.sku.text())
        if sku and sku in self.data.get('library',[]):
            home = 'https://configurator.vargov.ru/3d/' if self.ru else 'https://vargov.design/3d/en.html'
            G.QDesktopServices.openUrl(C.QUrl(home+'#'+sku))

    def toggleSize(self,*args):
        if not any(b.isChecked() for b in self.sizes):
            self.sender().setChecked(True)
        self.changed()

    def modeChanged(self,*args):
        self.count.setEnabled(self.densities[3].isChecked())
        self.changed()

    def vary(self):
        self.seed = (self.seed+1)%1000000
        self.changed()

    def changed(self,*args):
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
                raise ValueError(self.langText('Для этого артикула доступен каталог без живой правки.',
                                               'This article is available in the library without live editing.'))
            raise ValueError(self.langText('Выберите доступный артикул.','Choose an available article.'))
        if not all(b.hasAcceptableInput() for b in self.spins+[self.count] if b.isEnabled()):
            raise ValueError(self.langText('Проверьте введённые значения.','Check the values entered.'))
        return dict(sku=sku, dims=[b.value() for b in self.spins], seed=self.seed,
                    sizes=[b.text() for b in self.sizes if b.isChecked()],
                    density=self.modes[self.densityGroup.checkedId()], count=self.count.value(),
                    shape=self.forms[self.shape]['key'])

    def calculate(self,s):
        form = next(f for f in self.forms if f['key']==s['shape'])
        return plan(self.folder,self.articles[s['sku']],form,s['dims'],self.ru,
                    s['sizes'],s['density'],s['count'],s['seed'])

    def restore(self,s):
        self.sku.setText(s['sku'])
        for field,v in zip(self.spins,s['dims']):
            field.setValue(v)
        for b in self.sizes:
            b.setChecked(b.text() in s['sizes'])
        self.densities[self.modes.index(s['density'])].setChecked(True)
        self.count.setValue(s['count'])
        self.modeChanged()
        self.seed = s['seed']
        self.choose(next(i for i,f in enumerate(self.forms) if f['key']==s['shape']))

    def report(self,points):
        n = len(points)
        if not self.count.isEnabled():
            self.count.setValue(n)
        self.count.setToolTip(self.langText('Количество подвесных модулей','Suspended module count'))
        messages = []
        if self.editing:
            messages.append(self.langText('Обновление во вьюпорте','Live in viewport'))
        if self.articles[self.current].get('finish')=='standard':
            messages.append(self.langText('Типовые материалы Corona','Standard Corona materials'))
        if self.current in ('LC0051','LC0156','LC0541','LC0544','LC0546'):
            messages.append(self.langText('Без дополнительных G4','Without extra G4 lamps'))
        self.status.setText('   ·   '.join(messages))
        self.status.setVisible(bool(messages))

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
            s = self.settings()
            points = self.calculate(s)
            if self.editing:
                self.session.write(s,points,self.ru)
            self.report(points)
            self.status.setToolTip('')
            return True
        except Exception as exc:
            self.failed(exc)
            return False
        finally:
            self.busy = False

    def secondaryAction(self):
        if self.busy:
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
        if not self.resolve():
            self.sku.setFocus()
            self.sku.selectAll()
            self.sku.setToolTip(self.langText('Начните вводить артикул для поиска.','Start typing an article code to search.'))
            self.preview()
            return
        if not self.preview():
            return
        if self.editing:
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
        except Exception as exc:
            self.failed(exc)
        finally:
            self.busy = False
            self.place.setEnabled(True)
            self.show()
            self.raise_()
            self.activateWindow()
