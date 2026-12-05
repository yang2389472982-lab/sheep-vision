# -*- mode: python ; coding: utf-8 -*-
from pathlib import Path
from PyInstaller.utils.hooks import collect_all
from PyInstaller.building.datastruct import Tree

ROOT = Path(SPECPATH).resolve()
datas = []
binaries = []
hiddenimports = []
for package in ("mitmproxy", "cryptography", "OpenSSL", "certifi", "urllib3"):
    d, b, h = collect_all(package)
    datas += d
    binaries += b
    hiddenimports += h

datas += [
    (str(ROOT / "capture_safe.py"), "."),
    (str(ROOT / "config.json"), "."),
    *Tree(str(ROOT / "core"), prefix="core"),
    *Tree(str(ROOT / "helper"), prefix="helper"),
]

a = Analysis(
    [str(ROOT / "launcher.py")],
    pathex=[str(ROOT)],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=["tkinter", "matplotlib", "numpy", "pandas"],
    noarchive=False,
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name="SheepCapture",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
