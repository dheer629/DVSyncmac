"""PuTTY .ppk keys made by PuTTYgen itself (tests/fixtures/ppk), and logins with them on the real test sshd when it runs."""
import base64
import os
import re
import socket
import stat
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from dvsynq import keys  # noqa: E402
from dvsynq.config import Store  # noqa: E402
from dvsynq.transports import NeedPassword, TransportError, open_ssh_client  # noqa: E402

FIX = Path(__file__).parent / "fixtures" / "ppk"
PASS = "correct horse"
ALL = sorted(p.name for p in FIX.glob("*.ppk") if p.name != "unknown.ppk")
PUBLIC = {ln.split(" ", 2)[2]: ln.split()[1] for ln in (FIX / "authorized_keys").read_text().splitlines()}


def sshd():
    try:
        socket.create_connection(("127.0.0.1", 2222), 1).close()
    except OSError:
        return False
    return Path("/etc/ssh/e2e/ppk_keys").exists()


real = pytest.mark.skipif(not sshd(), reason="needs the real OpenSSH test server on 127.0.0.1:2222")


@pytest.mark.parametrize("name", ALL)
def test_ppk_gives_the_key_puttygen_made(name):
    data = (FIX / name).read_bytes()
    k = keys.load(data, PASS if "-enc" in name else "")
    assert k.get_base64() == PUBLIC[f"dvsynq-test {name[:-4]}"]
    k2 = keys.load(data.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"), PASS if "-enc" in name else "")      # saved on Windows
    assert k2.get_base64() == k.get_base64()


@pytest.mark.parametrize("name", [n for n in ALL if "-enc" in n])
def test_ppk_passphrase(name):
    data = (FIX / name).read_bytes()
    with pytest.raises(keys.PassphraseNeeded):
        keys.load(data)
    with pytest.raises(keys.WrongPassphrase):
        keys.load(data, "wrong")


def test_damaged_and_foreign_files_are_refused(tmp_path):
    good = (FIX / "ed25519-v3.ppk").read_text()
    with pytest.raises(keys.KeyFileError, match="checksum"):
        keys.load(good.replace("Comment: dvsynq", "Comment: evil").encode())
    for bad in (b"PuTTY-User-Key-File-3: ssh-ed25519\n", b"PuTTY-User-Key-File-9: ssh-ed25519\nPublic-Lines: 0\nPrivate-Lines: 0\nPrivate-MAC: 0", b"hello"):
        with pytest.raises(keys.KeyFileError):
            keys.store_key(tmp_path, "x.ppk", bad)
    with pytest.raises(keys.KeyFileError, match="public half"):
        keys.describe((FIX / "authorized_keys").read_bytes())


def test_import_copies_the_key_privately(tmp_path):
    data = (FIX / "rsa-v3-enc.ppk").read_bytes()
    a = keys.store_key(tmp_path, "C:\\Users\\me\\prod key.ppk", data)
    assert a["encrypted"] and a["type"] == "ssh-rsa" and a["path"].endswith("prod key.ppk")
    assert keys.store_key(tmp_path, "prod key.ppk", data)["path"] == a["path"]
    b = keys.store_key(tmp_path, "prod key.ppk", (FIX / "rsa-v2.ppk").read_bytes())
    assert b["path"].endswith("prod key 2.ppk") and Path(a["path"]).read_bytes() == data
    if os.name != "nt":
        assert stat.S_IMODE(os.stat(a["path"]).st_mode) == 0o600
    want = base64.b64encode(__import__("hashlib").sha256(base64.b64decode(PUBLIC["dvsynq-test rsa-v3-enc"])).digest()).decode().rstrip("=")
    assert a["fingerprint"] == "SHA256:" + want and re.match(r"SHA256:", b["fingerprint"])


def ses(key, auth="key", **kw):
    return dict(Store.__init__.__globals__["DEFAULT_SESSION"] if "DEFAULT_SESSION" in Store.__init__.__globals__ else {}, id="", name="t", host="127.0.0.1",
                port=2222, username="opsuser", auth=auth, key_file=str(key), protocol="ssh", **kw)


@real
@pytest.mark.parametrize("name", ALL + ["openssh-enc"])
def test_real_login(name, tmp_path):
    enc = "-enc" in name
    st = Store(tmp_path)
    if enc:
        with pytest.raises(NeedPassword, match="passphrase required"):
            open_ssh_client(ses(FIX / name), st, None)
        with pytest.raises(NeedPassword, match="wrong passphrase"):
            open_ssh_client(ses(FIX / name), st, "nope")
    for auth in ("key", "auto"):
        c = open_ssh_client(ses(FIX / name, auth), st, PASS if enc else None)
        assert c.exec_command("whoami")[1].read().decode().strip() == "opsuser"
        c.close()


@real
def test_missing_or_refused_key_says_so(tmp_path):
    st = Store(tmp_path)
    with pytest.raises(TransportError, match="not found"):
        open_ssh_client(ses("/nope/alpha.ppk"), st, None)
    with pytest.raises(NeedPassword) as e:
        open_ssh_client(ses(FIX / "unknown.ppk"), st, None)
    assert "did not accept the key" in e.value.note
    e.value.client.close()
    with pytest.raises(NeedPassword) as e:
        open_ssh_client(ses(r"C:\Users\ops\alpha.ppk", "auto"), st, None)
    assert "not found" in e.value.note
    e.value.client.close()
