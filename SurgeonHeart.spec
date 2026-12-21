# -*- mode: python ; coding: utf-8 -*-
from PyInstaller.utils.hooks import collect_all

datas = [('C:\\Users\\lukas\\Desktop\\M\\Programming\\Py\\Szkoła\\surgeonHeart\\.vscode', '.vscode'), ('C:\\Users\\lukas\\Desktop\\M\\Programming\\Py\\Szkoła\\surgeonHeart\\assets', 'assets'), ('C:\\Users\\lukas\\Desktop\\M\\Programming\\Py\\Szkoła\\surgeonHeart\\core', 'core'), ('C:\\Users\\lukas\\Desktop\\M\\Programming\\Py\\Szkoła\\surgeonHeart\\data', 'data'), ('C:\\Users\\lukas\\Desktop\\M\\Programming\\Py\\Szkoła\\surgeonHeart\\gameplay', 'gameplay'), ('C:\\Users\\lukas\\Desktop\\M\\Programming\\Py\\Szkoła\\surgeonHeart\\saves', 'saves'), ('C:\\Users\\lukas\\Desktop\\M\\Programming\\Py\\Szkoła\\surgeonHeart\\scenes', 'scenes'), ('C:\\Users\\lukas\\Desktop\\M\\Programming\\Py\\Szkoła\\surgeonHeart\\systems', 'systems'), ('C:\\Users\\lukas\\Desktop\\M\\Programming\\Py\\Szkoła\\surgeonHeart\\ui', 'ui')]
binaries = []
hiddenimports = []
tmp_ret = collect_all('pygame')
datas += tmp_ret[0]; binaries += tmp_ret[1]; hiddenimports += tmp_ret[2]


a = Analysis(
    ['C:\\Users\\lukas\\Desktop\\M\\Programming\\Py\\Szkoła\\surgeonHeart\\main.py'],
    pathex=[],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='SurgeonHeart',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='SurgeonHeart',
)
