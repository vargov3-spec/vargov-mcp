"""Host entry. No sys.path changes, .pyc files, or callbacks to the user scene on open."""
def _vg3d_launch():
    import os, sys, types
    from pymxs import runtime as rt
    import shiboken2
    try:
        import qtmax
        parent = qtmax.GetQMaxMainWindow()
    except (ImportError, AttributeError):
        import MaxPlus
        parent = MaxPlus.GetQMaxMainWindow()
    if parent is None:
        raise RuntimeError('Missing Max main window')
    key = 'Vargov3D_Dialog'
    prev = getattr(sys.modules.get(key), 'window', None)
    if prev is not None and shiboken2.isValid(prev) and prev.busy:
        raise RuntimeError('Finish picking the ceiling point first.')
    if prev is not None and shiboken2.isValid(prev) and getattr(prev,'editing',False):
        prev.showNormal()
        prev.raise_()
        prev.activateWindow()
        rt.Vargov3D_LaunchOK = True
        return
    module = types.ModuleType(key)
    # In Python 2, replacing a module clears its dictionary synchronously.
    # Previous widgets still receive Qt events up to DeferredDelete. Keep their
    # function globals in an ordinary dictionary owned by their methods.
    scope = {'__name__': key}
    folder = rt.VG3DAppDir
    if isinstance(folder, bytes):
        folder = folder.decode(sys.getfilesystemencoding())
    for name in ('VargovCloud.py', 'VargovSession.py', 'VargovDialog.py'):
        with open(os.path.join(folder, name), 'rb') as src:
            code = compile(src.read(), name, 'exec', 0, True)
        eval(code, scope)
    window = scope['Dialog'](folder, scope['Session'](rt), parent)
    if prev is not None and shiboken2.isValid(prev):
        window.move(prev.pos())
        prev.close()
    module.window = window
    sys.modules[key] = module
    window.show()
    window.raise_()
    window.activateWindow()
    rt.Vargov3D_LaunchOK = True

_vg3d_launch()
