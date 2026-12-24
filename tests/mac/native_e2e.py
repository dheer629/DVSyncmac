"""End-to-end run of the real native window on a real Mac.

DVSynq runs exactly as a user starts it (main(), WKWebView window). A second thread uses it: real key presses go
through macOS (CGEvent), clicks and reads through the page, and every result is checked against something
outside the app: files on the SSH host, the Mac pasteboard, the Keychain, HTTP answers through a tunnel.
Screenshots are of the actual window (screencapture -l <window id>).

    sudo CI=1 bash tests/mac/setup_host.sh
    python tests/mac/native_e2e.py --out out/native
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import http.server
import json
import os
import platform
import re
import resource
import socket
import subprocess
import sys
import threading
import time
import traceback
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
PW = "E2e-Passw0rd!"
KEYS = {"a": 0, "s": 1, "d": 2, "f": 3, "h": 4, "g": 5, "z": 6, "x": 7, "c": 8, "v": 9, "b": 11, "q": 12, "w": 13, "e": 14, "r": 15,
        "y": 16, "t": 17, "1": 18, "2": 19, "3": 20, "4": 21, "6": 22, "5": 23, "=": 24, "9": 25, "7": 26, "-": 27, "8": 28, "0": 29,
        "]": 30, "o": 31, "u": 32, "[": 33, "i": 34, "p": 35, "return": 36, "l": 37, "j": 38, "k": 40, ",": 43, "/": 44, "n": 45,
        "m": 46, "tab": 48, "space": 49, "delete": 51, "esc": 53, "f3": 99, "right": 124, "left": 123}


class Run:
    def __init__(self, out: Path, home: Path, dl: Path):
        self.out, self.home, self.dl, self.steps, self.n = out, home, dl, [], 0
        self.shots = out / "screenshots"
        self.shots.mkdir(parents=True, exist_ok=True)
        self.win = self.core = None

    # ---- app access
    def js(self, code):
        return self.win.evaluate_js(code)

    def later(self, code):
        self.js(f"setTimeout(() => {{ {code} }}, 30); 0")

    def wait(self, fn, timeout=20, every=0.2):
        end = time.time() + timeout
        while time.time() < end:
            try:
                v = fn()
            except Exception:
                v = None
            if v:
                return v
            time.sleep(every)
        return None

    def active(self):
        return self.js("S.active")

    def text(self, tid=None, n=400):
        t = self.core.tabs.get(tid or self.active())
        return "\n".join(t.tail_lines(n)) if t else ""

    def sees(self, rx, tid=None, timeout=15):
        return bool(self.wait(lambda: re.search(rx, self.text(tid), re.M), timeout))

    def screen(self):
        """What the user sees: the terminal's own buffer, after cursor movement and redraws."""
        return self.js("(() => { const b = S.tabs.get(S.active).term.buffer.active; let o = ''; for (let y = Math.max(0, b.length - 80); y < b.length; y++) o += b.getLine(y).translateToString(true) + '\\n'; return o; })()")

    # ---- real input
    def key(self, name, *mods):
        import Quartz as Q
        flags = 0
        for m in mods:
            flags |= {"cmd": Q.kCGEventFlagMaskCommand, "shift": Q.kCGEventFlagMaskShift, "ctrl": Q.kCGEventFlagMaskControl,
                      "opt": Q.kCGEventFlagMaskAlternate}[m]
        for down in (True, False):
            e = Q.CGEventCreateKeyboardEvent(None, KEYS[name], down)
            Q.CGEventSetFlags(e, flags)
            Q.CGEventPost(Q.kCGHIDEventTap, e)
            time.sleep(0.03)
        time.sleep(0.35)

    def type(self, s, enter=False):
        import Quartz as Q
        for ch in s:
            for down in (True, False):
                e = Q.CGEventCreateKeyboardEvent(None, 0, down)
                Q.CGEventKeyboardSetUnicodeString(e, 1, ch)
                Q.CGEventSetFlags(e, 0)
                Q.CGEventPost(Q.kCGHIDEventTap, e)
            time.sleep(0.012)
        if enter:
            time.sleep(0.15)
            self.key("return")

    def focus_term(self):
        from dvsynq import mac
        mac.activate()
        self.js("S.tabs.get(S.active)?.term.focus(); 0")
        time.sleep(0.25)

    def window_id(self):
        return self.win.native.windowNumber()

    def shot(self, name, screen=False):
        p = self.shots / f"{name}.png"
        args = ["/usr/sbin/screencapture", "-x", "-o"] + ([] if screen else ["-l", str(self.window_id())])
        subprocess.run(args + [str(p)], timeout=30)
        return p.name if p.exists() else None

    # ---- steps
    def step(self, title, fn, name=None):
        self.n += 1
        rec = {"id": f"M{self.n:02d}", "title": title, "status": "FAIL", "checks": [], "shot": None}
        t0 = time.time()

        def ok(label, good, ev=""):
            rec["checks"].append({"name": label, "ok": bool(good), "evidence": str(ev)[:500]})
            return bool(good)
        try:
            r = fn(ok)
            rec["status"] = "PASS" if rec["checks"] and all(c["ok"] for c in rec["checks"]) else "FAIL"
            if r == "skip":
                rec["status"] = "SKIP"
        except Exception as e:
            rec["error"] = f"{type(e).__name__}: {e}"
            rec["trace"] = traceback.format_exc()[-1500:]
        slug = name or re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:60]
        time.sleep(0.4)
        rec["shot"] = self.shot(f"{rec['id']}-{slug}")
        rec["seconds"] = round(time.time() - t0, 1)
        self.steps.append(rec)
        print(f"[{rec['id']}] {rec['status']} {title} ({rec['seconds']}s)", flush=True)
        for c in rec["checks"]:
            print("     " + ("ok   " if c["ok"] else "FAIL ") + c["name"] + ("" if c["ok"] else f"   [{c['evidence']}]"), flush=True)
        if rec.get("error"):
            print("     ERROR " + rec["error"] + "\n" + rec["trace"], flush=True)

    def close_dialogs(self):
        self.js("$$('.overlay [data-close]').forEach(b => b.click()); $('#ctxmenu').classList.add('hidden'); 0")
        time.sleep(0.3)


def pbpaste() -> str:
    return subprocess.run(["pbpaste"], capture_output=True, env={**os.environ, "LC_ALL": "en_US.UTF-8"}).stdout.decode()


def bigger_display():
    """CI Macs start at 1024x768; use the largest mode up to 1920 wide."""
    try:
        import Quartz as Q
        d = Q.CGMainDisplayID()
        modes = [m for m in Q.CGDisplayCopyAllDisplayModes(d, None) if 1280 <= Q.CGDisplayModeGetWidth(m) <= 1920]
        best = max(modes, key=lambda m: (Q.CGDisplayModeGetWidth(m), Q.CGDisplayModeGetHeight(m)), default=None)
        print("display modes:", sorted({(Q.CGDisplayModeGetWidth(m), Q.CGDisplayModeGetHeight(m)) for m in Q.CGDisplayCopyAllDisplayModes(d, None)}), flush=True)
        if best:
            Q.CGDisplaySetDisplayMode(d, best, None)
            time.sleep(2)
    except Exception as e:
        print("display mode unchanged:", e, flush=True)


def answer_permission_prompts(stop):
    """macOS asks once whether test programs may use the local network."""
    while not stop.is_set():
        subprocess.run(["osascript", "-e", 'tell application "System Events" to tell process "UserNotificationCenter" to if exists window 1 then click button "Allow" of window 1'],
                       capture_output=True, timeout=20)
        stop.wait(3)


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def scenario(R: Run):
    import webview
    from dvsynq import mac
    R.win = R.wait(lambda: webview.windows and webview.windows[0], 30)
    R.wait(lambda: R.js("typeof S !== 'undefined' && !!S.state && ws && ws.readyState === 1 && typeof runMenuItem === 'function'"), 60)
    R.js("window.__errs = []; window.addEventListener('error', e => __errs.push(e.message + ' ' + e.filename + ':' + e.lineno)); "
         "window.addEventListener('unhandledrejection', e => __errs.push('promise: ' + (e.reason && e.reason.message || e.reason))); 0")
    mac.activate()
    time.sleep(1)
    core, js = R.core, R.js
    from dvsynq import __version__

    def s(ok):
        ok("running on macOS", sys.platform == "darwin", platform.platform())
        ok("page runs in the native WKWebView window", js("IS_MAC && IS_MAC_APP"), js("navigator.userAgent"))
        ok("status bar shows the version", __version__ in js("$('#status').innerText"), js("$('#status').innerText"))
        ok("system font and Menlo terminal font", "apple-system" in js("getComputedStyle(document.body).fontFamily") and "Menlo" in js("S.settings.font_family"))
        ok("open-file limit raised for many sessions", resource.getrlimit(resource.RLIMIT_NOFILE)[0] >= 10240)
        import AppKit
        titles = [str(i.submenu().title()) for i in AppKit.NSApplication.sharedApplication().mainMenu().itemArray() if i.submenu()]
        ok("macOS menu bar in the usual order", titles[1:] == ["File", "Edit", "View", "Session", "Tools", "AI", "Window", "Help"], titles)
        R.shot("desktop-menu-bar", screen=True)
    R.step("Start: native window and menu bar", s, "start")

    def s(ok):
        xml = R.out / "Sessions.XML"
        site = "".join(f'<SessionData SessionId="PROD/{u.upper()}/{u}9" SessionName="{u}9" Host="127.0.0.1" Port="2222" Proto="SSH" Username="{u}"/>'
                       for u in ("alpha", "bravo", "charlie", "delta"))
        xml.write_text('<ArrayOfSessionData><SessionData SessionId="LAB/ops-host" SessionName="ops-host" Host="127.0.0.1" Port="2222" Proto="SSH" Username="opsuser"/>'
                       '<SessionData SessionId="LAB/no-forwarding" SessionName="no-forwarding" Host="127.0.0.1" Port="2223" Proto="SSH" Username="opsuser"/>'
                       '<SessionData SessionId="LAB/scp-only" SessionName="scp-only" Host="127.0.0.1" Port="2224" Proto="SSH" Username="opsuser"/>'
                       + site + "</ArrayOfSessionData>")
        js("importDlg(); 0")
        time.sleep(0.6)
        # hand the file to the page's own file input (a file panel cannot be automated reliably)
        js(f"(() => {{ const d = new DataTransfer(); d.items.add(new File([{json.dumps(xml.read_text())}], 'Sessions.XML')); const i = $('#imp-file'); i.files = d.files; i.dispatchEvent(new Event('change', {{bubbles: true}})); return 0; }})()")
        ok("7 sessions imported from SuperPuTTY XML", R.wait(lambda: len(core.store.sessions) >= 7), len(core.store.sessions))
        ok("folders kept", core.store.find_session("charlie9")["folder"] == "PROD/CHARLIE")
    R.step("Import SuperPuTTY sessions", s)
    R.close_dialogs()

    def s(ok):
        js("expandAllSessions(); 0")
        R.later("openSession(S.state.sessions.sessions.find(s => s.name === 'ops-host').id)")
        ok("password asked inside the terminal, like PuTTY", R.sees(r"[Pp]assword:", timeout=25), R.text()[-200:])
        R.focus_term()
        R.type(PW, enter=True)
        tid = R.active()
        ok("logged in to real OpenSSH with a typed password", R.wait(lambda: core.tabs.get(tid).status == "connected", 25), R.text()[-300:])
        R.focus_term()
        R.type("sw_vers; whoami", enter=True)
        ok("typed command ran on the host as opsuser", R.sees(r"^opsuser\s*$") and "macOS" in R.text(), R.text()[-300:])
        R.ops = tid
    R.step("SSH login typed on the keyboard", s)

    def s(ok):
        R.focus_term()
        R.type("echo Größe-日本-✓", enter=True)
        ok("Unicode typed and shown", R.sees(r"^Größe-日本-✓"), R.text()[-120:])
        js("(() => { const t = S.tabs.get(S.active).term; const b = t.buffer.active; for (let y = b.length - 1; y >= 0; y--) { const x = b.getLine(y).translateToString(true); if (x.startsWith('Größe')) { t.select(0, y, 12); break; } } t.focus(); return 0; })()")
        subprocess.run(["pbcopy"], input=b"before")
        R.key("c", "cmd")
        ok("Command+C puts the selection on the Mac pasteboard", R.wait(lambda: "Größe-日本" in pbpaste(), 5), pbpaste())
        subprocess.run(["pbcopy"], input="echo pasted-ünï-$((40+2))".encode(), env={**os.environ, "LC_ALL": "en_US.UTF-8"})
        R.focus_term()
        R.key("v", "cmd")
        R.key("return")
        ok("Command+V pastes once, UTF-8 intact", R.sees(r"^pasted-ünï-42\s*$") and len(re.findall(r"echo pasted-ünï", R.text())) == 1, R.text()[-200:])
        R.type("sleep 60", enter=True)
        time.sleep(1)
        R.key("c", "ctrl")
        R.type("echo after-$?", enter=True)
        ok("Control+C goes to the shell and interrupts it", R.sees(r"^after-130\s*$", timeout=8), R.text()[-200:])
        R.type("echo one two three")
        R.key("a", "ctrl")
        R.type("#")
        R.key("return")
        ok("Control+A moves to the start of the line (not Select All)", R.wait(lambda: "$ #echo one two three" in R.screen(), 6), R.screen()[-300:])
    R.step("Copy, paste and Control keys", s)

    def s(ok):
        R.type("tail -n 60 logs/install.log", enter=True)
        time.sleep(1.5)
        R.key("f", "cmd")
        ok("Command+F opens Find", R.wait(lambda: js("!!$('.search-box #fr-query')"), 5))
        js("$('#fr-query').value = ''; $('#fr-query').focus(); 0")
        word = max(re.findall(r"[a-zA-Z]{6,}", R.text(n=20)), key=len)
        R.type(word)
        R.key("return")
        ok("a match is selected in the terminal", R.wait(lambda: js("$('.search-box output').value") == "Match selected", 5), word)
    R.step("Find in a real macOS log", s)

    def s(ok):
        js("SearchUI.close(); 0")
        R.focus_term()
        R.key("f", "cmd", "opt")
        ok("Option+Command+F opens Find and Replace", R.wait(lambda: js("!!$('.fr-replace') && !$('.fr-replace').hidden"), 5))
        R.close_dialogs()
        js("SearchUI.close(); 0")
        R.focus_term()
        f0 = js("S.tabs.get(S.active).term.options.fontSize")
        R.key("=", "cmd")
        R.key("=", "cmd")
        f1 = js("S.tabs.get(S.active).term.options.fontSize")
        R.key("0", "cmd")
        ok("Command + and Command 0 zoom and restore", f1 > f0 and js("S.tabs.get(S.active).term.options.fontSize") == f0, [f0, f1])
        R.key("k", "cmd")
        ok("Command+K clears scrollback", js("S.tabs.get(S.active).term.buffer.active.baseY") == 0)
        R.key("/", "cmd")
        ok("Command+/ opens the shortcut guide with Mac keys", R.wait(lambda: "⇧⌘P" in js("$('.key-guide')?.innerText || ''") and "Ctrl+" not in js("$('.key-guide').innerText"), 5))
    R.step("Mac keyboard shortcuts", s, "shortcuts")
    R.close_dialogs()

    def s(ok):
        R.later("post('/api/tabs/open', {session: {protocol: 'local', name: 'This Mac', host: ''}})")
        ok("local tab connected", R.wait(lambda: (t := core.tabs.get(R.active())) and t.session.get("protocol") == "local" and t.status == "connected", 15))
        R.focus_term()
        time.sleep(1)
        R.type("echo sh=$0 lang=$LANG term=$TERM_PROGRAM; tput colors; command -v brew", enter=True)
        ok("login shell with UTF-8 and colours", R.sees(r"^sh=-?\S*(zsh|bash) lang=\S*UTF-8 term=DVSynq") and R.sees(r"^256"), R.text()[-300:])
        ok("Homebrew is on PATH", R.sees(r"^/(opt/homebrew|usr/local)/bin/brew"), R.text()[-200:])
        R.type("system_profiler SPHardwareDataType | head -12; df -h /", enter=True)
        R.sees("Memory:", timeout=20)
        R.local = R.active()
    R.step("Local shell on this Mac", s)

    def s(ok):
        ids = []
        for u in ("alpha", "bravo", "charlie", "delta"):
            sess = core.store.find_session(u + "9")
            core.store.upsert_session({**sess, "auth": "password"})
            core.store.secrets.set("pw:" + sess["id"], PW)
            R.later(f"openSession({json.dumps(sess['id'])})")
            t = R.wait(lambda: next((t for t in core.tabs.tabs.values() if t.session.get("name") == u + "9" and t.status == "connected"), None), 25)
            ids.append(t.id if t else None)
        ok("four site tabs logged in with passwords from the vault", all(ids), ids)
        R.sites = ids
        js("setView('grid'); 0")
        for i in ids:
            js(f"activate({json.dumps(i)}); 0")
            R.focus_term()
            R.type("cat prod/app.conf", enter=True)
            R.sees("^site=", i)                     # let the window take every key before the next tab is activated
        ok("each tab shows its own site", all(R.sees(f"site={u.upper()}", i) for u, i in zip(("alpha", "bravo", "charlie", "delta"), ids)))
        raw = (R.home / "secrets.json").read_text()
        ok("saved passwords are encrypted, never plain or base64", "keychain:" in raw and "b64:" not in raw and PW not in raw, raw[:120])
        k = subprocess.run(["security", "find-generic-password", "-s", "DVSynq AI", "-a", "vault-key"], capture_output=True)
        ok("the vault key is in the login Keychain", k.returncode == 0, k.stderr.decode()[:200])
        ok("secrets file readable only by the user", oct((R.home / "secrets.json").stat().st_mode)[-3:] == "600")
    R.step("Four sites in a grid, passwords from the Keychain vault", s, "four-sites-grid")

    def s(ok):
        js("setView('tabs'); 0")
        r = json.loads(urllib.request.urlopen(urllib.request.Request(R.base + "/api/multirun", method="POST", headers={"X-DT-Token": core.token, "Content-Type": "application/json"},
            data=json.dumps({"command": "grep tls_min_version prod/app.conf", "tabs": R.sites, "confirmed": True,
                             "connections": {i: core.tabs.get(i).info()["connection_id"] for i in R.sites}}).encode()), timeout=60).read())
        out = json.dumps(r)
        ok("one command on four hosts; the site that differs stands out", out.count("tls_min_version=1.3") >= 3 and "tls_min_version=1.2" in out, out[:400])
        time.sleep(1)
    R.step("Multi-run on four hosts", s)

    def s(ok):
        js("panelVisible('multirun') && hidePanel('multirun'); 0")
        js(f"activate({json.dumps(R.ops)}); S.sftp.tab = S.active; S.sftp.path = '.'; showPanel('sftp'); 0")
        ok("remote folder listed over SFTP", R.wait(lambda: any(x["name"] == "logs" for x in js("S.sftp.entries || []")), 15), js("(S.sftp.entries||[]).length"))
        big = R.dl / "payload ü.bin"
        big.write_bytes(os.urandom(6_000_000))
        want = hashlib.sha256(big.read_bytes()).hexdigest()

        def xfer(tab, direction, items, dest, via="auto"):
            return json.loads(urllib.request.urlopen(urllib.request.Request(R.base + "/api/transfer", method="POST", headers={"X-DT-Token": core.token, "Content-Type": "application/json"},
                data=json.dumps({"tab": tab, "direction": direction, "items": items, "dest": dest, "overwrite": True, "via": via}).encode()), timeout=120).read())
        r = xfer(R.ops, "upload", [str(big)], "/home/opsuser")
        got = subprocess.run(["sudo", "shasum", "-a", "256", "/home/opsuser/payload ü.bin"], capture_output=True).stdout.decode()
        ok("6 MB upload over SFTP is identical on the host", want in got, [r, got])
        R.later(f"openSession({json.dumps(core.store.find_session('scp-only')['id'])})")
        time.sleep(0.8)
        t = R.wait(lambda: next((t for t in core.tabs.tabs.values() if t.session.get("name") == "scp-only"), None), 10)
        R.sees("[Pp]assword:", t.id)
        R.focus_term()
        R.type(PW, enter=True)
        R.wait(lambda: t.status == "connected", 20)
        (R.dl / "back").mkdir(exist_ok=True)
        try:
            r = xfer(t.id, "download", ["/home/opsuser/payload ü.bin"], str(R.dl / "back"))
        except urllib.error.HTTPError as e:
            r = {"refused": e.read().decode()}
        ok("a server without SFTP: DVSynq does not switch to SCP by itself, it says so", "refused" in r and "SCP" in r["refused"], r)
        r = xfer(t.id, "download", ["/home/opsuser/payload ü.bin"], str(R.dl / "back"), "scp")
        f = R.dl / "back" / "payload ü.bin"
        ok("download over SCP, chosen by the user, is identical", r.get("via", "scp") == "scp" and f.exists() and hashlib.sha256(f.read_bytes()).hexdigest() == want, r)
        js(f"activate({json.dumps(R.ops)}); S.sftp.tab = S.active; S.sftp.path = '.'; showPanel('sftp'); 0")
        time.sleep(1.5)
    R.step("Transfer: SFTP upload, SCP fallback", s, "transfer")

    def s(ok):
        js("togglePanel('sftp'); 0")
        n0 = set(R.dl.iterdir())
        R.focus_term()
        R.key("s", "cmd")
        f = R.wait(lambda: next(iter(set(R.dl.iterdir()) - n0), None), 8)
        ok("Command+S saves the tab's output to Downloads", f and "opsuser" in f.read_text(errors="replace"), f)
        n1 = set(R.dl.iterdir())
        js(f"window.open('/api/tabs/' + {json.dumps(R.ops)} + '/scrollback'); 0")
        f = R.wait(lambda: next((x for x in set(R.dl.iterdir()) - n1 if not x.name.startswith('.')), None), 8)
        ok("Save scrollback writes a file", f and f.stat().st_size > 100, f)
        ok("a toast offers Show in Finder", R.wait(lambda: "Show in Finder" in js("$('#toasts').innerText"), 5), js("$('#toasts').innerText"))
        R.shot("save-output")
        js("$('#toasts').innerHTML = ''; 0")
    R.step("Save files from the native window", s, "save-output")

    class H(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"hello through the tunnel")

        def log_message(self, *a):
            pass
    web = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=web.serve_forever, daemon=True).start()

    def api(path, body=None, timeout=60):
        req = urllib.request.Request(R.base + path, headers={"X-DT-Token": core.token, "Content-Type": "application/json"},
                                     data=json.dumps(body).encode() if body is not None else None, method="POST" if body is not None else "GET")
        try:
            return json.loads(urllib.request.urlopen(req, timeout=timeout).read())
        except urllib.error.HTTPError as e:
            return json.loads(e.read())

    def s(ok):
        from dvsynq import nettools
        L, D = free_port(), free_port()
        sess = core.store.find_session("ops-host")
        core.store.upsert_session({**sess, "auth": "password", "tunnels": [
            {"type": "L", "listen_host": "127.0.0.1", "listen_port": L, "dest_host": "127.0.0.1", "dest_port": web.server_port},
            {"type": "D", "listen_host": "127.0.0.1", "listen_port": D}]})
        core.store.secrets.set("pw:" + sess["id"], PW)
        n = len(core.tabs.tabs)
        R.later(f"openSession({json.dumps(sess['id'])})")
        R.wait(lambda: len(core.tabs.tabs) > n and core.tabs.get(R.active()).status == "connected", 25)
        got = R.wait(lambda: urllib.request.build_opener(urllib.request.ProxyHandler({})).open(f"http://127.0.0.1:{L}/", timeout=5).read(), 15)
        ok("HTTP through a local forward (-L)", got == b"hello through the tunnel", got)
        c = subprocess.run(["curl", "-s", "--noproxy", "", "--max-time", "10", "--socks5-hostname", f"127.0.0.1:{D}", f"http://127.0.0.1:{web.server_port}/"], capture_output=True)
        ok("HTTP through a SOCKS forward (-D)", c.stdout == b"hello through the tunnel", c)
        busy = socket.socket()
        busy.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        busy.bind(("0.0.0.0", 0))
        busy.listen(5)
        p = busy.getsockname()[1]
        ok("a port another program holds on all interfaces is reported busy", not nettools.local_port_free(p), p)
        who = nettools.who_uses_port(p)
        ok("the program holding it is named (lsof)", who and who[0]["pid"] == str(os.getpid()), who)
        r = nettools.explain_bind_failure(p, "in use")
        ok("the reason is in plain words", "already in use by" in r, r)
        busy.close()
        js("showPanel('tunnels'); 0")
        time.sleep(1)
    R.step("Tunnels with real traffic, busy port detection", s, "tunnels")

    def s(ok):
        js("togglePanel('tunnels'); showPanel('pulse'); 0")
        rows = R.wait(lambda: [x for x in api("/api/pulse", {"probe": True})["hosts"] if x.get("mem_pct")], 40)
        r = (rows or [{}])[0]
        ok("load, CPU count, memory, disk and uptime read from a Mac host", r.get("load1") is not None and r.get("cpus") == os.cpu_count()
           and 1 < r.get("mem_pct", 0) < 100 and r.get("disk_pct") and r.get("uptime_s"), r)
        mem = int(subprocess.run(["sysctl", "-n", "hw.memsize"], capture_output=True).stdout) // 1048576
        ok("memory total matches the machine", abs(r.get("mem_total_mb", 0) - mem) < 5, [r.get("mem_total_mb"), mem])
        time.sleep(2)
    R.step("Pulse monitoring of Mac hosts", s, "pulse")
    js("togglePanel('pulse'); 0")

    def s(ok):
        from PIL import Image, ImageDraw, ImageFont
        im = Image.new("RGB", (1000, 220), "white")
        ImageDraw.Draw(im).text((20, 60), "Error 4711: disk full on ALPHA", fill="black", font=ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 44))
        p = R.out / "error.png"
        im.save(p)
        from dvsynq import ocr
        t = ocr.image_text(p.read_bytes())
        ok("text read from a screenshot, offline", "4711" in t and "disk full" in t.lower(), t)
    R.step("Local OCR reads a screenshot", s, "ocr")

    def s(ok):
        js("$('#btn-theme'); applySettings; 0")
        for th, bg in (("windows-light", "light"), ("windows-dark", "dark"), ("dvsynq", "brand")):
            js(f"post('/api/settings', {{theme: '{th}'}}).then(r => {{ S.settings = r.settings || r; applySettings(); }}); 0")
            R.wait(lambda: f"theme-{th}" in js("document.body.className"), 5)
            time.sleep(0.6)
            ok(f"{bg} theme applied", f"theme-{th}" in js("document.body.className"), js("document.body.className"))
            R.shot(f"theme-{bg}")
    R.step("Light, dark and brand themes", s, "themes")

    def s(ok):
        js(f"activate({json.dumps(R.ops)}); 0")
        R.later("runMenuItem('session', 'Rename tab')")
        time.sleep(1.2)
        R.shot("native-prompt", screen=True)
        R.key("a", "cmd")
        R.type("renamed-on-mac", enter=True)
        ok("text prompts work as native dialogs", R.wait(lambda: core.tabs.get(R.ops).title == "renamed-on-mac", 6), core.tabs.get(R.ops).title)
    R.step("Native prompt: rename a tab", s, "rename")

    def s(ok):
        for name, menu, label, want in (("settings", "file", "Settings", "Terminal app"), ("vault", "file", "Credential vault", "identity"),
                                        ("network-tools", "tools", "Network tools", ""), ("about", "help", "About", "Dheeraj")):
            ok(f"menu bar action opens {name}", js(f"runMenuItem('{menu}', '{label}')") is True and R.wait(lambda: js("!!$('.overlay')"), 5))
            time.sleep(0.7)
            txt = js("$('.overlay').innerText")
            ok(f"{name}: no Windows-only wording", not re.search(r"DPAPI|%APPDATA%|WinSCP path|DVSynq\.exe|Ctrl\+", txt), re.findall(r".*(?:DPAPI|%APPDATA%|WinSCP path|DVSynq\.exe|Ctrl\+).*", txt)[:3])
            ok(f"{name}: fits without sideways scrolling", js("(() => { const m = $('.overlay .mb'); return m.scrollWidth <= m.clientWidth + 1; })()"))
            if want:
                ok(f"{name}: expected text", want.lower() in txt.lower() or want in js("$('.overlay').innerHTML"), txt[:200])
            R.shot(f"dialog-{name}")
            R.close_dialogs()
    R.step("Dialogs from the macOS menu bar", s, "menus")

    def s(ok):
        from dvsynq.config import Store
        again = Store(R.home)
        ok("saved password decrypts after reopening the data folder", again.secrets.get("pw:" + core.store.find_session("alpha9")["id"]) == PW)
        ok("sessions persist", len(again.sessions) == len(core.store.sessions))
    R.step("Data survives a restart", s, "persistence")

    def s(ok):
        import io
        from PIL import Image
        js(f"activate({json.dumps(R.ops)}); 0")
        js("window.__shot = null; fetch('/api/screenshot/window', {method: 'POST'}).then(async r => { const b = new Uint8Array(await r.arrayBuffer()); let t = ''; "
           "for (let i = 0; i < b.length; i += 8192) t += String.fromCharCode(...b.subarray(i, i + 8192)); __shot = r.ok ? btoa(t) : 'error ' + t; }); 0")
        raw = R.wait(lambda: js("window.__shot"), 25) or ""
        ok("DVSynq takes a picture of its own window", raw and not raw.startswith("error"), raw[:200])
        im = Image.open(io.BytesIO(base64.b64decode(raw))).convert("RGB")
        im.save(R.shots / "own-window.png")
        ok("the picture shows the page at full size", im.width >= js("innerWidth") and im.height >= js("innerHeight") and len(set(im.resize((160, 100)).getdata())) > 20, im.size)
        subprocess.run(["pbcopy"], input=b"no picture")
        js("SHOTS.length = 0; shoot('tab'); 0")
        ok("Tools > Screenshot of this terminal opens the gallery", R.wait(lambda: js("$$('.shot-grid figure').length") == 1, 10), js("document.querySelector('.modal')?.innerText"))
        R.shot("screenshots")
        js("[...$$('.mf button')].find(b => b.textContent.trim() === 'Copy').click(); 0")
        types = R.wait(lambda: (lambda t: "png" in t.lower() and t)(subprocess.run(["osascript", "-e", "clipboard info"], capture_output=True, text=True).stdout), 10)
        ok("Copy puts the picture on the Mac pasteboard as PNG and TIFF", types and "TIFF" in types, types)
        n0 = set(R.dl.iterdir())
        js("[...$$('.mf button')].find(b => b.textContent.trim() === 'Save as PDF').click(); 0")
        f = R.wait(lambda: next((x for x in set(R.dl.iterdir()) - n0 if x.suffix == ".pdf"), None), 10)
        ok("Save as PDF writes a PDF to Downloads", f and f.read_bytes()[:5] == b"%PDF-", f)
    R.step("Screenshots: own window, terminal, pasteboard, PDF", s, "screenshots")
    R.close_dialogs()

    def s(ok):
        js("exportTerminals('this'); 0")
        time.sleep(0.6)
        js("(() => { const x = $('[name=xw][value=file]'); x.checked = true; x.dispatchEvent(new Event('change', {bubbles: true})); $('#xw-pick').click(); })(); 0")
        import AppKit
        panel = R.wait(lambda: next((w for w in AppKit.NSApp.windows() if w.isVisible() and isinstance(w, AppKit.NSSavePanel)), None), 15)
        ok("Choose… opens the macOS save panel", panel is not None, [str(type(w)) for w in AppKit.NSApp.windows()])
        R.shot("save-panel", screen=True)
        mac.activate()
        time.sleep(0.5)
        R.key("return")
        path = R.wait(lambda: js("$('#xw-path')?.value"), 10)
        ok("the chosen path comes back into the window", path and path.startswith("/"), path)
        js("[...$$('.mf button')].find(b => b.textContent.trim() === 'Save').click(); 0")
        f = Path(path or "/nope")
        ok("the terminal output is written there, with Mac line ends", R.wait(lambda: f.is_file() and "opsuser" in f.read_text(errors="replace"), 10) and b"\r\n" not in f.read_bytes(), f)
        if f.is_file():
            f.unlink()
    R.step("Export terminal output to a file chosen in the macOS panel", s, "export-panel")
    R.close_dialogs()

    class Model(http.server.BaseHTTPRequestHandler):
        """A stand-in for the cloud model that speaks its protocol. Its answer is built from the tool result it receives,
        so the check proves the command really ran on the host after approval."""
        def do_GET(self):
            self.reply({"data": [{"id": "local-test"}]})

        def do_POST(self):
            msgs = json.loads(self.rfile.read(int(self.headers["Content-Length"])))["messages"]
            tool = [m["content"] for m in msgs if m["role"] == "tool"]
            if tool:
                m = {"role": "assistant", "content": "This host runs " + (re.search(r"macOS|Darwin", str(tool[-1])) or ["an unknown system"])[0] + " (checked with `sw_vers`)."}
            else:
                m = {"role": "assistant", "content": "", "tool_calls": [{"id": "c1", "type": "function", "function": {
                    "name": "run_command", "arguments": json.dumps({"command": "sw_vers", "reason": "Read the OS name. Read-only."})}}]}
            self.reply({"choices": [{"message": m, "finish_reason": "tool_calls" if not tool else "stop"}], "usage": {}})

        def reply(self, d):
            b = json.dumps(d).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)

        def log_message(self, *a):
            pass
    model = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Model)
    threading.Thread(target=model.serve_forever, daemon=True).start()

    def s(ok):
        api("/api/settings", {"ai": {"provider": "custom", "base_url": f"http://127.0.0.1:{model.server_port}/v1", "model": "local-test", "mode": "ask"}})
        js(f"activate({json.dumps(R.ops)}); showPanel('agent'); 0")
        time.sleep(0.5)
        R.later("askAgent('Which operating system does this host run?')")
        ok("the command waits for approval", R.wait(lambda: js("$('.approval')?.innerText.includes('sw_vers') || $('.approval textarea')?.value.includes('sw_vers')"), 30), js("$('#agent-log').innerText")[-300:])
        R.shot("ai-approval")
        mac.activate()
        js("$('#agent-input').focus(); 0")
        time.sleep(0.4)
        R.key("y", "opt")
        ok("Option+Y approves, as the button's hint says", R.wait(lambda: js("$$('.approval [data-ok]').length") == 0, 6), js("$('#agent-log').innerText")[-200:])
        ok("after approval it ran in the visible terminal and the answer uses its output",
           R.wait(lambda: re.search(r"This host runs (macOS|Darwin)", js("$('#agent-log').innerText")), 40), js("$('#agent-log').innerText")[-300:])
    R.step("DVSynq Brain: approve a command (local test model)", s, "ai-brain")

    if os.environ.get("OPENROUTER_API_KEY"):
        def s(ok):
            core.store.secrets.set("ai_key:openrouter", os.environ["OPENROUTER_API_KEY"])
            api("/api/settings", {"ai": {"provider": "openrouter", "base_url": "", "model": "auto"}})
            js(f"activate({json.dumps(R.ops)}); showPanel('agent'); 0")
            js("askAgent('Read the active terminal and tell me in one sentence which operating system this host runs.'); 0")
            ok("live model answered from the terminal", R.wait(lambda: re.search("mac ?os", js("$('#agent-log').innerText"), re.I) and not js("S.agentBusy"), 120), js("$('#agent-log').innerText")[-300:])
        R.step("Live AI answer (OpenRouter)", s, "live-ai")

    def s(ok):
        errs = js("window.__errs")
        ok("no JavaScript errors in the whole run", not errs, errs)
        import psutil
        rss = psutil.Process().memory_info().rss / 1e6
        ok("app memory stays reasonable with 7 sessions", rss < 1200, f"{rss:.0f} MB")
    js("setView('grid'); 0")
    R.step("No page errors", s, "final")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="e2e_out/native")
    a = ap.parse_args()
    out = Path(a.out).resolve()
    home, dl = out / "data", out / "Downloads"
    dl.mkdir(parents=True, exist_ok=True)
    os.environ.update(DVSYNQ_HOME=str(home), DVSYNQ_DOWNLOADS=str(dl), DVSYNQ_NO_BROWSER="1")
    R = Run(out, home, dl)
    import dvsynq.__main__ as app
    real = app.start_server

    def start(port, data_dir=None):
        r = real(port, data_dir)
        R.core, R.base = r[0], f"http://127.0.0.1:{port}"
        return r
    app.start_server = start
    done = threading.Event()

    def drive():
        try:
            scenario(R)
        except Exception:
            R.steps.append({"id": "M99", "title": "harness", "status": "FAIL", "checks": [], "error": traceback.format_exc()})
            traceback.print_exc()
            R.shot("harness-failure", screen=True)
        bad = [s for s in R.steps if s["status"] == "FAIL"]
        res = {"suite": "Native macOS window", "version": __import__("dvsynq").__version__, "macos": platform.mac_ver()[0], "arch": platform.machine(),
               "steps": R.steps, "checks": sum(len(s["checks"]) for s in R.steps)}
        (out / "results.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
        print(f"NATIVE E2E: {len(R.steps) - len(bad)}/{len(R.steps)} steps, {res['checks']} checks, macOS {res['macos']} {res['arch']}", flush=True)
        done.set()
        os._exit(1 if bad else 0)
    bigger_display()
    threading.Thread(target=answer_permission_prompts, args=(done,), daemon=True).start()
    threading.Thread(target=drive, daemon=True).start()
    threading.Timer(900, lambda: (R.shot("timeout", screen=True), print("TIMEOUT", flush=True), os._exit(2))).start()
    app.main(["--gui"])
    if not done.is_set():
        print("the app ended before the test did", flush=True)
        os._exit(3)


if __name__ == "__main__":
    main()
