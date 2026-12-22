# PyInstaller spec - dist/DVSynq.app (run on a Mac: tools/build_mac.sh does this plus signing and the DMG)
from PyInstaller.utils.hooks import collect_data_files, collect_dynamic_libs, collect_submodules
import os
import re

VERSION = re.search(r'__version__ = "([^"]+)"', open("dvsynq/__init__.py", encoding="utf-8").read()).group(1)

datas = [("dvsynq/static", "dvsynq/static"), ("dvsynq/kb", "dvsynq/kb")]
datas += collect_data_files("webview")
datas += collect_data_files("rapidocr_onnxruntime") + collect_data_files("pypdfium2_raw") + collect_data_files("pypdfium2")
binaries = collect_dynamic_libs("onnxruntime") + collect_dynamic_libs("pypdfium2_raw")
hidden = collect_submodules("paramiko") + collect_submodules("rapidocr_onnxruntime") + [
    "webview.platforms.cocoa", "webview.menu", "Security", "WebKit", "AppKit", "Foundation", "UniformTypeIdentifiers", "PyObjCTools.AppHelper",
    "serial.tools.list_ports", "serial.tools.list_ports_osx", "yaml", "sqlite3", "psutil", "aiohttp", "PIL.ImageGrab", "pypdf",
    "onnxruntime", "cv2", "pyclipper", "shapely", "pypdfium2", "pypdfium2_raw", "dvsynq.cli", "dvsynq.testing", "dvsynq.ocr", "dvsynq.mac",
]

a = Analysis(["DVSynq.py"], pathex=["."], datas=datas, binaries=binaries, hiddenimports=hidden,
             excludes=["tkinter", "matplotlib", "PyQt5", "PySide6", "IPython", "pandas", "scipy"], noarchive=False)
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, [], exclude_binaries=True, name="DVSynq", console=False, upx=False, argv_emulation=False,
          codesign_identity=os.environ.get("CODESIGN_IDENTITY") or None, entitlements_file="installer/mac/entitlements.plist")
coll = COLLECT(exe, a.binaries, a.datas, name="DVSynq", upx=False)
app = BUNDLE(coll, name="DVSynq.app", icon="assets/DVSynq.icns", bundle_identifier="com.dheer629.dvsynq", version=VERSION, info_plist={
    "CFBundleName": "DVSynq", "CFBundleDisplayName": "DVSynq AI", "CFBundleShortVersionString": VERSION, "CFBundleVersion": VERSION,
    "LSMinimumSystemVersion": os.environ.get("MACOS_MIN", "14.0"), "LSApplicationCategoryType": "public.app-category.developer-tools",
    "NSHighResolutionCapable": True, "NSSupportsAutomaticGraphicsSwitching": True, "NSAppSleepDisabled": True,
    "NSHumanReadableCopyright": "Dheeraj Vishwakarma",
    "NSAppTransportSecurity": {"NSAllowsLocalNetworking": True},          # the window loads http://127.0.0.1
    "NSLocalNetworkUsageDescription": "DVSynq connects to SSH, Telnet and other hosts on your local network.",
    "NSDesktopFolderUsageDescription": "DVSynq Transfer copies files to and from your Desktop.",
    "NSDocumentsFolderUsageDescription": "DVSynq Transfer copies files to and from your Documents.",
    "NSDownloadsFolderUsageDescription": "DVSynq saves downloads and exports here.",
    "NSRemovableVolumesUsageDescription": "DVSynq Transfer copies files to and from external drives.",
    "NSNetworkVolumesUsageDescription": "DVSynq Transfer copies files to and from network drives.",
})
