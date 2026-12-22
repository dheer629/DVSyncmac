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
    assert time.time() - t0 < 2 and closed
    t.proc.wait(5)
    end = time.time() + 5
    while t.master != -1 and time.time() < end:
        time.sleep(0.05)
    assert t.master == -1
