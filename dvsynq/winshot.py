"""A picture of DVSynq's own window (Windows and macOS). Only this process's window is captured, also when another window covers it."""
from __future__ import annotations

import io
import os
import sys

IS_WINDOWS = sys.platform.startswith("win")
IS_MAC = sys.platform == "darwin"


def _mac() -> bytes:
    """WebKit draws its own page into a picture. This needs no Screen Recording permission and works behind other windows."""
    import threading
    try:
        import AppKit
        import WebKit
        from PyObjCTools import AppHelper
    except ImportError as e:
        raise OSError(f"the window cannot be captured: {e}") from None
    app, got, done = AppKit.NSApplication.sharedApplication(), {}, threading.Event()
    if not app.isRunning():
        raise OSError("DVSynq runs in a browser window")

    def find(view):
        if isinstance(view, WebKit.WKWebView):
            return view
        return next((v for v in map(find, view.subviews()) if v is not None), None)

    def finish(image, error):
        try:
            if image is None:
                raise OSError(str(error.localizedDescription()) if error else "macOS returned no picture")
            rep = AppKit.NSBitmapImageRep.imageRepWithData_(image.TIFFRepresentation())
            got["png"] = bytes(rep.representationUsingType_properties_(AppKit.NSBitmapImageFileTypePNG, {}))
        except Exception as e:
            got["error"] = str(e)
        done.set()

    def start():
        try:
            views = [(w.frame().size.width * w.frame().size.height, i, find(w.contentView())) for i, w in enumerate(app.windows())
                     if w.isVisible() and not w.isMiniaturized() and w.contentView() is not None]
            views = [v for v in views if v[2] is not None]
            if not views:
                raise OSError("the DVSynq window is minimised or hidden")
            max(views)[2].takeSnapshotWithConfiguration_completionHandler_(None, finish)
        except Exception as e:
            got["error"] = str(e)
            done.set()
    AppHelper.callAfter(start)
    if not done.wait(15):
        raise OSError("macOS did not return a picture of the window in time")
    if "png" not in got:
        raise OSError(got.get("error") or "the picture of the window could not be read")
    return got["png"]


def own_window() -> int:
    """Handle of the largest visible top-level window of this process."""
    import ctypes
    from ctypes import wintypes
    u32, best = ctypes.windll.user32, [0, 0]
    proto = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

    def each(hwnd, _):
        pid, r = wintypes.DWORD(), wintypes.RECT()
        u32.GetWindowThreadProcessId(wintypes.HWND(hwnd), ctypes.byref(pid))
        if pid.value == os.getpid() and u32.IsWindowVisible(wintypes.HWND(hwnd)) and not u32.IsIconic(wintypes.HWND(hwnd)):
            u32.GetClientRect(wintypes.HWND(hwnd), ctypes.byref(r))
            if r.right * r.bottom > best[1]:
                best[:] = [hwnd, r.right * r.bottom]
        return True
    u32.EnumWindows(proto(each), 0)
    return best[0]


def capture() -> bytes:
    """PNG of the content of the DVSynq window."""
    if IS_MAC:
        return _mac()
    if not IS_WINDOWS:
        raise OSError("only the DVSynq window can be captured this way")
    import ctypes
    from ctypes import wintypes

    from PIL import Image
    hwnd = own_window()
    if not hwnd:
        raise OSError("DVSynq runs in a browser window, or its window is minimised")
    u32, g32 = ctypes.windll.user32, ctypes.windll.gdi32
    H, VP = wintypes.HANDLE, ctypes.c_void_p
    for f, args, res in ((u32.GetDC, [wintypes.HWND], H), (u32.ReleaseDC, [wintypes.HWND, H], ctypes.c_int), (u32.PrintWindow, [wintypes.HWND, H, wintypes.UINT], wintypes.BOOL),
                         (g32.CreateCompatibleDC, [H], H), (g32.CreateCompatibleBitmap, [H, ctypes.c_int, ctypes.c_int], H), (g32.SelectObject, [H, H], H),
                         (g32.DeleteObject, [H], wintypes.BOOL), (g32.DeleteDC, [H], wintypes.BOOL),
                         (g32.GetDIBits, [H, H, wintypes.UINT, wintypes.UINT, VP, VP, wintypes.UINT], ctypes.c_int)):
        f.argtypes, f.restype = args, res

    class Header(ctypes.Structure):
        _fields_ = [("size", wintypes.DWORD), ("w", wintypes.LONG), ("h", wintypes.LONG), ("planes", wintypes.WORD), ("bits", wintypes.WORD), ("comp", wintypes.DWORD),
                    ("img", wintypes.DWORD), ("xp", wintypes.LONG), ("yp", wintypes.LONG), ("used", wintypes.DWORD), ("imp", wintypes.DWORD)]
    r = wintypes.RECT()
    u32.GetClientRect(wintypes.HWND(hwnd), ctypes.byref(r))
    w, h = r.right, r.bottom
    dc = u32.GetDC(hwnd)
    mem = g32.CreateCompatibleDC(dc)
    bmp = g32.CreateCompatibleBitmap(dc, w, h)
    old = g32.SelectObject(mem, bmp)
    try:
        if not u32.PrintWindow(hwnd, mem, 1 | 2):          # PW_CLIENTONLY | PW_RENDERFULLCONTENT: also what WebView2 draws with the GPU
            raise OSError("Windows did not return a picture of the window")
        g32.SelectObject(mem, old)
        head, buf = Header(ctypes.sizeof(Header), w, -h, 1, 32, 0, 0, 0, 0, 0, 0), ctypes.create_string_buffer(w * h * 4)
        if g32.GetDIBits(mem, bmp, 0, h, buf, ctypes.byref(head), 0) != h:
            raise OSError("the picture of the window could not be read")
    finally:
        g32.DeleteObject(bmp)
        g32.DeleteDC(mem)
        u32.ReleaseDC(hwnd, dc)
    im = Image.frombuffer("RGB", (w, h), buf.raw, "raw", "BGRX", 0, 1)
    if im.getextrema() == ((0, 0), (0, 0), (0, 0)):
        raise OSError("the picture of the window is empty")
    out = io.BytesIO()
    im.save(out, "PNG")
    return out.getvalue()
