"""Host entry. No sys.path changes, .pyc files, or callbacks to the user scene on open."""
def _vg3d_launch():
    import os, sys, types
    from pymxs import runtime as rt
    # Never load a second Qt major into the host process.
    try:
        qt6 = int(rt.maxVersion()[0]) >= 27000
    except (AttributeError, TypeError, IndexError, RuntimeError):
        qt6 = 'PySide6' in sys.modules
    if qt6:
        import shiboken6 as shiboken
    else:
        import shiboken2 as shiboken
    try:
        import qtmax
        parent = qtmax.GetQMaxMainWindow()
    except (ImportError, AttributeError):
        if qt6 or sys.version_info[0] >= 3:
            if qt6:
                from PySide6.QtWidgets import QWidget
            else:
                from PySide2.QtWidgets import QWidget
            parent = QWidget.find(int(rt.windows.getMAXHWND()))
        else:
            import MaxPlus
            parent = MaxPlus.GetQMaxMainWindow()
    if parent is None:
        raise RuntimeError('Missing Max main window')
    key = 'Vargov3D_Dialog'
    prev = getattr(sys.modules.get(key), 'window', None)
    if (prev is not None and shiboken.isValid(prev) and
            (prev.busy or getattr(prev, 'editing', False)) and
            getattr(rt, 'Vargov3D_UpdateActive', False)):
        # Never confirm an install by reusing a window running the old code.
        raise RuntimeError('Finish placement or editing and close Vargov 3D before updating.')
    if prev is not None and shiboken.isValid(prev) and prev.busy:
        # The native picker runs a nested event loop. Keep its pending dialog,
        # Qt callbacks, prepared data and native placement instance intact.
        rt.Vargov3D_LaunchOK = True
        if not prev.isVisible():
            try:
                rt.displayTempPrompt(prev.langText(
                    u'\u0423\u043a\u0430\u0436\u0438\u0442\u0435 \u0442\u043e\u0447\u043a\u0443 \u0432\u043e \u0432\u044c\u044e\u043f\u043e\u0440\u0442\u0435 \u0438\u043b\u0438 \u043d\u0430\u0436\u043c\u0438\u0442\u0435 Esc \u0434\u043b\u044f \u043e\u0442\u043c\u0435\u043d\u044b.',
                    u'Pick a point in the viewport or press Esc to cancel.'), 5000)
            except (AttributeError, TypeError, RuntimeError):
                pass
        return
    if prev is not None and shiboken.isValid(prev) and getattr(prev,'editing',False):
        prev.showNormal()
        prev.raise_()
        prev.activateWindow()
        rt.Vargov3D_LaunchOK = True
        return
    rt.VG3DLoadCore()
    module = types.ModuleType(key)
    # In Python 2, replacing a module clears its dictionary synchronously.
    # Previous widgets still receive Qt events up to DeferredDelete. Keep their
    # function globals in an ordinary dictionary owned by their methods.
    scope = {'__name__': key, '_vg_qt6': qt6}
    folder = rt.VG3DAppDir
    if isinstance(folder, bytes):
        folder = folder.decode(sys.getfilesystemencoding())
    for name in ('VargovCloud.py', 'VargovQuote.py', 'VargovSession.py', 'VargovDialog.py'):
        with open(os.path.join(folder, name), 'rb') as src:
            code = compile(src.read(), name, 'exec', 0, True)
        eval(code, scope)
    window = scope['Dialog'](folder, scope['Session'](rt), parent)
    if prev is not None and shiboken.isValid(prev):
        window.move(prev.pos())
        prev.close()
    module.window = window
    sys.modules[key] = module
    window.show()
    window.raise_()
    window.activateWindow()
    rt.Vargov3D_LaunchOK = True

_vg3d_launch()
