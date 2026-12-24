"""Everything macOS-specific in one place: data folder, login-shell environment, Keychain, listening ports, Finder,
external apps, native menu bar and dialogs. Importable on every platform; the functions are only called on a Mac."""
from __future__ import annotations

import base64
import os
import re
import subprocess
import sys
import threading
import urllib.parse
from pathlib import Path

IS_MAC = sys.platform == "darwin"
BUNDLE_ID = "com.dheer629.dvsynq"
DEFAULT_FONT = "Menlo, 'SF Mono', Monaco, monospace"


# ------------------------------------------------------------------ folders
def data_dir() -> Path:
    return Path.home() / "Library" / "Application Support" / "DVSynq"


def legacy_dirs() -> list[Path]:
    """Folders used by DVSynq run from source on a Mac, and by DheerTerm before it."""
    return [Path.home() / ".config" / "dvsynq", Path.home() / ".config" / "dheerterm"]


# ------------------------------------------------------------------ process environment
def fix_environment() -> None:
    """Apps started from Finder get PATH=/usr/bin:/bin:/usr/sbin:/sbin, no LANG and 256 open files. Local shells,
    kubectl/helm and 100-session workspaces need the user's real PATH, UTF-8 and more descriptors."""
    if not os.environ.get("LANG") and not os.environ.get("LC_ALL"):
        os.environ["LANG"] = "en_US.UTF-8"
    try:
        import resource
        soft, hard = resource.getrlimit(resource.RLIMIT_NOFILE)
        want = 10240 if hard == resource.RLIM_INFINITY else min(10240, hard)
        if soft < want:
            resource.setrlimit(resource.RLIMIT_NOFILE, (want, hard))
    except Exception:
        pass
    have = os.environ.get("PATH", "").split(":")
    extra = [] if "/opt/homebrew/bin" in have or "/usr/local/bin" in have else login_shell_path()
    for p in extra + ["/opt/homebrew/bin", "/usr/local/bin", str(Path.home() / ".local" / "bin")]:
        if p and p not in have and os.path.isdir(p):
            have.append(p)
    os.environ["PATH"] = ":".join(x for x in have if x)


def login_shell_path(timeout: float = 4) -> list[str]:
    """PATH as the user's login shell sets it (zsh/bash profile). A slow or broken profile is given up on."""
    sh = os.environ.get("SHELL") or "/bin/zsh"
    try:
        p = subprocess.run([sh, "-l", "-c", 'printf "\\n__P__%s__P__" "$PATH"'], capture_output=True, timeout=timeout,
                           stdin=subprocess.DEVNULL, start_new_session=True)
        m = re.search(rb"__P__(.*?)__P__", p.stdout, re.S)
        return [x for x in m.group(1).decode("utf-8", "replace").split(":") if x.startswith("/")] if m else []
    except Exception:
        return []


# ------------------------------------------------------------------ Keychain
# One random AES-256 key lives in the login Keychain; every password, API key and sign-in token on disk is
# encrypted with it (AES-GCM). The key itself is never written to a file or passed on a command line.
SERVICE, ACCOUNT = "DVSynq AI", "vault-key"
_key_lock = threading.Lock()
_key: bytes | None = None


def _keychain_read() -> bytes | None:
    import Security as sec
    st, item = sec.SecItemCopyMatching({sec.kSecClass: sec.kSecClassGenericPassword, sec.kSecAttrService: SERVICE,
                                        sec.kSecAttrAccount: ACCOUNT, sec.kSecReturnData: True,
                                        sec.kSecMatchLimit: sec.kSecMatchLimitOne}, None)
    if st == 0:
        return bytes(item)
    if st == -25300:                                    # errSecItemNotFound
        return None
    raise OSError(f"macOS Keychain refused access (status {st}). Unlock the login keychain and allow DVSynq, then try again.")


def _keychain_write(raw: bytes) -> None:
    import Foundation
    import Security as sec
    st, _ = sec.SecItemAdd({sec.kSecClass: sec.kSecClassGenericPassword, sec.kSecAttrService: SERVICE,
                            sec.kSecAttrAccount: ACCOUNT, sec.kSecAttrLabel: "DVSynq AI vault key",
                            sec.kSecValueData: Foundation.NSData.dataWithBytes_length_(raw, len(raw))}, None)
    if st not in (0, -25299):                           # -25299: another copy added it first
        raise OSError(f"macOS Keychain did not store the vault key (status {st}). Unlock the login keychain and try again.")


def vault_key(create: bool = True) -> bytes:
    """The vault key. A Keychain error is raised, never answered with a new key: that would orphan saved passwords."""
    global _key
    with _key_lock:
        if _key is None:
            k = _keychain_read()
            if k is None:
                if not create:
                    raise OSError("the DVSynq vault key is not in this Mac's Keychain")
                _keychain_write(os.urandom(32))
                k = _keychain_read()
            if not k or len(k) != 32:
                raise OSError("the DVSynq vault key in the Keychain is not valid")
            _key = k
        return _key


def protect(raw: bytes) -> bytes:
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    n = os.urandom(12)
    return n + AESGCM(vault_key()).encrypt(n, raw, b"dvsynq")


def unprotect(blob: bytes) -> bytes:
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    return AESGCM(vault_key(create=False)).decrypt(blob[:12], blob[12:], b"dvsynq")


def protect_text(raw: bytes) -> str:
    return "keychain:" + base64.b64encode(protect(raw)).decode()


# ------------------------------------------------------------------ network
def parse_lsof(out: str) -> dict[int, dict]:
    """`lsof -nP -iTCP -sTCP:LISTEN -Fpcn` -> {port: {pid, process, local}}"""
    res, pid, cmd = {}, "", ""
    for line in out.splitlines():
        tag, val = line[:1], line[1:]
        if tag == "p":
            pid, cmd = val, ""
        elif tag == "c":
            cmd = val.replace("\\x20", " ")
        elif tag == "n" and ":" in val:
            port = val.rsplit(":", 1)[1]
            if port.isdigit():
                res.setdefault(int(port), {"pid": pid, "process": cmd, "local": val})
    return res


def parse_netstat(out: str) -> dict[int, dict]:
    """`netstat -anp tcp` lists every listener, including other users' (lsof without sudo does not)."""
    res = {}
    for line in out.splitlines():
        f = line.split()
        if len(f) >= 6 and f[0].startswith("tcp") and "LISTEN" in f:
            addr, _, port = f[3].rpartition(".")
            if port.isdigit():
                res.setdefault(int(port), {"pid": "", "process": "", "local": f"{addr}:{port}"})
    return res


def listeners() -> dict[int, dict]:
    def out(*a):
        try:
            return subprocess.run(a, capture_output=True, timeout=10).stdout.decode("utf-8", "replace")
        except Exception:
            return ""
    res = parse_netstat(out("/usr/sbin/netstat", "-anp", "tcp"))
    res.update(parse_lsof(out("/usr/sbin/lsof", "-nP", "-iTCP", "-sTCP:LISTEN", "-Fpcn")))
    return res


# ------------------------------------------------------------------ Finder and other apps
def _open(*args: str) -> None:
    p = subprocess.run(["/usr/bin/open", *args], capture_output=True, timeout=20)
    if p.returncode:
        raise OSError(p.stderr.decode("utf-8", "replace").strip() or "macOS could not open it")


def open_path(p) -> None:
    _open(str(p))


def reveal(p) -> None:
    _open("-R", str(p))


def external_url(target: str, host: str, port: int, user: str = "") -> str:
    """rdp:// vnc:// ssh:// sftp:// URL for a session, with every part quoted."""
    if not host or not re.fullmatch(r"[A-Za-z0-9._:%\-\[\]]+", host) or host.startswith("-"):
        raise ValueError(f"not a valid host name: {host!r}")
    q = urllib.parse.quote
    h = f"[{host}]" if ":" in host and not host.startswith("[") else host
    at = q(user, safe="") + "@" if user else ""
    if target == "rdp":
        return f"rdp://full%20address=s:{h}:{port or 3389}" + (f"&username=s:{q(user, safe='')}" if user else "")
    if target == "vnc":
        return f"vnc://{at}{h}:{port or 5900}"
    if target == "putty":
        return f"ssh://{at}{h}:{port or 22}"
    return f"sftp://{at}{h}:{port or 22}/"


NEEDS = {"rdp": "Install \"Windows App\" (Microsoft Remote Desktop) from the App Store to open RDP sessions.",
         "winscp": "Install an SFTP app such as Cyberduck or ForkLift, or use DVSynq Transfer.",
         "putty": "No app on this Mac opens ssh:// links.", "vnc": "Screen Sharing did not accept this address."}


def launch(target: str, host: str, port: int, user: str = "", app: str = "") -> str:
    url = external_url(target, host, port, user)
    try:
        _open(*(["-a", app] if app else []), url)
    except OSError as e:
        raise OSError(f"{NEEDS[target]} ({e})") from None
    return "open " + url


def unique_path(folder: Path, name: str) -> Path:
    name = re.sub(r"[/:\x00-\x1f]", "_", name).strip().lstrip(".") or "dvsynq.txt"
    name = name[-180:]
    p, n = folder / name, 1
    while p.exists():
        n += 1
        p = folder / (f"{Path(name).stem} {n}{Path(name).suffix}")
    return p


# ------------------------------------------------------------------ dvsynq command
def cli_script() -> str:
    exe = Path(sys.executable)
    if getattr(sys, "frozen", False):
        return f'#!/bin/sh\nexec "{exe}" "$@"\n'
    return f'#!/bin/sh\ncd "{Path(__file__).resolve().parents[1]}" && exec "{exe}" -m dvsynq "$@"\n'


def install_cli(folder: str = "/usr/local/bin") -> str:
    """Put `dvsynq` on PATH. Asks for the administrator password (macOS dialog) only when the folder needs it."""
    if "/AppTranslocation/" in sys.executable or sys.executable.startswith("/Volumes/"):
        raise OSError("Move DVSynq to the Applications folder first, then install the command.")
    dest = Path(folder) / "dvsynq"
    try:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(cli_script())
        dest.chmod(0o755)
        return str(dest)
    except PermissionError:
        pass
    import shlex
    import tempfile
    with tempfile.NamedTemporaryFile("w", suffix="-dvsynq", delete=False) as f:
        f.write(cli_script())
    try:
        sh = f"/bin/mkdir -p {shlex.quote(folder)} && /usr/bin/install -m 755 {shlex.quote(f.name)} {shlex.quote(str(dest))}"
        p = osascript('on run a\ndo shell script (item 1 of a) with administrator privileges\nend run', sh, timeout=180)
        if p.returncode:
            raise OSError("The command was not installed (administrator password not given).")
    finally:
        os.unlink(f.name)
    return str(dest)


# ------------------------------------------------------------------ native UI
def osascript(script: str, *args: str, timeout: float = 600) -> subprocess.CompletedProcess:
    """Text is passed as arguments, never pasted into the script."""
    return subprocess.run(["/usr/bin/osascript", "-e", script, *args], capture_output=True, timeout=timeout)


def alert(title: str, text: str, buttons: tuple[str, ...] = ("OK",)) -> str:
    """Native alert; returns the button pressed."""
    bl = ", ".join(f'"{b}"' for b in buttons)
    p = osascript(f'on run a\nset r to display alert (item 1 of a) message (item 2 of a) as warning buttons {{{bl}}} '
                  f'default button "{buttons[-1]}"\nreturn button returned of r\nend run', title, text)
    return p.stdout.decode("utf-8", "replace").strip()


# Menu bar at the top of the screen: (menu, [(item, in-app menu, start of the label there)]). "-" = separator.
MENU = [
    ("File", [("New Session…", "file", "New session"), ("Quick Connect", "file", "Quick connect"), "-",
              ("Import Sessions…", "file", "⤓ Import"), ("Export Configuration…", "file", "⤒ Export"), "-",
              ("Credential Vault…", "file", "Credential vault"), ("Session Logs…", "file", "Session logs"),
              ("Save Tab Output…", "file", "Save tab output"), ("Export Terminal Output…", "file", "Export output of terminals"),
              ("Show Data Folder", "file", "Open data folder"), "-",
              ("Install dvsynq Command…", "file", "Install the dvsynq command"), ("Settings…", "file", "Settings")]),
    ("Session", [("Change Settings…", "session", "Change Settings"), ("Tunnels…", "session", "Tunnels"),
                 ("Check Tunnels", "session", "Check tunnels"), "-", ("Duplicate", "session", "Duplicate"),
                 ("Reconnect", "session", "Reconnect"), ("Transfer Files", "session", "Open file transfer"), "-",
                 ("Close Tab", "session", "Close tab")]),
    ("Tools", [("Find…", "edit", "Find in this tab"), ("Find in All Tabs…", "tools", "Find in all tabs"),
               ("Filter Lines…", "tools", "Filter lines"), ("Compare Tabs…", "tools", "Compare tabs"),
               ("Text Workbench…", "tools", "Text workbench"), "-", ("Multi-tab Commands", "tools", "Multi-tab command"),
               ("Network Tools…", "tools", "Network tools"), ("JWT Decoder…", "tools", "JWT decoder"),
               ("Command Palette…", "tools", "Command palette"), "-",
               ("Screenshot of This Terminal", "tools", "Screenshot of this terminal"), ("Screenshots of All Tabs", "tools", "Screenshots of all tabs")]),
    ("AI", [("DVSynq Brain", "ai", "DVSynq Brain"), ("Explain Selected Output", "ai", "Explain selected"),
            ("Diagnose Active Tab", "ai", "Diagnose the active"), "-", ("AI Settings…", "ai", "AI settings")]),
    ("Help", [("User Guide", "help", "User guide"), ("Keyboard Shortcuts", "help", "Keyboard shortcuts"),
              ("About DVSynq AI", "help", "About DVSynq")]),
]


def native_menu(run_js):
    """pywebview menu objects; each item runs the same action as the menu inside the window."""
    import json
    from webview.menu import Menu, MenuAction, MenuSeparator

    def act(menu, label):
        def go():
            run_js(f"runMenuItem({json.dumps(menu)}, {json.dumps(label)})")
        return go
    return [Menu(title, [MenuSeparator() if i == "-" else MenuAction(i[0], act(i[1], i[2])) for i in items])
            for title, items in MENU]


def tidy_menu_bar() -> None:
    """Usual Mac order (File, Edit, View, ...) and a Window menu, which pywebview leaves out. Runs on the main thread."""
    def go():
        import AppKit
        app = AppKit.NSApplication.sharedApplication()
        bar = app.mainMenu()
        if not bar:
            return
        items = {str(i.submenu().title()): i for i in bar.itemArray()[1:] if i.submenu()}
        if "Window" in items:
            return                          # done already
        win = AppKit.NSMenu.alloc().initWithTitle_("Window")
        win.addItemWithTitle_action_keyEquivalent_("Minimize", "performMiniaturize:", "m")
        win.addItemWithTitle_action_keyEquivalent_("Zoom", "performZoom:", "")
        win.addItem_(AppKit.NSMenuItem.separatorItem())
        win.addItemWithTitle_action_keyEquivalent_("Bring All to Front", "arrangeInFront:", "")
        wi = AppKit.NSMenuItem.alloc().init()
        wi.setSubmenu_(win)
        items["Window"] = wi
        order = [n for n in ("File", "Edit", "View", "Session", "Tools", "AI", "Window", "Help") if n in items]
        for n in [n for n in items if n != "Window"]:
            bar.removeItem_(items[n])
        for n in order + [n for n in items if n not in order]:
            bar.addItem_(items[n])
        app.setWindowsMenu_(win)
        if "Help" in items:
            app.setHelpMenu_(items["Help"].submenu())
    try:
        from PyObjCTools import AppHelper
        AppHelper.callAfter(lambda: AppHelper.callLater(0.5, go))       # pywebview builds its menus when the window gets focus
    except Exception:
        pass


def keep_awake_in_background():
    """No App Nap: SSH keepalives and tunnels must not slow down when the window is hidden. Keep the returned object."""
    try:
        import Foundation
        return Foundation.NSProcessInfo.processInfo().beginActivityWithOptions_reason_(
            Foundation.NSActivityUserInitiatedAllowingIdleSystemSleep, "SSH sessions and tunnels")
    except Exception:
        return None


def activate() -> None:
    try:
        import AppKit
        from PyObjCTools import AppHelper
        AppHelper.callAfter(lambda: AppKit.NSApplication.sharedApplication().activateIgnoringOtherApps_(True))
    except Exception:
        pass


