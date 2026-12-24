"""Runs the end-to-end suites as a Mac user would (imported first by ui_sweep.py, so every suite gets it).

On macOS the page opens in Playwright's WebKit, the engine family of the app's own WKWebView window, and the shortcuts
written as Control+X in the suites are pressed as their Mac equivalents. E2E_MAC_UI=1 gives the same key handling and
labels in Chrome on Linux, to develop the suites without a Mac.
"""
from __future__ import annotations

import os
import sys

DARWIN = sys.platform == "darwin"
MAC = DARWIN or os.environ.get("E2E_MAC_UI") == "1"
HOME = "/home/opsuser"

SPECIAL = {"Control+h": "Meta+Alt+KeyF", "Control+H": "Meta+Alt+KeyF", "Control+F1": "Meta+Alt+KeyT", "Alt+1": "Meta+1", "Alt+2": "Meta+2",
           "Control+g": "Meta+l", "Control+Tab": "Control+Tab", "Control+c": "Control+c"}      # Control+C goes to the shell


def key(k: str) -> str:
    if not MAC:
        return k
    return SPECIAL.get(k) or k.replace("Control+", "Meta+")


# Labels that differ on the Mac: the suites click and compare the Windows wording.
LABELS = {
    "Windows light – white, system colours": "Light – white, system colours",
    "Windows dark": "Dark – system colours",
    "System (follow Windows light/dark)": "System (follow macOS light/dark)",
}


def entry(s: str) -> str:
    """A menu entry as the Mac shows it."""
    return s.replace("Send Ctrl+C", "Send ⌃C") if MAC else s


def record_open(fn) -> None:
    """On a Mac, programs and folders open through one function. The suites record its calls instead of starting programs."""
    if DARWIN:
        from dvsynq import mac
        mac._open = fn


def saved_path(toast: str):
    """The path in a "Saved: ..." message, without the link behind it."""
    import re
    from pathlib import Path
    return Path(re.sub(r"\s+(open|Show in Finder)\s*$", "", toast.split("Saved: ", 1)[1]).strip())


def report(s: str) -> str:
    """Step and check names in the Mac report: the keys and names a Mac user sees."""
    if not MAC:
        return s
    import re
    for a, b in ((r"Ctrl\+Shift\+", "⇧⌘"), (r"Ctrl\+F1", "⌥⌘T"), (r"Ctrl\+H\b", "⌥⌘F"), (r"Ctrl\+F2", "⌘F2"), (r"Ctrl ?\+ ?(?=\w)", "⌘"), (r"Ctrl\+(?=[/+\-,=])", "⌘"), (r"Ctrl ([+−])", r"⌘\1"),
                 (r"Ctrl(?= \+ mouse)", "⌘"), (r"Alt\+(\d)", r"⌘\1"), (r"Alt\+E opens", "The Edit menu opens"), (r"DPAPI", "Keychain"),
                 (r"Windows light", "Light"), (r"Windows dark", "Dark"), (r"Windows-style|Windows (?=search shortcuts|shortcuts)", "Mac " if "shortcuts" in s else "Familiar "),
                 (r"Windows High Contrast", "High Contrast"), (r"(Windows )?Explorer", "Finder")):
        s = re.sub(a, b, s)
    return s.replace("  ", " ")


async def clipboard(W) -> str:
    if DARWIN:
        import subprocess
        return subprocess.run(["pbpaste"], capture_output=True, env={**os.environ, "LC_ALL": "en_US.UTF-8"}).stdout.decode()
    import shutil
    if os.environ.get("DISPLAY") and shutil.which("xclip"):      # the app writes the system clipboard, headless Chrome has its own
        import subprocess
        return subprocess.run(["xclip", "-selection", "clipboard", "-o"], capture_output=True, text=True, timeout=5).stdout
    return await W.js("navigator.clipboard.readText()")


def label(s: str) -> str:
    if MAC:
        if s.endswith("(Ctrl+S)"):
            s = s.replace("(Ctrl+S)", "(⌘S)")
        for a, b in LABELS.items():
            s = s.replace(a, b)
    return s


def _install() -> None:
    try:
        from playwright.async_api import BrowserContext, BrowserType, Keyboard, Page, Playwright
        from playwright.async_api import Browser
    except ImportError:
        return
    kp, pp, launch, nc, grant = Keyboard.press, Page.press, BrowserType.launch, Browser.new_context, BrowserContext.grant_permissions
    down, up, click = Keyboard.down, Keyboard.up, Page.click

    async def kpress(self, k, **kw):
        return await kp(self, key(k), **kw)

    async def ppress(self, sel, k, **kw):
        return await pp(self, sel, key(k), **kw)

    async def kdown(self, k):
        return await down(self, "Meta" if k == "Control" else k)

    async def kup(self, k):
        return await up(self, "Meta" if k == "Control" else k)

    async def pclick(self, sel, **kw):
        if kw.get("modifiers") == ["Control"]:
            kw["modifiers"] = ["Meta"]
        return await click(self, label(sel), **kw)

    async def context(self, **kw):
        ctx = await nc(self, **kw)
        if not DARWIN:
            await ctx.add_init_script("Object.defineProperty(navigator,'platform',{get:()=>'MacIntel'})")
        return ctx
    Keyboard.press, Page.press, Keyboard.down, Keyboard.up, Page.click, Browser.new_context = kpress, ppress, kdown, kup, pclick, context
    if DARWIN:
        chromium = Playwright.chromium.fget

        async def webkit_launch(self, **kw):
            return await launch(self, headless=True)

        async def no_grant(self, permissions, **kw):       # WebKit has no clipboard permission; the app uses pbcopy / pbpaste
            return None
        Playwright.chromium = property(lambda self: self.webkit)
        BrowserType.launch, BrowserContext.grant_permissions = webkit_launch, no_grant
        _ = chromium, grant


if MAC:
    _install()
