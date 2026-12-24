"""macOS layer. Parsing and URL tests run everywhere; Keychain, clipboard and port tests need a Mac."""
import os
import socket
import subprocess
import sys

import pytest

from dvsynq import mac, pulse

on_mac = pytest.mark.skipif(sys.platform != "darwin", reason="needs macOS")


def test_listener_parsing():
    r = mac.parse_lsof("p501\ncGoogle\\x20Chrome\nf12\nn127.0.0.1:9222\nn[::1]:9222\np77\ncpostgres\nn*:5432\n")
    assert r[9222] == {"pid": "501", "process": "Google Chrome", "local": "127.0.0.1:9222"} and r[5432]["process"] == "postgres"
    n = mac.parse_netstat("Active Internet connections (including servers)\nProto Recv-Q Send-Q  Local Address  Foreign Address  (state)\n"
                          "tcp4       0      0  *.22                   *.*                    LISTEN\n"
                          "tcp6       0      0  ::1.631                *.*                    LISTEN\n"
                          "tcp4       0      0  10.0.0.5.51000         1.2.3.4.443            ESTABLISHED\n")
    assert set(n) == {22, 631} and n[22]["local"] == "*:22"


def test_external_urls_are_quoted():
    assert mac.external_url("rdp", "10.0.0.5", 0, "CORP\\dheer") == "rdp://full%20address=s:10.0.0.5:3389&username=s:CORP%5Cdheer"
    assert mac.external_url("putty", "2001:db8::1", 2222, "ops") == "ssh://ops@[2001:db8::1]:2222"
    assert mac.external_url("winscp", "h.example", 22) == "sftp://h.example:22/"
    for bad in ("-oProxyCommand=x", "a b", "h;id", ""):
        with pytest.raises(ValueError):
            mac.external_url("putty", bad, 22)


def test_unique_path(tmp_path):
    assert mac.unique_path(tmp_path, "../../etc/a:b.txt").parent == tmp_path
    (tmp_path / "out.txt").write_text("x")
    assert mac.unique_path(tmp_path, "out.txt").name == "out 2.txt"


def test_pulse_probe_runs_on_this_system():
    r = pulse.parse(subprocess.run(["/bin/sh", "-c", pulse.PROBE], capture_output=True, timeout=30).stdout.decode())
    assert r["cpus"] == os.cpu_count() and r["mem_total_mb"] > 500 and 0 < r["mem_pct"] < 100, r
    assert r["disks"] and r["uptime_s"] > 0 and r["hostname"], r


def test_menu_bar_items_exist_in_the_page():
    js = open(os.path.join(os.path.dirname(mac.__file__), "static", "menubar.js"), encoding="utf-8").read()
    for _, items in mac.MENU:
        for i in items:
            assert i == "-" or f"{i[2]}" in js, i


@on_mac
def test_keychain_vault(tmp_path):
    from dvsynq.config import SecretStore
    p = tmp_path / "secrets.json"
    p.write_text('{"old": "b64:b2xkLXB3"}')
    s = SecretStore(p)
    s.set("pw", "s3cr3t-ü")
    raw = p.read_text()
    assert "b64:" not in raw and raw.count("keychain:") == 2          # the old value was encrypted too
    again = SecretStore(p)
    assert again.get("pw") == "s3cr3t-ü" and again.get("old") == "old-pw"
    blob = mac.protect(b"x")
    assert blob != mac.protect(b"x")
    with pytest.raises(Exception):
        mac.unprotect(blob[:-1] + bytes([blob[-1] ^ 1]))


@on_mac
def test_wildcard_listener_counts_as_busy():
    from dvsynq import nettools
    with socket.socket() as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind(("0.0.0.0", 0))
        s.listen(5)
        p = s.getsockname()[1]
        assert not nettools.local_port_free(p)
        assert nettools.who_uses_port(p)[0]["pid"] == str(os.getpid())
    assert nettools.local_port_free(p)


@on_mac
def test_clipboard_unicode_without_locale(monkeypatch):
    from dvsynq import clipboard
    for k in ("LANG", "LC_ALL", "LC_CTYPE"):
        monkeypatch.delenv(k, raising=False)
    clipboard.write("Größe 日本 ✓")
    assert clipboard.read() == "Größe 日本 ✓"


def test_closing_a_local_shell_never_blocks(tmp_path):
    """macOS blocks for good when a pty is closed while another thread reads it. Closing must return at once."""
    import time
    from dvsynq.config import Store
    from dvsynq.transports import LocalTransport
    got, closed = [], []
    t = LocalTransport({"protocol": "local"}, Store(tmp_path), got.append, closed.append)
    t.connect()
    t.start_reader()
    t.write(b"echo ready-$((40+2))\r")
    end = time.time() + 15
    while b"ready-42" not in b"".join(got) and time.time() < end:
        time.sleep(0.05)
    assert b"ready-42" in b"".join(got)
    t0 = time.time()
    t.close()
    assert time.time() - t0 < 2
    t.proc.wait(5)
    end = time.time() + 5
    while not (t.master == -1 and closed) and time.time() < end:
        time.sleep(0.05)
    assert t.master == -1 and closed


def test_scp_listing_on_gnu_bsd_and_other_hosts():
    from dvsynq import scp
    outs = {"gnu": "/home/ops\ntotal 8\ndrwxr-xr-x 3 ops ops 96 1797943000 .\n-rw-r--r-- 1 ops ops 12 1797943001 my notes.txt\n",
            "bsd": "/home/ops\n@bsd\ntotal 8\ndrwxr-xr-x  3 501 20 96 Dec 22 13:07:12 2026 logs\n-rw-r--r--@ 1 501 20 12 Dec  2 03:04:05 2026 my notes.txt\nlrwxr-xr-x 1 501 20 4 Dec 22 13:07:12 2026 cur -> logs\n",
            "other": "/home/ops\n@plain\ntotal 8\n-rw-r--r--    1 ops      ops             12 Dec 22 13:07 my notes.txt\n"}

    class T:
        def __init__(self, o):
            self.o = o

        def exec(self, *a, **k):
            return 0, self.o.encode(), b"", False
    for kind, o in outs.items():
        e = {x["name"]: x for x in scp.listdir(T(o), "/home/ops")["entries"]}
        assert e["my notes.txt"]["size"] == 12 and "." not in e, kind
    e = {x["name"]: x for x in scp.listdir(T(outs["bsd"]), "/")["entries"]}
    assert e["logs"]["dir"] and e["logs"]["mtime"] == 1797944832 and e["cur"]["link"]


def test_scp_listing_runs_on_this_system(tmp_path):
    from dvsynq import scp
    from dvsynq.transports import run_local
    (tmp_path / "a b.txt").write_text("hello")
    os.utime(tmp_path / "a b.txt", (1700000000, 1700000000))

    class T:
        exec = staticmethod(lambda c, t=30: run_local(c, t))
    e = scp.listdir(T, str(tmp_path))["entries"]
    assert [(x["name"], x["size"], x["mtime"]) for x in e] == [("a b.txt", 5, 1700000000.0)]


def test_local_line_editing_for_servers_that_do_not_echo():
    """Raw and Telnet without server echo: the line is edited here and sent whole."""
    from types import SimpleNamespace as N
    from dvsynq.terminal_mgr import TabManager
    shown = []
    tab = N(session={"protocol": "raw", "local_echo": ""}, transport=N(server_echo=False), line_buf="", ingest=lambda b: shown.append(b.decode()))
    ed = lambda d: TabManager._local_edit(None, tab, d)          # noqa: E731
    assert ed("helq\x7f") == "" and ed("lo\r") == "hello\r\n" and "".join(shown) == "helq\b \blo\r\n"
    assert ed("ab\x03") == "ab\x03" and ed("x\x15ok\r") == "ok\r\n"
    tab.session["local_echo"] = "off"
    assert ed("a\r") == "a\r\n"
    tab.session["protocol"], tab.transport.server_echo = "telnet", True
    assert ed("a\r") == "a\r"


def test_x11_cookie_is_replaced_and_a_wrong_one_refused(tmp_path, monkeypatch):
    import pytest
    from dvsynq import transports as tr
    f = lambda b: len(b).to_bytes(2, "big") + b                   # noqa: E731
    real, fake = os.urandom(16), os.urandom(16)
    (tmp_path / "xa").write_bytes(b"\x01\x00" + f(b"mac") + f(b"3") + f(b"MIT-MAGIC-COOKIE-1") + f(b"z" * 16) + b"\x01\x00" + f(b"mac") + f(b"0") + f(b"MIT-MAGIC-COOKIE-1") + f(real))
    monkeypatch.setenv("XAUTHORITY", str(tmp_path / "xa"))
    assert tr._x11_cookie("0") == real and tr._x11_cookie("9") == b""

    class C:
        def __init__(self, b):
            self.b = b

        def recv(self, n):
            r, self.b = self.b[:min(n, 5)], self.b[min(n, 5):]
            return r
    hello = b"l\0\x0b\0\0\0\x12\0\x10\0\0\0" + b"MIT-MAGIC-COOKIE-1\0\0" + fake
    assert tr._x11_login(C(hello), fake, real) == hello.replace(fake, real)
    assert tr._x11_login(C(hello), fake, b"") == b"l\0\x0b\0\0\0\0\0\0\0\0\0"
    with pytest.raises(ValueError):
        tr._x11_login(C(hello), real, real)


def test_forwards_on_ipv6_loopback():
    import socket
    import pytest
    from dvsynq import importers, nettools
    from dvsynq.tunnels import Tunnel
    assert [t["listen_host"] for t in importers._putty_forwards("6L8080=web:80,L[::1]:8081=web:80,L8082=web:80")] == ["::1", "::1", "127.0.0.1"]
    try:
        socket.create_server(("::1", 0), family=socket.AF_INET6).close()
    except OSError:
        pytest.skip("no IPv6 on this machine")

    class Client:
        get_transport = staticmethod(lambda: None)
    t = Tunnel({"type": "D", "listen_host": "[::1]", "listen_port": 0}, client=Client(), owner="tab")
    t.start()
    assert t.running and nettools.port_answers(t.listen_port, "::1") and not nettools.local_port_free(t.listen_port, "::1")
    t.stop()
    assert nettools.local_port_free(t.listen_port, "::1")


def test_a_wrapped_command_keeps_its_start():
    """bash on macOS returns at the right-hand edge. The text for search and Brain lost everything before it."""
    from dvsynq.terminal_mgr import _clean_line
    a, b, c = "$ " + "a" * 18, "b" * 20, "tail"
    assert _clean_line(a + " \r" + b + " \r" + c, 20) == a + b + c
    assert _clean_line(a + "b\r" + b, 20) == a + b
    assert _clean_line("10%\r50%\r100%", 20) == "100%" and _clean_line("x" * 21 + "\rdone", 20) == "done"


def test_a_command_waits_until_the_new_shell_is_quiet():
    import asyncio
    import time
    from types import SimpleNamespace as N
    from dvsynq.terminal_mgr import TabManager

    async def t():
        tab = N(connected_at=time.time(), stream="", stream_end=0)

        async def login():                                      # the banner arrives in pieces, then the prompt
            for x in ("Last login\n", "motd\n", "$ "):
                await asyncio.sleep(0.25)
                tab.stream += x
                tab.stream_end += len(x)
        job, t0 = asyncio.ensure_future(login()), time.time()
        await TabManager._shell_ready(None, tab)
        assert job.done() and tab.stream.endswith("$ ") and 0.9 < time.time() - t0 < 2.5
        tab.connected_at, t0 = time.time() - 60, time.time()
        await TabManager._shell_ready(None, tab)                # an old connection does not wait
        assert time.time() - t0 < 0.1
    asyncio.run(t())
