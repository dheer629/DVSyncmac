"""Refreshing a file list during transfers, on the real test sshd: replies must reach the thread that asked."""
import hashlib
import os
import socket
import sys
import threading
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import paramiko  # noqa: E402
from dvsynq.sftpsafe import SafeSFTPClient  # noqa: E402


def _up():
    try:
        socket.create_connection(("127.0.0.1", 2222), 1).close()
        return Path("/etc/ssh/e2e/ppk_keys").exists()
    except OSError:
        return False


def hammer(cls, tmp_path, seconds=6.0):
    c = paramiko.SSHClient()
    c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    c.connect("127.0.0.1", 2222, "opsuser", "E2e-Passw0rd!", look_for_keys=False, allow_agent=False)
    sf = cls.from_transport(c.get_transport())
    big = tmp_path / "big.bin"
    big.write_bytes(os.urandom(3_000_000))
    want, errors, count = hashlib.sha256(big.read_bytes()).hexdigest(), [], [0, 0]
    end = time.time() + seconds

    def lister():
        while time.time() < end:
            try:
                assert any(a.filename == "logs" for a in sf.listdir_attr("/home/opsuser"))
                with pytest.raises(IOError):
                    sf.stat("/home/opsuser/no-such-file")
                count[0] += 1
            except Exception as e:
                return errors.append(repr(e))

    def mover(n):
        while time.time() < end:
            try:
                r, back = f"/home/opsuser/uploads/threads{n}.bin", tmp_path / f"back{n}.bin"
                sf.put(str(big), r)
                sf.get(r, str(back))
                assert hashlib.sha256(back.read_bytes()).hexdigest() == want
                count[1] += 1
            except Exception as e:
                return errors.append(repr(e))
    ts = [threading.Thread(target=lister, daemon=True) for _ in range(4)] + [threading.Thread(target=mover, args=(n,), daemon=True) for n in range(2)]
    [t.start() for t in ts]
    [t.join(max(0.1, end + 15 - time.time())) for t in ts]
    stuck = sum(t.is_alive() for t in ts)
    c.close()
    return stuck, errors, count


@pytest.mark.skipif(not _up(), reason="needs the real OpenSSH test server on 127.0.0.1:2222")
def test_lists_and_transfers_at_the_same_time(tmp_path):
    stuck, errors, count = hammer(SafeSFTPClient, tmp_path)
    assert not stuck and not errors and min(count) >= 1, (stuck, errors, count)      # no speed limit: CI Macs can be slow
