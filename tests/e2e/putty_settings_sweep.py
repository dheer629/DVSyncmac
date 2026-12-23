"""Every PuTTY setting DVSynq offers, set in the real settings window and checked by what it does on a real connection.

Nothing is judged by "the value was saved": the terminal type is read back on the server, compression is measured on the
wire, a proxy must have relayed the connection, the backspace byte is read by the remote shell, and so on. Servers: real
OpenSSH (2222; 2226 with GatewayPorts clientspecified), a telnet server that negotiates like telnetd, a pseudo-terminal
pair as serial line, an X server with cookie authentication where one is installed.

    sudo bash tests/e2e/setup_sshd.sh && python tests/e2e/putty_settings_sweep.py --out putty_out
"""
from __future__ import annotations

import argparse
import asyncio
import base64
import json
import os
os.environ.setdefault("DVSYNQ_UI", "full")
import re
import shutil
import socket
import socketserver
import struct
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from ui_sweep import PW, Sweep, evidence_shots  # noqa: E402
from dvsynq import __version__  # noqa: E402
from dvsynq.__main__ import _free_port, start_server  # noqa: E402

FIX = ROOT / "tests" / "fixtures" / "ppk"
DARWIN = sys.platform == "darwin"


def pump(a, b, count=None, i=0):
    try:
        while True:
            d = a.recv(65536)
            if not d:
                break
            if count is not None:
                count[i] += len(d)
            b.sendall(d)
    except OSError:
        pass
    for s in (a, b):
        try:
            s.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = daemon_threads = True

    def __init__(self, fn):
        class H(socketserver.BaseRequestHandler):
            def handle(h):
                try:
                    fn(h.request)
                except OSError:
                    pass
        super().__init__(("127.0.0.1", 0), H)
        self.port = self.server_address[1]
        threading.Thread(target=self.serve_forever, daemon=True).start()


class Relay:
    """TCP relay to the SSH server that counts bytes and can cut the line."""
    def __init__(self, port=2222):
        self.count, self.conns, self.accepted, self.target = [0, 0], [], 0, port
        self.srv = Server(self.go)
        self.port = self.srv.port

    def go(self, c):
        up = socket.create_connection(("127.0.0.1", self.target))
        self.accepted += 1
        self.conns += [c, up]
        t = threading.Thread(target=pump, args=(up, c, self.count, 1), daemon=True)
        t.start()
        pump(c, up, self.count, 0)

    def cut(self):
        for s in self.conns:
            try:
                s.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
        self.conns = []


def line(s, end=b"\n"):
    d = b""
    while not d.endswith(end):
        c = s.recv(1)
        if not c:
            break
        d += c
    return d


class Proxies:
    """SOCKS4, SOCKS5 with a password, HTTP CONNECT with a password, and a telnet proxy. Each records what it relayed."""
    def __init__(self):
        self.seen = []
        self.port = {k: Server(getattr(self, k)).port for k in ("socks4", "socks5", "http", "telnet")}

    def relay(self, kind, c, host, port, ok, user=""):
        self.seen.append((kind, host, port, user))
        up = socket.create_connection((host, port))
        c.sendall(ok)
        threading.Thread(target=pump, args=(up, c), daemon=True).start()
        pump(c, up)

    def socks4(self, c):
        _v, _cmd, port = struct.unpack(">BBH", c.recv(4))
        ip = c.recv(4)
        user = line(c, b"\0")[:-1].decode()
        host = line(c, b"\0")[:-1].decode() if ip[:3] == b"\0\0\0" and ip[3] else socket.inet_ntoa(ip)
        self.relay("socks4", c, host, port, b"\0\x5a" + bytes(6), user)

    def socks5(self, c):
        _v, n = c.recv(2)
        if 2 not in c.recv(n):
            return c.sendall(b"\x05\xff")
        c.sendall(b"\x05\x02")
        c.recv(1)
        user = c.recv(c.recv(1)[0]).decode()
        pw = c.recv(c.recv(1)[0]).decode()
        if (user, pw) != ("proxyuser", "pr0xy pass"):
            return c.sendall(b"\x01\x01")
        c.sendall(b"\x01\0")
        t = c.recv(4)[3]
        host = socket.inet_ntoa(c.recv(4)) if t == 1 else c.recv(c.recv(1)[0]).decode()
        port = struct.unpack(">H", c.recv(2))[0]
        self.relay("socks5", c, host, port, b"\x05\0\0\x01" + bytes(6), user)

    def http(self, c):
        head = line(c, b"\r\n\r\n").decode()
        want = "Basic " + base64.b64encode(b"proxyuser:pr0xy pass").decode()
        if want not in head:
            return c.sendall(b"HTTP/1.1 407 Proxy Authentication Required\r\n\r\n")
        host, port = head.split()[1].rsplit(":", 1)
        self.relay("http", c, host, int(port), b"HTTP/1.1 200 OK\r\n\r\n", "proxyuser")

    def telnet(self, c):
        _c, host, port = line(c).decode().split()
        self.relay("telnet", c, host, int(port), b"")


class Telnetd:
    """Asks for window size and terminal type; echo=True offers to echo, like a login shell does."""
    def __init__(self, echo):
        self.echo, self.ttype, self.naws, self.got, self.nops = echo, "", (0, 0), b"", 0
        self.port = Server(self.go).port

    def go(self, c):
        c.sendall(b"\xff\xfd\x18\xff\xfd\x1f" + (b"\xff\xfb\x01\xff\xfb\x03" if self.echo else b"") + b"telnet ready\r\n")
        buf = b""
        while True:
            d = c.recv(4096)
            if not d:
                return
            buf += d
            while buf:
                if buf[0] != 255:
                    self.got += buf[:1]
                    if self.echo:
                        c.sendall(buf[:1] if buf[:1] != b"\r" else b"\r\n")
                    buf = buf[1:]
                elif len(buf) < 2 or (buf[1] in (251, 252, 253, 254) and len(buf) < 3):
                    break
                elif buf[1] in (251, 252, 253, 254):
                    if buf[1:3] == b"\xfb\x18":
                        c.sendall(b"\xff\xfa\x18\x01\xff\xf0")
                    buf = buf[3:]
                elif buf[1] == 250:
                    e = buf.find(b"\xff\xf0")
                    if e < 0:
                        break
                    if buf[2] == 24:
                        self.ttype = buf[4:e].decode()
                    if buf[2] == 31:
                        self.naws = struct.unpack(">HH", buf[3:7])
                    buf = buf[e + 2:]
                else:
                    self.nops += buf[1] == 241
                    buf = buf[2:]


async def run(out: Path):
    from playwright.async_api import async_playwright
    out.mkdir(parents=True, exist_ok=True)
    agent = subprocess.run(["ssh-agent", "-s"], capture_output=True, text=True).stdout
    os.environ["SSH_AUTH_SOCK"] = re.search(r"SSH_AUTH_SOCK=([^;]+)", agent)[1]
    agent_pid = re.search(r"SSH_AGENT_PID=(\d+)", agent)[1]
    from dvsynq import keys
    key = out / "agent_key"
    key.unlink(missing_ok=True)
    key.write_text(keys._ppk_to_openssh((FIX / "ed25519-v3.ppk").read_bytes(), "")[1])
    key.chmod(0o600)
    subprocess.run(["ssh-add", "-q", str(key)], check=True)

    data = Path(tempfile.mkdtemp(prefix="dt_putty_"))
    W = Sweep(out)
    loop = asyncio.get_running_loop()
    core, link, _, stop = await loop.run_in_executor(None, start_server, _free_port(), str(data))
    W.core, W.base = core, link.split("/?")[0]
    st, S = core.store, W.chk
    chrome = os.environ.get("E2E_CHROME") or shutil.which("google-chrome") or shutil.which("chromium")
    errors: list[str] = []
    dialogs: list[str] = []
    refuse = [False]
    async with async_playwright() as p:
        b = await (p.chromium.launch(executable_path=chrome, args=["--no-sandbox"]) if chrome else p.chromium.launch())
        ctx = await b.new_context(viewport={"width": 1600, "height": 940})
        await ctx.grant_permissions(["clipboard-read", "clipboard-write"])
        pg = await ctx.new_page()
        W.pg = pg
        pg.set_default_timeout(8000)
        pg.on("pageerror", lambda e: errors.append(str(e)))

        async def on_dialog(d):
            dialogs.append(d.message)
            await (d.dismiss() if refuse[0] else d.accept())
        pg.on("dialog", lambda d: asyncio.ensure_future(on_dialog(d)))

        async def on_core(coro):
            return await asyncio.wrap_future(asyncio.run_coroutine_threadsafe(coro, core.tabs.loop))

        async def fill(settings):
            """{"category": {"field id or radio name": value}} typed into the open settings window."""
            for cat, vals in settings.items():
                await pg.click(f".overlay .ptree [data-mt={cat}]")
                for k, v in vals.items():
                    kind = await W.js(f"(e=>e?(e.tagName=='SELECT'?'select':e.type||'text'):'radio')(document.getElementById({k!r}))")
                    if kind == "radio":
                        await pg.click(f".overlay input[name={k!r}][value={v!r}]")
                    elif kind == "checkbox":
                        await pg.set_checked("#" + k, v)
                    elif kind == "select":
                        await pg.select_option("#" + k, v)
                    else:
                        await pg.fill("#" + k, str(v))

        async def session(name, settings=None, open_=True, shot=None, host="127.0.0.1", port=2222, proto="ssh", ready=True):
            await W.js("document.querySelectorAll('#modal-root .overlay').forEach(x=>x.remove()); editSession({})")
            await pg.wait_for_selector("#f-host")
            base = {"session": {"f-ct": "ssh" if proto == "ssh" else ("serial" if proto == "serial" else "other")}}
            if proto not in ("ssh", "serial"):
                base["session"]["f-protocol"] = proto
            await fill(base)
            await fill({"session": {"f-name": name, "f-host": host, "f-port": port}})
            if proto == "ssh":
                await fill({"data": {"f-username": "opsuser"}, "auth": {"f-auth": "password", "f-pw": PW, "f-savepw": True}})
            await fill(settings or {})
            if shot:
                await pg.screenshot(path=str(W.shots / f"S{W.n:02d}a_{shot}.png"))
            old = set(core.tabs.tabs)
            await pg.click(f".overlay .mf >> text={'Open' if open_ else 'Save'}")
            if not open_:
                await pg.wait_for_timeout(400)
                return st.find_session(name)
            for _ in range(60):
                await pg.wait_for_timeout(200)
                new = {t for t in set(core.tabs.tabs) - old if core.tabs.get(t).session.get("name") == name}   # a gateway may open first
                if new:
                    break
            tid = new.pop()
            if ready:
                await W.wait_status(tid)
                await pg.wait_for_timeout(900)
            return tid

        async def cmd(tid, text, want=None, timeout=10, wait=600):
            """Type a command in the terminal; return the text that came after it."""
            t = core.tabs.get(tid)
            mark = len(t.stream) + t.stream_off
            await W.js(f"activate('{tid}')")
            await W.type_term(text + "\n")
            end = time.time() + timeout
            while time.time() < end:
                await pg.wait_for_timeout(200)
                got = t.stream[max(0, mark - t.stream_off):]
                if want and re.search(want, got):
                    break
                if not want and time.time() > end - timeout + wait / 1000:
                    break
            return t.stream[max(0, mark - t.stream_off):]

        async def close(tid):
            t = core.tabs.get(tid)
            if t:
                core.tabs.loop.call_soon_threadsafe(core.tabs.close, t)
                await pg.wait_for_timeout(250)

        opt = lambda tid, o: W.js(f"S.tabs.get('{tid}').term.options.{o}")       # noqa: E731

        # ============================================================= Session
        async def s_session(r):
            await pg.goto(link)
            await pg.wait_for_selector("#sess-tree")
            a = await session("ALPHA saved", {"session": {"f-folder": "PROD/ALPHA", "f-nocolor": False, "f-color": "#ff8800", "f-notes": "primary site"}}, open_=False, shot="session_page")
            S(r, "Save stores name, folder, tab colour and notes", a and (a["folder"], a["color"], a["notes"]) == ("PROD/ALPHA", "#ff8800", "primary site"), a)
            await session("BRAVO saved", open_=False)
            await W.js("editSession({})")
            await pg.fill("#f-sfind", "alpha")
            n = await W.js("document.querySelectorAll('#f-slist option').length")
            await pg.select_option("#f-slist", a["id"])
            await pg.click("#f-sload")
            await pg.wait_for_timeout(300)
            S(r, "filter finds it, Load brings all of it back", n == 1 and await pg.input_value("#f-name") == "ALPHA saved" and await pg.input_value("#f-notes") == "primary site", n)
            await pg.select_option("#f-slist", st.find_session("BRAVO saved")["id"])
            await pg.click("#f-sdel")
            await pg.wait_for_timeout(400)
            S(r, "Delete asks, then removes the saved session", "BRAVO saved" in dialogs[-1] and st.find_session("BRAVO saved") is None, dialogs[-1:])
            await W.close_modal()
        await W.step("Session: save, filter, load, delete, folder, colour, notes", s_session)

        async def s_exit(r):
            for how, code, closes in (("always", 3, True), ("clean", 0, True), ("clean", 3, False), ("", 0, False)):
                tid = await session(f"exit {how or 'never'} {code}", {"session": {"f-coe": how}})
                await cmd(tid, f"exit {code}")
                await pg.wait_for_timeout(1300)
                S(r, f"{how or 'never'}, exit code {code}: tab {'closes' if closes else 'stays'}", (tid not in core.tabs.tabs) == closes)
                await close(tid)
        await W.step("Session: close window on exit (always, never, only on clean exit)", s_exit)

        async def s_logging(r):
            tid = await session("CHARLIE log", {"logging": {"f-log": True}})
            await cmd(tid, "echo LOGGED_$((40+2)); uname -s", "LOGGED_42")
            await close(tid)
            logs = [f for f in (st.root / "logs").rglob("*") if f.is_file()]
            S(r, "everything the server sent is in the log file", any("LOGGED_42" in f.read_text(errors="replace") for f in logs), logs)
        await W.step("Logging: all session output to a file", s_logging)

        # ============================================================= Terminal
        async def s_terminal(r):
            for on in (True, False):
                tid = await session(f"eol {on}", {"terminal": {"f-eol": on}})
                await cmd(tid, "stty -onlcr; printf 'abcdef\\nX'; sleep 2; stty onlcr", wait=1200)
                x = await W.js(f"(t=>{{const b=t.buffer.active;for(let i=b.baseY+b.cursorY;i>=0;i--){{const l=b.getLine(i).translateToString(true);if(/^\\s*X/.test(l))return l.indexOf('X')}}return -1}})(S.tabs.get('{tid}').term)")
                S(r, f"implicit CR in every LF {'on' if on else 'off'}: next line starts at column {0 if on else 6}", x == (0 if on else 6), x)
                await close(tid)
            for on in (True, False):
                tid = await session(f"hl {on}", {"terminal": {"f-hl": on}})
                await cmd(tid, "printf 'disk ERR''OR found\\n'", "disk ERROR")
                c = await W.js(f"(t=>{{const b=t.buffer.active;for(let i=0;i<b.length;i++){{const l=b.getLine(i),s=l.translateToString(true);if(s.startsWith('disk ERROR'))return !l.getCell(5).isFgDefault()}}return null}})(S.tabs.get('{tid}').term)")
                S(r, f"keyword highlighting {'on: ERROR is coloured' if on else 'off: plain text'}", c is on, c)
                await close(tid)
        await W.step("Terminal: implicit CR in LF, keyword highlighting", s_terminal)

        async def s_echo(r):
            for echo, setting, shown in ((False, "", True), (True, "", True), (False, "on", True), (False, "off", False)):
                d = Telnetd(echo)
                tid = await session(f"tel {echo} {setting or 'auto'}", {"terminal": {"f-lecho": setting}}, port=d.port, proto="telnet")
                await cmd(tid, "show versiom\bn", wait=900)
                txt = core.tabs.get(tid).stream
                rows = await W.js(f"(t=>{{const b=t.buffer.active,o=[];for(let i=0;i<b.length;i++)o.push(b.getLine(i).translateToString(true));return o.join('\\n')}})(S.tabs.get('{tid}').term)")
                name = f"server {'echoes' if echo else 'does not echo'}, local echo {setting or 'auto'}"
                S(r, f"{name}: typing is {'shown once' if shown else 'hidden'}", rows.count("show version") == (1 if shown else 0) and "sshhooww" not in rows, rows or txt)
                S(r, f"{name}: the server got the line", b"show version" in d.got.replace(b"m\x7f", b"").replace(b"m\x08", b"") and d.got.rstrip(b"\0").endswith((b"\r\n", b"\r", b"\n")), d.got)
                await close(tid)
        await W.step("Terminal: local echo auto / on / off on real telnet negotiation", s_echo)

        async def s_keys(r):
            for v, want in (("", "7f"), ("ctrl-h", "08")):
                tid = await session(f"bs {want}", {"keyboard": {"f-bs": v}})
                await cmd(tid, "stty raw -echo; k=$(dd bs=1 count=1 2>/dev/null | od -An -tx1); stty sane; echo \"KEY=$k\"", wait=700)
                await pg.keyboard.press("Backspace")
                await W.wait_text(tid, "KEY= ", 5)
                got = re.findall(r"KEY=\s+(\w\w)", core.tabs.get(tid).stream)
                S(r, f"Backspace set to {v or 'Control-?'}: the server receives 0x{want}", got[-1:] == [want], got)
                await close(tid)
        await W.step("Keyboard: the Backspace key", s_keys)

        async def s_bell(r):
            await W.js("window.__beeps=0; for (const n of ['AudioContext','webkitAudioContext']) if (window[n]) { const O=window[n]; window[n]=function(){window.__beeps++; return new O()} }")
            for v, flash, beep in (("none", 0, 0), ("visual", 1, 0), ("sound", 0, 1)):
                tid = await session(f"bell {v}", {"bell": {"f-bell": v}})
                await W.js(f"window.__beeps=0; window.__fl=0; (w=>new MutationObserver(()=>{{if(w.classList.contains('bell'))window.__fl++}}).observe(w,{{attributes:true,attributeFilter:['class']}}))(S.tabs.get('{tid}').wrap)")
                await cmd(tid, "printf '\\a'; echo rang", "\nrang")
                await pg.wait_for_timeout(300)
                fl, bp = await W.js("[window.__fl, window.__beeps]")
                S(r, f"{v}: {'tab flashes' if flash else 'beep plays' if beep else 'nothing happens'}", bool(fl) == bool(flash) and bool(bp) == bool(beep), [fl, bp])
                await close(tid)
        await W.step("Bell: none, visual, beep", s_bell)

        async def s_features(r):
            for off in (True, False):
                tid = await session(f"bp {off}", {"features": {"f-nobp": off, "f-rtitle": off}})
                await cmd(tid, "printf '\\033[?2004h'; stty -icanon; cat -v", wait=700)
                await W.js(f"S.tabs.get('{tid}').term.paste('PASTED')")
                await pg.wait_for_timeout(600)
                got = core.tabs.get(tid).stream
                S(r, f"bracketed paste {'disabled: plain text is sent' if off else 'left on: the server sees the markers'}", ("^[[200~PASTED" in got) != off and "PASTED" in got, got[-80:])
                await pg.keyboard.press("Control+c")
                await pg.wait_for_timeout(300)
                await cmd(tid, "printf '\\033[?2004l\\033]0;TITLE_BY_SERVER\\007'; sleep 2", wait=1300)      # the prompt sets its own title again
                title = core.tabs.get(tid).title
                S(r, f"server title {'allowed: the tab is renamed' if off else 'not allowed: the tab keeps its name'}", (title == "TITLE_BY_SERVER") == off, title)
                await close(tid)
        await W.step("Features: bracketed paste, title set by the server", s_features)

        # ============================================================= Window
        async def s_window(r):
            tid = await session("DELTA window", {"window": {"f-cols": 100, "f-rows": 20, "f-sb": 200, "f-wt": "Delta console"}}, shot="window_page")
            got = await cmd(tid, "stty size; tput cols", r"20 100")
            S(r, "the server sees 100 columns and 20 rows", "20 100" in got and "\n100" in got, got)
            S(r, "window title shown on the tab", core.tabs.get(tid).title == "Delta console" and "Delta console" in await pg.inner_text("#tabbar"))
            await cmd(tid, "seq 1 900", r"\n900")
            n = await W.js(f"S.tabs.get('{tid}').term.buffer.active.length")
            S(r, "scrollback keeps 200 lines plus the screen", 200 <= n <= 221, n)
            await close(tid)
            tid = await session("fit window")
            await cmd(tid, "stty size", wait=500)
            before = re.findall(r"(\d+) (\d+)", core.tabs.get(tid).stream)[-1]
            await pg.set_viewport_size({"width": 1250, "height": 700})
            await pg.wait_for_timeout(700)
            await cmd(tid, "stty size", wait=500)
            after = re.findall(r"(\d+) (\d+)", core.tabs.get(tid).stream)[-1]
            await pg.set_viewport_size({"width": 1600, "height": 940})
            S(r, "0 x 0: the terminal follows the window size", int(after[0]) < int(before[0]) and int(after[1]) < int(before[1]), [before, after])
            await close(tid)
        await W.step("Window: columns, rows, scrollback, title, automatic size", s_window)

        async def s_look(r):
            tid = await session("look", {"appearance": {"f-font": "Courier New", "f-fs": 19, "f-cur": "underline", "f-blink": "off"}, "colours": {"f-tt": "dracula"}}, shot="appearance_page")
            css = await W.js("(e=>{const s=getComputedStyle(e);return [s.fontFamily,s.fontSize]})(document.querySelector('.tw.active .xterm-rows')||document.querySelector('.tw.active .xterm'))")
            S(r, "font and size used on screen", "Courier New" in (await opt(tid, "fontFamily")) and await opt(tid, "fontSize") == 19, css)
            S(r, "cursor is an underline that does not blink", await opt(tid, "cursorStyle") == "underline" and await opt(tid, "cursorBlink") is False)
            bg = await W.js(f"getComputedStyle(S.tabs.get('{tid}').wrap.querySelector('.xterm-viewport')).backgroundColor")
            S(r, "colour scheme of this session only", (await opt(tid, "theme.background")).lower() == "#282a36" and bg == "rgb(40, 42, 54)", bg)
            t2 = await session("look global")
            S(r, "other sessions keep the global look", (await opt(t2, "theme.background")).lower() != "#282a36" and await opt(t2, "fontSize") != 19)
            await close(tid)
            await close(t2)
        await W.step("Appearance and Colours: font, size, cursor, blink, scheme", s_look)

        async def s_behaviour(r):
            for v, asks in (("on", True), ("off", False)):
                tid = await session(f"warn {v}", {"behaviour": {"f-cc": v}})
                n = len(dialogs)
                refuse[0] = True
                await W.js(f"closeTab('{tid}')")
                await pg.wait_for_timeout(500)
                refuse[0] = False
                S(r, f"warn before closing {v}: {'asks, and No keeps the tab' if asks else 'closes at once'}", (len(dialogs) > n) == asks and (tid in core.tabs.tabs) == asks, dialogs[n:])
                await close(tid)
        await W.step("Behaviour: warn before closing", s_behaviour)

        async def s_charset(r):
            for enc, octal, ch in (("utf-8", r"\342\202\254", "€"), ("latin-1", r"\351", "é"), ("cp1252", r"\200", "€"), ("cp437", r"\315", "═"), ("cp850", r"\341", "ß"),
                                   ("koi8-r", r"\361", "Я"), ("shift_jis", r"\223\372", "日"), ("gb18030", r"\326\320", "中")):
                tid = await session(f"enc {enc}", {"translation": {"f-enc": enc}})
                shown = await cmd(tid, f"printf 'SHOW:{octal}:\\n'", r"\nSHOW:")
                await cmd(tid, "stty raw -echo; k=$(dd bs=1 count=" + str(octal.count("\\")) + " 2>/dev/null | od -An -to1 | tr -d ' \\n'); stty sane; echo \"SENT:$k:\"", wait=600)
                await W.js(f"wsSend({{t:'in',tab:'{tid}',connection:S.tabs.get('{tid}').info.connection_id,d:{ch!r}}})")
                await W.wait_text(tid, "SENT:" + octal.replace("\\", ""), 5)
                sent = re.findall(r"SENT:(\d+):", core.tabs.get(tid).stream)
                S(r, f"{enc}: {ch} is shown and sent as the right bytes", f"SHOW:{ch}:" in shown and sent[-1:] == [octal.replace("\\", "")], [shown[-40:], sent])
                await close(tid)
        await W.step("Translation: all 8 character sets, both directions", s_charset)

        async def s_selection(r):
            def clip(text=None):
                core.tabs.loop.call_soon_threadsafe(lambda: None)
                return W.js(f"clipWrite({text!r})" if text is not None else "clipRead()")
            for v in ("on", "off"):
                tid = await session(f"cos {v}", {"selection": {"f-cos": v, "f-rc": "paste" if v == "on" else "menu"}})
                await clip("BEFORE")
                await cmd(tid, "echo SELECT_ME", r"\nSELECT_ME")
                await W.js(f"(t=>{{const b=t.buffer.active;for(let i=b.length-1;i>=0;i--)if(b.getLine(i).translateToString(true)=='SELECT_ME'){{t.select(0,i,9);break}}}})(S.tabs.get('{tid}').term)")
                await pg.wait_for_timeout(500)
                got = await clip()
                S(r, f"copy on select {v}", got == ("SELECT_ME" if v == "on" else "BEFORE"), got)
                await W.js(f"S.tabs.get('{tid}').term.clearSelection()")
                await clip("echo PASTED_BY_MOUSE")
                await pg.click(".tw.active .xterm", button="right")
                await pg.wait_for_timeout(600)
                menu = await W.js("(m=>!!m&&!m.classList.contains('hidden'))(document.querySelector('#ctxmenu'))")
                pasted = "echo PASTED_BY_MOUSE" in core.tabs.get(tid).partial + W.lines(tid, 3)
                S(r, "right mouse button " + ("pastes" if v == "on" else "opens the menu"), (pasted and not menu) if v == "on" else (menu and not pasted), [menu, pasted])
                await pg.keyboard.press("Escape")
                if v == "on":
                    await pg.click(".tw.active .xterm", button="right", modifiers=["Shift"])
                    await pg.wait_for_timeout(300)
                    S(r, "Shift + right click still opens the menu", await W.js("!document.querySelector('#ctxmenu').classList.contains('hidden')"))
                    await pg.keyboard.press("Escape")
                await close(tid)
        await W.step("Selection: right mouse button, copy on select", s_selection)

        # ============================================================= Connection
        async def s_keepalive(r):
            for ka in (1, 0):
                rl = Relay()
                tid = await session(f"ka {ka}", {"connection": {"f-ka": ka}}, port=rl.port)
                await pg.wait_for_timeout(1500)
                n = rl.count[0]
                await pg.wait_for_timeout(4500)
                S(r, "keepalive every second: packets on the idle line" if ka else "0 = off: the idle line stays silent", (rl.count[0] > n) == bool(ka), rl.count[0] - n)
                await close(tid)
            d = Telnetd(True)
            tid = await session("ka telnet", {"connection": {"f-ka": 1}}, port=d.port, proto="telnet")
            await pg.wait_for_timeout(3500)
            S(r, "telnet: NOP sent as keepalive", d.nops >= 2, d.nops)
            await close(tid)
        await W.step("Connection: seconds between keepalives, 0 = off", s_keepalive)

        async def s_line(r):
            rl = Relay()
            tid = await session("reconnect", {"connection": {"f-reconnect": True}}, port=rl.port)
            first = core.tabs.get(tid).connection_id
            rl.cut()
            await W.wait_text(tid, "auto-reconnect", 6)
            ok = False
            for _ in range(40):
                await pg.wait_for_timeout(250)
                t = core.tabs.get(tid)
                if t.status == "connected" and rl.accepted >= 2:
                    ok = True
                    break
            S(r, "line cut: reconnects by itself", ok, [first, core.tabs.get(tid).status, rl.accepted])
            got = await cmd(tid, "echo BACK_$((1+1))", "BACK_2")
            S(r, "and the terminal works again", "BACK_2" in got)
            await close(tid)
            for on in (True, False):
                tid = await session(f"nagle {on}", {"connection": {"f-nodelay": on}})
                v = core.tabs.get(tid).transport.client.get_transport().sock.getsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY)
                S(r, f"TCP_NODELAY {'set' if on else 'not set'} on the socket", bool(v) == on, v)
                await close(tid)
        await W.step("Connection: automatic reconnect, Nagle's algorithm", s_line)

        async def s_data(r):
            tid = await session("data", {"data": {"f-term": "vt220", "f-env": "DVS_SITE=ALPHA\nDVS_ROLE=primary = east"}})
            got = await cmd(tid, "echo \"[$TERM][$DVS_SITE][$DVS_ROLE][$(whoami)]\"", r"\]\n")
            S(r, "terminal type, both environment variables and the login name reach the server", "[vt220][ALPHA][primary = east][opsuser]" in got, got)
            await close(tid)
        await W.step("Data: login name, terminal type, environment variables", s_data)

        async def s_proxy(r):
            P = Proxies()
            auth = {"f-pxu": "proxyuser", "f-pxw": "pr0xy pass"}
            for k in ("socks4", "socks5", "http", "telnet"):
                extra = auth if k in ("socks5", "http") else {"f-pxu": "proxyuser"} if k == "socks4" else {"f-pxc": "connect %host %port\\n"}
                tid = await session(f"via {k}", {"proxy": {"f-pxt": k, "f-pxh": "127.0.0.1", "f-pxp": P.port[k], "f-pxl": True, **extra}}, shot=f"proxy_{k}" if k == "socks5" else None)
                got = await cmd(tid, "echo OVER_$((3+4))", "OVER_7")
                S(r, f"{k.upper()}: connected through the proxy", "OVER_7" in got and any(x[0] == k and x[2] == 2222 for x in P.seen), P.seen[-1:])
                await close(tid)
            S(r, "proxy user name sent", {x[0]: x[3] for x in P.seen} == {"socks4": "proxyuser", "socks5": "proxyuser", "http": "proxyuser", "telnet": ""}, P.seen)
            tid = await session("via cmd", {"proxy": {"f-pxt": "cmd", "f-pxl": True, "f-pxc": f"{sys.executable} {Path(__file__).resolve()} --relay %host %port"}})
            got = await cmd(tid, "echo OVER_$((3+5))", "OVER_8")
            S(r, "local proxy command carries the connection", "OVER_8" in got, got or core.tabs.get(tid).stream[-300:])
            await close(tid)
            n = len(P.seen)
            tid = await session("excluded", {"proxy": {"f-pxt": "socks4", "f-pxh": "127.0.0.1", "f-pxp": P.port["socks4"], "f-pxl": True, "f-pxx": "*.lab.example, 127.*"}})
            S(r, "excluded address connects directly", core.tabs.get(tid).status == "connected" and len(P.seen) == n, P.seen[n:])
            await close(tid)
            tid = await session("localhost off", {"proxy": {"f-pxt": "socks4", "f-pxh": "127.0.0.1", "f-pxp": P.port["socks4"], "f-pxl": False}})
            S(r, "local addresses skip the proxy unless ticked", core.tabs.get(tid).status == "connected" and len(P.seen) == n, P.seen[n:])
            await close(tid)
            for proto in ("telnet", "raw"):
                d = Telnetd(True)
                tid = await session(f"{proto} proxied", {"proxy": {"f-pxt": "socks5", "f-pxh": "127.0.0.1", "f-pxp": P.port["socks5"], "f-pxl": True, **auth}}, port=d.port, proto=proto)
                S(r, f"{proto} sessions use the proxy too", core.tabs.get(tid).status == "connected" and P.seen[-1][:3] == ("socks5", "127.0.0.1", d.port), P.seen[-1])
                await close(tid)
            await W.js("editSession({})")
            await fill({"session": {"f-host": "127.0.0.1", "f-port": 2222}, "proxy": {"f-pxt": "socks5", "f-pxh": "127.0.0.1", "f-pxp": P.port["socks5"], "f-pxl": True, **auth}})
            await pg.click("#f-pxtest")
            await pg.wait_for_function("/[✔✖]/.test(document.querySelector('#f-pxres').innerText)", timeout=15000)
            good = await pg.inner_text("#f-pxres")
            await pg.fill("#f-pxw", "wrong")
            await pg.click("#f-pxtest")
            await pg.wait_for_function("/✖/.test(document.querySelector('#f-pxres').innerText)", timeout=15000)
            S(r, "Test proxy now: ✔ with the right password, ✖ with a wrong one", "✔" in good, [good, await pg.inner_text("#f-pxres")])
            await W.close_modal()
        await W.step("Proxy: SOCKS4, SOCKS5, HTTP, Telnet, local command, exclusions, test button", s_proxy)

        async def s_jump(r):
            gw = await session("GATEWAY", port=2222, open_=False)
            tid = await session("behind gateway", {"proxy": {"f-jump": gw["id"]}}, host="localhost", port=2224)
            got = await cmd(tid, "echo $SSH_CONNECTION; echo done", r"\ndone")
            tr = core.tabs.get(tid).transport.client.get_transport()
            S(r, "connected to the target through the jump host's SSH channel", " 2224" in got and type(tr.sock).__name__ == "Channel", [got, type(tr.sock).__name__])
            await close(tid)
        await W.step("Proxy: SSH jump host", s_jump)

        # ============================================================= SSH
        async def s_comp(r):
            size = {}
            for on in (True, False):
                rl = Relay()
                tid = await session(f"comp {on}", {"ssh": {"f-comp": on}}, port=rl.port)
                n = rl.count[1]
                await cmd(tid, "yes 'the same line again and again and again' | head -6000 > /tmp/dvs_lines; stty -onlcr; cat /tmp/dvs_lines; stty onlcr; echo ALL''SENT", "ALLSENT", 25)
                size[on] = rl.count[1] - n
                algo = core.tabs.get(tid).transport.client.get_transport().remote_compression
                S(r, f"server and client agreed on {algo}", ("zlib" in algo) == on, algo)
                await close(tid)
            S(r, f"240 KB of text: {size[True] // 1024} KB on the wire with compression, {size[False] // 1024} KB without", size[True] * 2 < size[False] and size[False] > 200_000, size)
            await W.js("editSession({})")
            await pg.click(".overlay .ptree [data-mt=kex]")
            await pg.wait_for_timeout(600)
            t = [await pg.inner_text("#" + i) for i in ("f-akex", "f-acip", "f-amac")]
            tr = __import__("paramiko").Transport
            S(r, "algorithm pages list what is really offered", all(x in t[0] for x in list(tr._preferred_kex)[:2]) and "aes" in t[1] and "sha2" in t[2], t)
            await W.close_modal()
        await W.step("SSH: compression measured on the wire, algorithm lists", s_comp)

        async def s_auth(r):
            tid = await session("saved pw")
            S(r, "password saved in the session: no question asked", core.tabs.get(tid).status == "connected" and "password:" not in core.tabs.get(tid).stream)
            y = b"".join(f.read_bytes() for f in st.root.rglob("*") if f.is_file()).decode("latin-1")
            S(r, "the saved password is not readable in the file", PW not in y and "saved pw" in y)
            await close(tid)
            tid = await session("agent login", {"auth": {"f-auth": "agent", "f-pw": "", "f-savepw": False}})
            S(r, "SSH agent: logged in with the key held by the agent", core.tabs.get(tid).status == "connected" and "password:" not in core.tabs.get(tid).stream, core.tabs.get(tid).stream[-200:])
            await close(tid)
            for on in (True, False):
                tid = await session(f"agentfwd {on}", {"auth": {"f-agentfwd": on}})
                got = await cmd(tid, "ssh-add -l 2>&1; echo end", r"\nend", 8)
                S(r, f"agent forwarding {'on: the server can use the key' if on else 'off: no agent on the server'}", ("ED25519" in got) == on, got)
                await close(tid)
            iid = await W.js(f"post('/api/identities',{{name:'ops vault',username:'opsuser',auth:'password',password:{PW!r}}}).then(x=>x.id||x.identity?.id)")
            await W.js("api('/api/state').then(s=>{S.state.identities=s.identities})")
            iid = iid or await W.js("S.state.identities[0].id")
            tid = await session("vault login", {"data": {"f-username": ""}, "auth": {"f-pw": "", "f-savepw": False, "f-identity": iid}})
            S(r, "identity from the vault: user and password filled in", core.tabs.get(tid).status == "connected", core.tabs.get(tid).stream[-200:])
            await close(tid)
        await W.step("Auth: saved password, SSH agent, agent forwarding, vault identity", s_auth)

        async def s_hostkey(r):
            tid = await session("hostkey")
            await close(tid)
            kh = st.root / "known_hosts"
            good = kh.read_text()
            S(r, "new host key recorded on first connect", "[127.0.0.1]:2222" in good, good[:200])
            other = (FIX / "authorized_keys").read_text().splitlines()[0].split()
            kh.write_text("".join(f"{ln.split()[0]} {other[0]} {other[1]}\n" for ln in good.splitlines()))
            tid = await session("hostkey changed", ready=False)
            await W.wait_text(tid, "HOST KEY", 12)
            txt = core.tabs.get(tid).stream
            S(r, "changed host key: refused, with a clear warning", core.tabs.get(tid).status != "connected" and "HOST KEY MISMATCH" in txt, txt[-300:])
            kh.write_text(good)
            await close(tid)
        await W.step("Host keys: recorded, and a changed key is refused", s_hostkey)

        async def s_x11(r):
            xvfb = shutil.which("Xvfb") or ("/opt/X11/bin/Xvfb" if Path("/opt/X11/bin/Xvfb").exists() else None)
            if not xvfb:
                r["skip"] = True
                r["checks"] = []
                return
            xauth = shutil.which("xauth") or "/opt/X11/bin/xauth"
            num, af = 77, out / "Xauthority"
            af.unlink(missing_ok=True)
            subprocess.run([xauth, "-f", str(af), "add", f":{num}", "MIT-MAGIC-COOKIE-1", os.urandom(16).hex()], check=True, capture_output=True)
            srv = subprocess.Popen([xvfb, f":{num}", "-screen", "0", "800x600x24", "-auth", str(af)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            os.environ["XAUTHORITY"] = str(af)
            await pg.wait_for_timeout(2500)
            try:
                q = "PATH=$PATH:/opt/X11/bin xdpyinfo 2>&1 | grep -E 'dimensions|rror|unable|efused'; echo end"
                tid = await session("x11", {"x11": {"f-x11": True, "f-x11d": f"localhost:{num}"}})
                got = await cmd(tid, "echo D=$DISPLAY; " + q, r"\nend", 15)
                S(r, "a program on the server draws on this computer's X server, which checks the cookie", "800x600" in got and "D=" in got, got)
                await close(tid)
                tid = await session("x11 none", {"x11": {"f-x11": True, "f-x11d": "localhost:78"}})
                await cmd(tid, q, r"\nend", 15)
                S(r, "no X server running: said in the terminal", "no X server" in core.tabs.get(tid).stream, core.tabs.get(tid).stream[-300:])
                await close(tid)
            finally:
                srv.terminate()
        await W.step("X11 forwarding to an X server with cookie authentication", s_x11)

        async def s_tunnels(r):
            ip = subprocess.run("ipconfig getifaddr en0 || ipconfig getifaddr en1" if DARWIN else "hostname -I | awk '{print $1}'", shell=True, capture_output=True, text=True).stdout.split()
            ip = ip[0] if ip else None

            def reach(host, port):
                try:
                    s = socket.create_connection((host, port), 3)
                    s.settimeout(5)
                    d = s.recv(20)
                    s.close()
                    return d.startswith(b"SSH-")
                except OSError:
                    return False
            for on in (False, True):
                lp, rp = _free_port(), _free_port()
                await W.js("editSession({})")
                await fill({"session": {"f-name": f"tun {on}", "f-host": "127.0.0.1", "f-port": 2226}, "data": {"f-username": "opsuser"}, "auth": {"f-auth": "password", "f-pw": PW, "f-savepw": True}})
                await pg.click(".overlay .ptree [data-mt=tunnels]")
                for typ, port in (("L", lp), ("R", rp)):
                    await pg.click(f".overlay input[name=f-ttyp][value={typ}]")
                    await pg.fill("#f-tsp", str(port))
                    await pg.fill("#f-tdst", "127.0.0.1:2222")
                    await pg.click("#f-tadd")
                await fill({"tunnels": {"f-lall": on, "f-rall": on}})
                if on:
                    await pg.screenshot(path=str(W.shots / f"S{W.n:02d}a_tunnels_page.png"))
                old = set(core.tabs.tabs)
                await pg.click(".overlay .mf >> text=Open")
                await pg.wait_for_timeout(2500)
                tid = (set(core.tabs.tabs) - old).pop()
                res = await loop.run_in_executor(None, lambda: [reach(h, q) for q in (lp, rp) for h in ("127.0.0.1", ip) if h])
                want = [True, on, True, on] if ip else [True, True]
                S(r, f"local and remote port, other hosts {'allowed' if on else 'not allowed'}: loopback yes, network address {'yes' if on else 'no'}", res == want, [ip, res, core.tabs.get(tid).stream[-200:]])
                await close(tid)
        await W.step("Tunnels: local and remote ports, connections from other hosts", s_tunnels)

        async def s_automation(r):
            tid = await session("auto", {"automation": {"f-logon": "\\$ $ => PROMPT_SEEN=yes\\r\n\\$ $ => echo GOT_$PROMPT_SEEN\\r", "f-startup": "cd /tmp\necho IN_$PWD"}})
            await W.wait_text(tid, "IN_/", 10)
            txt = core.tabs.get(tid).stream
            S(r, "logon actions wait for the prompt, then type", "GOT_yes" in txt, txt[-300:])
            S(r, "remote commands run in order after login", re.search(r"IN_(/private)?/tmp", txt), txt[-300:])
            await close(tid)
        await W.step("Automation: logon actions and remote commands", s_automation)

        # ============================================================= Serial / raw / local
        async def s_serial(r):
            import termios
            import tty
            m, sl = os.openpty()
            tty.setraw(sl)
            tid = await session("CONSOLE", {"serial": {"f-sport": os.ttyname(sl), "f-baud": 9600, "f-dbits": 7, "f-parity": "E", "f-sbits": "2", "f-flow": "xon"}}, proto="serial", shot="serial_page")
            t = core.tabs.get(tid)
            S(r, "serial line opened", t.status == "connected", t.stream[-200:])
            ser = t.transport.ser
            S(r, "speed, data bits, parity, stop bits and flow control handed to the port", (ser.baudrate, ser.bytesize, ser.parity, ser.stopbits, ser.xonxoff, ser.rtscts) == (9600, 7, "E", 2, True, False), ser)
            a = termios.tcgetattr(sl)
            S(r, "the line itself runs at 9600 baud", a[4] == a[5] == termios.B9600, a[4:6])
            os.write(m, b"router> ")
            await W.wait_text(tid, "router>", 5)
            await W.type_term("show clock\n")
            await pg.wait_for_timeout(500)
            got = os.read(m, 200)
            S(r, "both directions work", "router>" in core.tabs.get(tid).stream and got == b"show clock\r", got)
            await close(tid)
        await W.step("Serial: line, speed, data bits, parity, stop bits, flow control", s_serial)

        async def s_raw(r):
            got = []

            def http(c):
                got.append(line(c, b"\r\n\r\n"))
                c.sendall(b"HTTP/1.0 200 OK\r\n\r\nRAW_ANSWER\r\n")
            tid = await session("raw web", port=Server(http).port, proto="raw")
            await W.type_term("GET /healtj\bh HTTP/1.0\n\n")
            await W.wait_text(tid, "RAW_ANSWER", 6)
            S(r, "HTTP typed by hand into a raw connection is answered", "RAW_ANSWER" in core.tabs.get(tid).stream and got == [b"GET /health HTTP/1.0\r\n\r\n"], got)
            S(r, "typed text is visible (local echo auto)", "GET /health HTTP/1.0" in W.lines(tid), W.lines(tid))
            await close(tid)
            d = Telnetd(True)
            tid = await session("tel", {"data": {"f-term": "vt100"}, "window": {"f-cols": 90, "f-rows": 25}}, port=d.port, proto="telnet")
            S(r, "telnet: terminal type and window size negotiated", d.ttype.lower() == "vt100" and d.naws == (90, 25), [d.ttype, d.naws])
            await close(tid)
        await W.step("Telnet and Raw TCP", s_raw)

        async def s_local(r):
            tid = await session("local", {"localsh": {"f-shell": "/bin/bash"}, "data": {"f-env": "DVS_LOCAL=here"}}, proto="local")
            got = await cmd(tid, "echo \"[$BASH_VERSION][$DVS_LOCAL]\"", r"\]\n?\r?")
            S(r, "chosen shell and environment used", re.search(r"\[\d+\.\d+.*\]\[here\]", got), got)
            await close(tid)
        await W.step("Local shell: shell and environment", s_local)

        # ============================================================= live change + import
        async def s_live(r):
            tid = await session("live")
            await W.js(f"tabSettings(S.tabs.get('{tid}'))")
            await pg.wait_for_selector("#f-fs", state="attached")
            await fill({"appearance": {"f-fs": 18}, "keyboard": {"f-bs": "ctrl-h"}, "translation": {"f-enc": "latin-1"}, "window": {"f-wt": "Changed live"}, "colours": {"f-tt": "dracula"}})
            await pg.click(".overlay .mf >> text=Apply")
            await pg.wait_for_timeout(700)
            S(r, "font size, colours and title change at once", await opt(tid, "fontSize") == 18 and (await opt(tid, "theme.background")).lower() == "#282a36" and core.tabs.get(tid).title == "Changed live")
            got = await cmd(tid, "printf 'LIVE:\\351:\\n'", r"\nLIVE:")
            S(r, "character set changes on the open connection", "LIVE:é:" in got, got)
            await close(tid)
        await W.step("Change Settings on an open session", s_live)

        async def s_reg(r):
            v = {"HostName": "opsuser@127.0.0.1", "PortNumber": 2222, "Protocol": "ssh", "Compression": 1, "TerminalType": "vt220", "Environment": "DVS_SITE=BRAVO,DVS_ROLE=standby,",
                 "LFImpliesCR": 1, "LocalEcho": 0, "BackspaceIsDelete": 0, "LineCodePage": "ISO-8859-1:1998 (Latin-1, West Europe)", "WarnOnClose": 0, "TCPNoDelay": 0, "ScrollbackLines": 50000,
                 "WinTitle": "Bravo from PuTTY", "Beep": 2, "CloseOnExit": 2, "LogType": 2, "CurType": 2, "X11Forward": 1, "X11Display": "localhost:3", "AgentFwd": 1, "PingIntervalSecs": 25, "RemoteCommand": "echo FROM_REG"}
            ser = {"Protocol": "serial", "SerialLine": "COM7", "SerialSpeed": 19200, "SerialDataBits": 7, "SerialParity": 1, "SerialStopHalfbits": 4, "SerialFlowControl": 2}

            def block(n, d):
                return f"\r\n[HKEY_CURRENT_USER\\Software\\SimonTatham\\PuTTY\\Sessions\\{n}]\r\n" + "".join(f'"{k}"=' + (f"dword:{x:08x}" if isinstance(x, int) else f'"{x}"') + "\r\n" for k, x in d.items())
            reg = out / "all_settings.reg"
            reg.write_bytes(("Windows Registry Editor Version 5.00\r\n" + block("BRAVO%20full", v) + block("SWITCH%20console", ser)).encode("utf-16"))
            await W.js("tool('import')")
            await pg.set_input_files("#imp-file", str(reg))
            await pg.wait_for_function("document.querySelectorAll('#imp-res > div').length >= 1", timeout=15000)
            await W.js("document.querySelectorAll('#modal-root .overlay').forEach(x=>x.remove())")
            s = st.find_session("BRAVO full")
            want = {"compression": True, "term_type": "vt220", "env": {"DVS_SITE": "BRAVO", "DVS_ROLE": "standby"}, "convert_eol": True, "local_echo": "on", "backspace": "ctrl-h", "encoding": "latin-1", "confirm_close": "off",
                    "tcp_nodelay": False, "scrollback": 50000, "window_title": "Bravo from PuTTY", "bell": "visual", "close_on_exit": "always", "log_session": True, "cursor_style": "bar", "x11": True, "x11_display": "localhost:3",
                    "agent_forward": True, "keepalive": 25, "startup_commands": "echo FROM_REG"}
            bad = {k: s.get(k) for k in want if s.get(k) != want[k]}
            S(r, f"all {len(want)} settings of a PuTTY session survive the import", not bad, bad)
            c = st.find_session("SWITCH console")
            got = [c.get(k) for k in ("serial_port", "baud", "data_bits", "parity", "stop_bits", "flow_control")]
            S(r, "serial settings too", got == ["COM7", 19200, 7, "O", 2, "rts"], got)
            await W.js(f"editSession(findSession('{s['id']}'))")
            await fill({"auth": {"f-pw": PW, "f-savepw": True}, "x11": {"f-x11": False}, "terminal": {"f-lecho": ""}})
            old = set(core.tabs.tabs)
            await pg.click(".overlay .mf >> text=Open")
            await pg.wait_for_timeout(2500)
            tid = (set(core.tabs.tabs) - old).pop()
            await W.wait_text(tid, "FROM_REG", 8)
            got = await cmd(tid, "echo \"<$TERM/$DVS_SITE/$DVS_ROLE>\"", r">\n")
            S(r, "and work when it is opened", "<vt220/BRAVO/standby>" in got, got)
            await close(tid)
        await W.step("Import of a PuTTY session with every setting changed", s_reg)
        await b.close()
    stop()
    subprocess.run(["kill", agent_pid])
    res = {"title": f"DVSynq {__version__}: every PuTTY setting on real connections", "steps": W.steps, "page_errors": errors,
           "counts": {k: sum(1 for s in W.steps if s["status"] == k) for k in ("PASS", "FAIL", "SKIP")},
           "started": time.strftime("%Y-%m-%d %H:%M:%S"), "platform": sys.platform}
    await evidence_shots(W.steps, W.shots, res["title"])
    (out / "ui_results.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(f"\nPUTTY SETTINGS: {res['counts']}  page errors: {len(errors)}")
    return res


def relay(host, port):
    """The local proxy command: standard input and output <-> TCP, like nc."""
    s = socket.create_connection((host, int(port)))

    def up():
        while d := os.read(0, 65536):
            s.sendall(d)
        s.shutdown(socket.SHUT_WR)
    threading.Thread(target=up, daemon=True).start()
    while d := s.recv(65536):
        os.write(1, d)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--relay"]:
        relay(*sys.argv[2:4])
        sys.exit()
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="putty_out")
    res = asyncio.run(run(Path(ap.parse_args().out)))
    sys.exit(1 if res['counts']['FAIL'] or res['page_errors'] else 0)
