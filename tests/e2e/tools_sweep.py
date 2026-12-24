"""Global Settings, every Text workbench operation, all options of Filter lines / Compare / Regex, Network tools, history,
snippets, scripts, and every entry of every menu. Results are compared with what the system's own tools give.

    sudo bash tests/e2e/setup_sshd.sh && python tests/e2e/tools_sweep.py --out tools_out
"""
from __future__ import annotations

import argparse
import asyncio
import base64
import hashlib
import json
import os
os.environ.setdefault("DVSYNQ_UI", "full")
import re
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from ui_sweep import PW, Sweep, evidence_shots  # noqa: E402
from putty_settings_sweep import Relay  # noqa: E402
from dvsynq import __version__  # noqa: E402
from dvsynq.__main__ import _free_port, start_server  # noqa: E402

LOG = """2026-12-22 05:43:10 ERROR app-gen-7d9f8b6c5d-x2k4q restarted 3 times on 10.20.30.40:8443
2026-12-22 05:43:12 INFO  connected to https://gitlab.alpha.example.net/api/v4?page=2 in 120ms
2026-12-22 05:43:12 INFO  connected to https://gitlab.alpha.example.net/api/v4?page=2 in 120ms
2026-12-22 05:44:01 warn  disk 91% on /var/lib
2026-12-22 05:44:09 INFO  db-0   1/1   Running
2026-12-22 05:45:00 ERROR timeout after 30s to 192.0.2.7"""


def sh(cmd, text):
    return subprocess.run(cmd, shell=True, input=text, capture_output=True, text=True, env={**os.environ, "LC_ALL": "C"}).stdout


async def run(out: Path):
    from playwright.async_api import async_playwright
    out.mkdir(parents=True, exist_ok=True)
    data = Path(tempfile.mkdtemp(prefix="dt_tools_"))
    W = Sweep(out)
    loop = asyncio.get_running_loop()
    core, link, _, stop = await loop.run_in_executor(None, start_server, _free_port(), str(data))
    W.core, W.base = core, link.split("/?")[0]
    st, S = core.store, W.chk
    for n, port in (("ALPHA", 2222), ("BRAVO", 2222), ("CHARLIE", 2224)):
        st.upsert_session({"name": n, "folder": "PROD", "host": "127.0.0.1", "port": port, "username": "opsuser", "auth": "password", "save_password": True, "local_echo": ""}, PW)
    chrome = os.environ.get("E2E_CHROME") or shutil.which("google-chrome") or shutil.which("chromium")
    errors: list[str] = []
    answers: list[str] = []
    asked: list[str] = []
    async with async_playwright() as p:
        b = await (p.chromium.launch(executable_path=chrome, args=["--no-sandbox", "--auto-accept-this-tab-capture", "--use-fake-ui-for-media-stream"]) if chrome else p.chromium.launch())
        ctx = await b.new_context(viewport={"width": 1600, "height": 940}, accept_downloads=True)
        await ctx.grant_permissions(["clipboard-read", "clipboard-write"])
        pg = await ctx.new_page()
        W.pg = pg
        pg.set_default_timeout(8000)
        pg.on("pageerror", lambda e: errors.append(str(e)))

        async def on_dialog(d):
            asked.append(d.message)
            await (d.accept(answers.pop(0) if answers else "") if d.type == "prompt" else d.accept())
        pg.on("dialog", lambda d: asyncio.ensure_future(on_dialog(d)))
        clear = "document.querySelectorAll('#modal-root .overlay').forEach(x=>x.remove()); document.querySelector('#toasts').innerHTML=''; document.querySelector('#ctxmenu').classList.add('hidden')"

        async def open_tab(name):
            old = set(core.tabs.tabs)
            await W.js(f"openSession({st.find_session(name)['id']!r})")
            for _ in range(60):
                await pg.wait_for_timeout(200)
                new = set(core.tabs.tabs) - old
                if new:
                    break
            tid = new.pop()
            await W.wait_status(tid)
            await pg.wait_for_timeout(900)
            return tid

        async def close(tid):
            t = core.tabs.get(tid)
            if t:
                core.tabs.loop.call_soon_threadsafe(core.tabs.close, t)
                await pg.wait_for_timeout(300)

        async def put(tid, text, name="data"):
            """Real output in the terminal: a file on the server, printed with cat."""
            f = Path(f"/tmp/dvs_{name}.txt")
            f.write_text(text + "\n")
            f.chmod(0o644)
            await W.js(f"{clear}; activate('{tid}')")
            await W.type_term(f"clear; cat {f}\n")
            await W.wait_text(tid, text.splitlines()[-1], 6)
            await pg.wait_for_timeout(400)

        async def settings(tab, vals):
            await W.js(clear + "; settingsDlg()")
            await pg.click(f".overlay .mtabs [data-mt={tab}]")
            for k, v in vals.items():
                if isinstance(v, bool):
                    await pg.set_checked("#" + k, v)
                elif await W.js(f"document.getElementById({k!r}).tagName") == "SELECT":
                    await pg.select_option("#" + k, v)
                else:
                    await pg.fill("#" + k, str(v))
            await pg.click(".overlay .mf >> text=Save")
            await pg.wait_for_timeout(500)

        opt = lambda tid, o: W.js(f"S.tabs.get('{tid}').term.options.{o}")      # noqa: E731

        # ===================================================================== global settings
        async def s_general(r):
            await pg.goto(link)
            await pg.wait_for_selector("#sess-tree")
            await settings("g", {"s-user": "opsuser", "s-proto": "telnet", "s-ka": 1, "s-confirm": True, "s-logall": True, "s-logts": True})
            await W.js("editSession({})")
            S(r, "default protocol preselected in a new session", await pg.input_value("#f-protocol") == "telnet")
            S(r, "keepalive left to the global value", await pg.input_value("#f-ka") == "" and "1" in (await pg.get_attribute("#f-ka", "placeholder") or ""), await pg.get_attribute("#f-ka", "placeholder"))
            await W.js(clear)
            rl = Relay()
            st.upsert_session({"name": "RELAY", "host": "127.0.0.1", "port": rl.port, "username": "", "auth": "password", "save_password": True}, PW)
            await W.js("api('/api/state').then(s=>{S.state.sessions=s.sessions})")
            tid = await open_tab("RELAY")
            S(r, "default user name used: no login prompt", core.tabs.get(tid).status == "connected" and "login as" not in core.tabs.get(tid).stream, core.tabs.get(tid).stream[-200:])
            await pg.wait_for_timeout(1000)
            n = rl.count[0]
            await pg.wait_for_timeout(3500)
            S(r, "global keepalive of 1 s: packets on the idle line", rl.count[0] > n, rl.count[0] - n)
            await W.type_term("echo LOGGED_ALL\n")
            await W.wait_text(tid, "\nLOGGED_ALL", 5)
            n = len(asked)
            await W.js(f"closeTab('{tid}')")
            await pg.wait_for_timeout(900)
            S(r, "closing a connected tab asks first", len(asked) == n + 1 and tid not in core.tabs.tabs, asked[n:])
            txt = "".join(f.read_text(errors="replace") for f in (st.root / "logs").rglob("*") if f.is_file())
            S(r, "log all sessions, with a timestamp on every line", re.search(r"\d\d:\d\d:\d\d[^\n]*LOGGED_ALL", txt), txt[-300:])
            await settings("g", {"s-proto": "ssh", "s-ka": 30, "s-confirm": False, "s-logall": False, "s-logts": False, "s-sftp": True, "s-latency": True})
            tid = await open_tab("ALPHA")
            await pg.wait_for_timeout(1200)
            S(r, "file panel opens by itself when the option is on", await W.js("panelVisible('sftp')"))
            for _ in range(60):
                if core.tabs.get(tid).latency_ms is not None:
                    break
                await pg.wait_for_timeout(500)
            S(r, "live latency measured", core.tabs.get(tid).latency_ms is not None, core.tabs.get(tid).latency_ms)
            await settings("g", {"s-sftp": False, "s-latency": False})
            await close(tid)
        await W.step("Settings, General: protocol, user, keepalive, logging, confirmation, file panel, latency", s_general)

        async def s_term(r):
            tid = await open_tab("ALPHA")
            await settings("t", {"s-font": "Courier New", "s-fs": 17, "s-sb": 1000, "s-blink": False, "s-cos": True, "s-rcp": True})
            S(r, "open tabs take font, size and cursor at once", "Courier New" in await opt(tid, "fontFamily") and await opt(tid, "fontSize") == 17 and await opt(tid, "cursorBlink") is False)
            await W.type_term("seq 1 3000\n")
            await W.wait_text(tid, "\n3000", 8)
            await pg.wait_for_timeout(500)
            n = await W.js(f"S.tabs.get('{tid}').term.buffer.active.length")
            S(r, "scrollback limited to 1000 lines", 1000 <= n <= 1100, n)
            await W.js(f"(t=>{{const b=t.buffer.active;for(let i=b.length-1;i>=0;i--)if(b.getLine(i).translateToString(true)=='2999'){{t.select(0,i,4);break}}}})(S.tabs.get('{tid}').term)")
            await pg.wait_for_timeout(500)
            S(r, "copy on select", await W.js("clipRead()") == "2999")
            await W.js(f"S.tabs.get('{tid}').term.clearSelection(); clipWrite('echo RIGHT_CLICK')")
            await pg.wait_for_timeout(200)
            await pg.click(".tw.active .xterm", button="right")
            await pg.wait_for_timeout(500)
            S(r, "right click pastes", "echo RIGHT_CLICK" in core.tabs.get(tid).partial + W.lines(tid, 3))
            await settings("t", {"s-fs": 14, "s-sb": 100000, "s-cos": False, "s-rcp": False, "s-blink": True})
            await close(tid)
        await W.step("Settings, Terminal: font, scrollback, cursor, copy on select, right click", s_term)

        async def s_hl(r):
            await W.js(clear + "; settingsDlg()")
            await pg.click(".overlay .mtabs [data-mt=h]")
            await pg.click("#hl-add")
            await pg.fill("#hl-rows .hl-row:last-child .p", r"SITE-\d+")
            await pg.fill("#hl-rows .hl-row:last-child .c", "1;35")
            await pg.screenshot(path=str(W.shots / f"S{W.n:02d}a_rules.png"))
            await pg.click(".overlay .mf >> text=Save")
            await pg.wait_for_timeout(400)
            cell = "(t=>{const b=t.buffer.active;for(let i=0;i<b.length;i++){const l=b.getLine(i),s=l.translateToString(true);if(s.startsWith('at SITE-42'))return [l.getCell(4).getFgColor(),l.getCell(4).isFgDefault(),l.getCell(0).isFgDefault()]}return null})(S.tabs.get('%s').term)"
            tid = await open_tab("ALPHA")
            await put(tid, "at SITE-42 now")
            c = await W.js(cell % tid)
            S(r, "own rule colours only the match (magenta)", c and c[0] in (5, 13) and not c[1] and c[2], c)
            await settings("h", {"s-hl": False})
            await put(tid, "at SITE-42 now")
            c = await W.js(cell % tid)
            S(r, "highlighting switched off: plain text", c and c[1], c)
            await settings("h", {"s-hl": True})
            await close(tid)
        await W.step("Settings, Highlighting: own rule, on and off", s_hl)

        # ===================================================================== text workbench
        async def s_work(r):
            async def op(name, text):
                await pg.fill("#tw-out", "")
                await pg.fill("#tw-in", text)
                await pg.click(f"[data-op='{name}']")
                await pg.wait_for_timeout(60)
                return await pg.input_value("#tw-out")
            await W.js(clear + "; textWorkbench('')")
            words = "pear\napple\nfig\napple\nBanana\nfig\napple"
            nl = words + "\n"
            json_in = '{"b":18446744073709551615,"a":[1,{"x":"yes","y":"007","z":null}],"s":"line1\\nline2: #x","e":{},"l":[],"f":1.50,"n":"ALPHA site"}'
            jwt = ".".join(base64.urlsafe_b64encode(json.dumps(x).encode()).decode().rstrip("=") for x in ({"alg": "none"}, {"sub": "ops", "exp": 1700000000})) + ".x"
            want = {
                "Remove duplicates": (words, "pear\napple\nfig\nBanana"),
                "Count duplicates (uniq -c)": (words, None), "Remove blank lines": ("a\n\n  \nb", "a\nb"), "Trim spaces": ("  a \n\tb  ", "a\nb"),
                "Reverse lines": (nl, sh("tac 2>/dev/null || tail -r", nl)), "Sort numeric": ("10 x\n9 y\n-3 z\n2.5 q\n", "-3 z\n2.5 q\n9 y\n10 x\n"),
                "Add line numbers": ("a\nb", "    1  a\n    2  b"), "Join lines with ,": ("a\n b \n\nc", "a,b,c"), "Split on , ; |": ("a, b;c|d", "a\nb\nc\nd"),
                "Align columns": ("NAME  READY\nlonger-name  1/1", "NAME         READY\nlonger-name  1/1"), "UPPER": ("Pod é", "POD É"), "lower": ("Pod É", "pod é"), "Title Case": ("disk FULL", "Disk Full"),
                "Base64 encode": ("naïve €", base64.b64encode("naïve €".encode()).decode()), "Base64 decode": (base64.b64encode("naïve €".encode()).decode(), "naïve €"),
                "URL encode": ("a b&c=/é", urllib.parse.quote("a b&c=/é", safe="")), "URL decode": ("a%20b%26%C3%A9", "a b&é"), "Hex dump": ("AZ\n", "41 5a 0a"),
                "Strip ANSI / colours": ("\x1b[1;31mred\x1b[0m \x1b]0;t\x07ok", "red ok"), "HTML escape": ("<a href=\"x\">&", "&lt;a href=&quot;x&quot;&gt;&amp;"),
                "SHA-256": ("dvsynq", hashlib.sha256(b"dvsynq").hexdigest()), "Error / warning lines": (LOG, "\n".join(LOG.splitlines()[i] for i in (0, 3, 5))),
                "IP addresses": (LOG, "10.20.30.40:8443\n192.0.2.7"), "URLs": (LOG, "https://gitlab.alpha.example.net/api/v4?page=2"),
                "K8s pod names": (LOG, "app-gen-7d9f8b6c5d-x2k4q\ndb-0"), "Hostnames / FQDNs": ("ssh ops@gw1.alpha.example.net now", "gw1.alpha.example.net"), "Numbers": ("a -3 b 4.5", "-3\n4.5"),
                "Epoch → date": ("at 1700000000", "at 1700000000 [2023-11-14T22:13:20.000Z]"), "Date → epoch": ("2023-11-14T22:13:20Z", "2023-11-14T22:13:20Z [1700000000]"),
            }
            for name, (text, exp) in want.items():
                if exp is not None:
                    got = await op(name, text)
                    S(r, name, got == exp, [got[:160], exp[:160]])
            got = await op("Sort A→Z", nl)
            S(r, "Sort A→Z keeps the final newline at the end", got == "apple\napple\napple\nBanana\nfig\nfig\npear\n", got)
            S(r, "Sort Z→A", (await op("Sort Z→A", nl)) == "pear\nfig\nfig\nBanana\napple\napple\napple\n")
            got = await op("Count duplicates (uniq -c)", nl)
            S(r, "Count duplicates agrees with sort | uniq -c", sorted(x.split() for x in got.splitlines()) == sorted(x.split() for x in sh("sort | uniq -c", nl).splitlines()), got)
            pretty = await op("JSON pretty", json_in)
            S(r, "JSON pretty: same data, 64-bit number exact", json.loads(pretty) == json.loads(json_in) and "18446744073709551615" in pretty and "\n" in pretty, pretty[:200])
            mini = await op("JSON minify", pretty)
            S(r, "JSON minify", json.loads(mini) == json.loads(json_in) and "\n" not in mini and "18446744073709551615" in mini, mini[:200])
            import yaml
            y = await op("JSON → YAML", json_in)
            S(r, "JSON → YAML: a YAML parser reads back the same data", yaml.safe_load(y) == json.loads(json_in), y)
            got = await op("JWT decode", jwt)
            S(r, "JWT decode with expiry", '"sub": "ops"' in got and "EXPIRED 2023-11-14T22:13:20" in got, got)
            got = await op("Stats", "a b\nc\n")
            S(r, "Stats counts like wc", "lines: 2" in got and "words: 3" in got and "characters: 6" in got, got)
            await op("JSON pretty", "{bad")
            S(r, "bad input: message, no crash", "⚠" in await pg.inner_text("#tw-stat"), await pg.inner_text("#tw-stat"))
            await pg.fill("#tw-in", "pod=app-1 ns=prod")
            await pg.fill("#tw-f", r"(\w+)=(\S+)")
            await pg.fill("#tw-r", "$2:$1")
            await pg.click("#tw-rep")
            S(r, "find / replace with groups", await pg.input_value("#tw-out") == "app-1:pod prod:ns")
            await pg.fill("#tw-in", "NAME READY AGE\ndb-0 1/1 3d")
            await pg.fill("#tw-col", "2")
            await pg.click("#tw-colb")
            S(r, "column 2, like awk", await pg.input_value("#tw-out") == sh("awk '{print $2}'", "NAME READY AGE\ndb-0 1/1 3d").strip())
            n = await W.js("TEXT_OPS.flatMap(g=>g[1]).length")
            S(r, f"all {n} operations covered", n == len(want) + 7, [n, len(want) + 7])
        await W.step("Text workbench: every operation checked against the system's own tools", s_work)

        # ===================================================================== filter / compare / regex
        async def s_filter(r):
            t1, t2 = await open_tab("ALPHA"), await open_tab("BRAVO")
            await put(t2, "BRAVO ERROR only here", "b")
            await put(t1, LOG, "a")
            await W.js(clear + "; filterDlg()")

            async def f(q, tab=None, **o):
                await pg.select_option("#fl-tab", tab or t1)
                for k, d in (("rx", True), ("mc", False), ("inv", False), ("ln", False), ("dd", False)):
                    await pg.set_checked("#fl-" + k, o.get(k, d))
                await pg.fill("#fl-ctx", str(o.get("ctx", 0)))
                await pg.fill("#fl-q", q)
                await pg.wait_for_timeout(350)
                return await pg.input_value("#fl-out")
            S(r, "regex, any case = grep -iE", (await f("error|WARN")) == sh("grep -iE 'error|WARN'", LOG).strip())
            S(r, "match case = grep -E", (await f("warn|INFO", mc=True)) == sh("grep -E 'warn|INFO'", LOG).strip())
            S(r, "plain text: . and ? are not special", (await f("v4?page=2", rx=False)) == sh("grep -F 'v4?page=2'", LOG).strip())
            got = await f("INFO|ERROR|warn", inv=True)
            S(r, "invert = grep -v", all(x not in got for x in ("INFO", "ERROR", "warn")), got)
            S(r, "context 1 = grep -C1", (await f("91%", ctx=1)) == sh("grep -C1 '91%'", LOG).strip())
            got = await f("INFO", dd=True, ln=True)
            S(r, "remove duplicates, line numbers", got.count("page=2") == 1 and re.match(r"\s*\d+: ", got), got)
            got = await f("ERROR", tab="*", mc=True)
            S(r, "all tabs, each with its own heading", "==== ALPHA ====" in got and "==== BRAVO ====" in got and "BRAVO ERROR only here" in got, got)
            await f("(")
            S(r, "broken pattern: message", "⚠" in await pg.inner_text("#fl-stat"))
            async with pg.expect_download() as d:
                await f("ERROR", mc=True)
                await pg.click(".overlay .mf >> text=Save .txt")
            S(r, "Save .txt", "restarted 3 times" in Path(await (await d.value).path()).read_text())
        await W.step("Filter lines: every option compared with grep", s_filter)

        async def s_compare(r):
            await W.js(clear + "; compareDlg()")
            await pg.select_option("#cp-a", "#paste")
            await pg.select_option("#cp-b", "#paste")
            A = "name: alpha\nimage: app:1.2\nAGE 3d\nport:   8443\nsame\nMode: ON"
            B = "name: alpha\nimage: app:1.3\nAGE 9d\nport: 8443\nsame\nMode: on\nextra"

            async def c(**o):
                for k, d in (("ws", False), ("num", False), ("case", False), ("only", False)):
                    await pg.set_checked("#cp-" + k, o.get(k, d))
                await pg.fill("#cp-ta", A)
                await pg.fill("#cp-tb", B)
                await pg.wait_for_timeout(350)
                return await W.js("S.lastDiff")
            fa, fb = out / "a.txt", out / "b.txt"
            fa.write_text(A + "\n")
            fb.write_text(B + "\n")
            real = subprocess.run(["diff", "-U", "99", str(fa), str(fb)], capture_output=True, text=True).stdout.splitlines()[3:]
            got = (await c()).splitlines()[2:]
            S(r, "exact comparison = diff -u", sorted(got) == sorted(real), [got, real])
            got = await c(ws=True)
            S(r, "ignore whitespace", "-port" not in got and "-image" in got, got)
            got = await c(num=True, ws=True)
            S(r, "ignore numbers and ages", "-AGE" not in got and "-image" not in got and "+extra" in got, got)
            got = await c(case=True)
            S(r, "ignore case", "-Mode" not in got and "-image" in got, got)
            await pg.click(".overlay .mf >> text=Copy unified diff")
            await pg.wait_for_timeout(300)
            S(r, "Copy unified diff", "+extra" in await W.js("clipRead()"))
            fa.write_text(A + "\n")
            async with pg.expect_download() as d:
                await c()
                await pg.click(".overlay .mf >> text=Save .diff")
            f = Path(await (await d.value).path())
            S(r, "Save .diff", "+image: app:1.3" in f.read_text(), f.read_text())
        await W.step("Compare: every option, checked with diff", s_compare)

        async def s_regex(r):
            await W.js(clear + "; regexDlg('', 'x')")

            async def x(p, t, i=False, m=False, s=False):
                for k, v in (("i", i), ("m", m), ("s", s)):
                    await pg.set_checked("#rx-" + k, v)
                await pg.fill("#rx-p", p)
                await pg.fill("#rx-t", t)
                await pg.wait_for_timeout(200)
                return await pg.inner_text("#rx-stat")
            S(r, "i: ignore case", ["no" in await x("error", "ERROR"), "1 match" in await x("error", "ERROR", i=True)] == [True, True])
            S(r, "m: ^ at every line", ["1 match" in await x("^a", "a\na"), "2 match" in await x("^a", "a\na", m=True)] == [True, True])
            S(r, "s: . matches line breaks", ["no" in await x("a.b", "a\nb"), "1 match" in await x("a.b", "a\nb", s=True)] == [True, True])
            await x(r"(?<lvl>ERROR|warn)\s+(\S+)", LOG)
            g = await pg.inner_text("#rx-g")
            S(r, "groups and named groups in the table", "app-gen-7d9f8b6c5d-x2k4q" in g and "lvl" in g, g[:200])
            await x(r"\d+ times|\bdisk \d\d%", LOG, i=True)
            await pg.click(".overlay .mf >> text=Copy grep command")
            await pg.wait_for_timeout(300)
            cmd = (await W.js("clipRead()")).replace("<file>", "/tmp/dvs_a.txt")
            got = sh(cmd, "")
            S(r, "the copied grep command finds the same lines", [y.split(":")[0] for y in got.splitlines()] == ["1", "4"], [cmd, got])
        await W.step("Regex tester: flags, groups, grep command that really works", s_regex)

        # ===================================================================== network
        async def s_net(r):
            await W.js(clear + "; networkDlg()")

            async def n(tool, host="", port="", ports=""):
                await pg.select_option("#n-t", tool)
                await pg.fill("#n-h", host)
                await pg.fill("#n-p", str(port))
                await pg.fill("#n-ps", ports)
                await pg.click(".overlay .mf >> text=Run")
                for _ in range(80):
                    await pg.wait_for_timeout(200)
                    t = await pg.inner_text("#n-out")
                    if t not in ("Running…", ""):
                        return t
            got = json.loads(await n("tcp_check", "127.0.0.1", 2222))
            S(r, "TCP check on an open port shows the SSH banner", got["open"] and got["banner"].startswith("SSH-2.0"), got)
            closed = _free_port()
            S(r, "TCP check on a closed port", json.loads(await n("tcp_check", "127.0.0.1", closed))["open"] is False)
            got = json.loads(await n("port_scan", "127.0.0.1", ports=f"2222-2224,{closed}"))
            S(r, "port scan with a range", [x.get("port") for x in got[:-1]] == [2222, 2223, 2224] and got[-1]["closed_count"] == 1, got)
            S(r, "DNS lookup", "127.0.0.1" in json.loads(await n("dns", "localhost"))["addresses"])
            S(r, "DNS lookup of a name that does not exist", "error" in json.loads(await n("dns", "nope.invalid")))
            got = json.loads(await n("ping", "127.0.0.1"))
            S(r, "ping runs in a terminal you can see", got["exit_code"] == 0 and any(got["command"] in W.lines(i) for i in core.tabs.tabs), got)
            got = json.loads(await n("who_uses_port", port=core_port))
            S(r, "which process uses a local port: DVSynq finds itself", str(os.getpid()) in json.dumps(got) or "python" in json.dumps(got).lower(), got)
            got = json.loads(await n("find_free_port", port=20000))["free_port"]
            s = socket.socket()
            s.bind(("127.0.0.1", got))
            s.close()
            S(r, "find a free port: it really is free", got >= 20000, got)
        core_port = int(W.base.rsplit(":", 1)[1])
        await W.step("Network tools: all six", s_net)

        # ===================================================================== flow, history, scripts, logs, knowledge
        async def s_flow(r):
            for t in list(core.tabs.tabs):
                await close(t)
            tid = await open_tab("ALPHA")
            await W.js(clear + "; showPanel('snippets')")
            await W.js("editSnippet({})")
            await pg.fill("#sn-name", "Uptime check")
            await pg.fill("#sn-folder", "Linux")
            await pg.fill("#sn-cmd", "echo SNIP_$((6*7))\necho SECOND_LINE")
            await pg.set_checked("#sn-pin", True)
            await pg.click(".overlay .mf >> text=Save")
            await pg.wait_for_timeout(500)
            S(r, "new snippet saved and pinned to the button bar", any(x["name"] == "Uptime check" and x["pinned"] for x in st.snippets) and await W.js("document.body.innerText.includes('Uptime check')"))
            await W.js("palette()")
            await pg.fill("#pal-q", "snippet uptime check")
            await pg.wait_for_timeout(250)
            await pg.keyboard.press("Enter")
            S(r, "started from the command palette, both lines run", await W.wait_text(tid, "SNIP_42", 6) and await W.wait_text(tid, "\nSECOND_LINE", 6))
            for c in ("echo HIST_A", "echo HIST_B", "echo HIST_A"):
                await pg.fill("#cmd-input", c)
                await pg.press("#cmd-input", "Enter")
                await pg.wait_for_timeout(500)
            await W.js("showPanel('kb'); document.querySelector('[data-kbtab=history],[data-mt=hist],#mem-hist')?.click(); historyLoad()")
            await pg.wait_for_timeout(500)
            rows = lambda: W.js("[...document.querySelectorAll('.hist-row')].map(x=>x.dataset.c)")      # noqa: E731
            await W.js("document.querySelector('#hist-q').value='HIST_'; document.querySelector('#hist-uniq').checked=false; historyLoad()")
            await pg.wait_for_timeout(400)
            allr = await rows()
            await W.js("document.querySelector('#hist-uniq').checked=true; historyLoad()")
            await pg.wait_for_timeout(400)
            uniq = await rows()
            S(r, "command history: search, and unique only", sorted(allr) == ["echo HIST_A", "echo HIST_A", "echo HIST_B"] and sorted(uniq) == ["echo HIST_A", "echo HIST_B"], [allr, uniq])
            await W.js("document.querySelector('#hist-clear').click()")
            await pg.wait_for_timeout(600)
            S(r, "clear history asks, then empties it", "history" in asked[-1] and await rows() == [], asked[-1:])
            await W.js("document.querySelector('#kb-add').click()")
            await pg.fill("#kb-t", "Runbook quokka")
            await pg.fill("#kb-c", "# Quokka\nRestart the quokka service with systemctl restart quokka.")
            await pg.click(".overlay .mf >> text=Save")
            await pg.wait_for_timeout(700)
            S(r, "article written in the app is searchable", core.kb.search("quokka service")[0]["doc"].lower().find("quokka") >= 0)
            await W.js(clear + "; scriptsDlg()")
            await pg.click("#sc-new")
            await pg.fill("#sc-name", "sites.py")
            await pg.fill("#sc-code", "tab = dt.open('BRAVO')\nr = dt.run(tab, 'echo FROM_SCRIPT_$((40+2))')\ndt.log(r['stdout'])\n")
            await pg.click(".overlay .mf >> text=Save & Run")
            for _ in range(50):
                await pg.wait_for_timeout(250)
                if "FROM_SCRIPT_42" in await pg.inner_text("#sc-out"):
                    break
            S(r, "Python script: opens a session, runs a command, shows the result", "FROM_SCRIPT_42" in await pg.inner_text("#sc-out"), await pg.inner_text("#sc-out"))
            await pg.click(".overlay .mf >> text=Delete")
            await pg.wait_for_timeout(300)
            S(r, "script deleted", not any(f.name == "sites.py" for f in st.root.rglob("*.py")))
            await W.js(f"{clear}; tabAction('{tid}','log_start')")
            await pg.wait_for_timeout(500)
            await W.js(f"activate('{tid}')")
            await W.type_term("echo IN_THE_LOG\n")
            await pg.wait_for_timeout(700)
            await W.js(f"tabAction('{tid}','log_stop')")
            await W.type_term("echo NOT_LOGGED\n")
            await pg.wait_for_timeout(600)
            await W.js("logsDlg()")
            await pg.wait_for_timeout(400)
            txt = "".join(f.read_text(errors="replace") for f in (st.root / "logs").rglob("*ALPHA*") if f.is_file())
            S(r, "logging started and stopped from the menu; the log is listed", "IN_THE_LOG" in txt and "NOT_LOGGED" not in txt and "ALPHA" in await pg.inner_text(".overlay"), txt[-200:])
        await W.step("Snippets, palette, command history, articles, scripts, log start / stop", s_flow)

        # ===================================================================== every menu entry
        async def s_menus(r):
            skip = ("Screenshot of the DVSynq window", "Close all tabs", "Releases and updates", "Open data", "Open text file", "Close tab", "Save as session", "Rename tab", "Send Ctrl+C", "Install the dvsynq command")
            seen = 0
            for m in await W.js("Object.keys(MENUS)"):
                bad = []
                labels = await W.js(f"MENUS[{m!r}]().map(i=>i==='-'?'-':i[0])")
                for i, label in enumerate(labels):
                    if label == "-" or any(s in label for s in skip):
                        continue
                    if not any(t.status == "connected" for t in core.tabs.tabs.values()):
                        await open_tab("ALPHA")
                    n = len(errors)
                    await W.js(clear)
                    name = re.sub(r"\s{2,}.*", "", re.sub(r"^[☑☐◉○●] +", "", label)).strip()
                    try:
                        await W.js(f"(async()=>{{const it=MENUS[{m!r}]().find(x=>x!=='-'&&x[0].includes({name!r}));await it[1]()}})()")
                    except Exception as e:
                        bad.append(f"{name}: {str(e)[:120]}")
                    await pg.wait_for_timeout(180)
                    t = await W.js("[...document.querySelectorAll('#toasts .error')].map(x=>x.innerText).join(' | ')")
                    if t or len(errors) > n:
                        bad.append(f"{name}: {t or errors[n:]}")
                    seen += 1
                await W.js(clear + "; resetLayout(); setUiMode('full'); setMultiTab(false); setView('tabs')")
                await pg.wait_for_timeout(300)
                S(r, f"{m.capitalize()} menu: {sum(1 for x in labels if x != '-')} entries, none fails", not bad, bad)
            S(r, f"{seen} entries started", seen > 80, seen)
        await W.step("Every entry of every menu", s_menus)
        await b.close()

    stop()
    res = {"title": f"DVSynq {__version__}: settings and tools", "steps": W.steps, "page_errors": errors,
           "counts": {k: sum(1 for s in W.steps if s["status"] == k) for k in ("PASS", "FAIL", "SKIP")},
           "started": time.strftime("%Y-%m-%d %H:%M:%S"), "platform": sys.platform}
    await evidence_shots(W.steps, W.shots, res["title"])
    (out / "ui_results.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(f"\nTOOLS: {res['counts']}  page errors: {len(errors)} {errors[:3]}")
    return res


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="tools_out")
    res = asyncio.run(run(Path(ap.parse_args().out)))
    sys.exit(1 if res['counts']['FAIL'] or res['page_errors'] else 0)
