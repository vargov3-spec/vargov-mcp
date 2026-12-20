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
    module = types.ModuleType(key)
    # In Python 2, replacing a module clears its dictionary synchronously.
    # Previous widgets still receive Qt events up to DeferredDelete. Keep their
    # function globals in an ordinary dictionary owned by their methods.
    scope = {'__name__': key}
    folder = rt.VG3DAppDir
    if isinstance(folder, bytes):
        folder = folder.decode(sys.getfilesystemencoding())
    for name in ('VargovCloud.py', 'VargovDialog.py'):
        with open(os.path.join(folder, name), 'rb') as src:
            code = compile(src.read(), name, 'exec', 0, True)
        eval(code, scope)
    def insert(sku, dims, ru, placements):
        try:
            if not rt.VG3DStart(sku, dims[0], dims[1], dims[2], dims[3], ru):
                raise RuntimeError('Cannot read model geometry.')
            for idx, x, y, z in placements:
                if not rt.VG3DPush(idx, float(x), float(y), float(z)):
                    raise RuntimeError('Invalid attachment.')
            return rt.VG3DCommit()
        finally:
            rt.VG3DClear()
    window = scope['Dialog'](folder, insert, parent)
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
