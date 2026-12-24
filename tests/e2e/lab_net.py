"""Test servers that macOS does not bring along: a Telnet login shell, a raw TCP service and a pair of serial lines."""
from __future__ import annotations

import fcntl
import os
import pty
import select
import socket
import struct
import termios
import threading
import tty

IAC, DO, WILL, SB, SE, TTYPE, NAWS, ECHO, SGA = 255, 253, 251, 250, 240, 24, 31, 1, 3


def _serve(port: int, fn) -> None:
    s = socket.create_server(("127.0.0.1", port))

    def loop():
        while True:
            c, _ = s.accept()
            threading.Thread(target=fn, args=(c,), daemon=True).start()
    threading.Thread(target=loop, daemon=True).start()


def telnetd(port: int) -> None:
    """A Telnet server with a real shell on a pseudo-terminal. Negotiates terminal type and window size (RFC 854, 1073, 1091)."""
    def go(c):
        c.sendall(bytes([IAC, DO, TTYPE, IAC, DO, NAWS, IAC, WILL, ECHO, IAC, WILL, SGA]))
        buf, term, size, fd = b"", "", None, None
        while True:
            r, _, _ = select.select([c] + ([fd] if fd else []), [], [], 1)
            if fd in r:
                try:
                    out = os.read(fd, 4096)
                except OSError:
                    out = b""
                if not out:
                    return c.close()
                c.sendall(out.replace(b"\xff", b"\xff\xff"))
            if c in r:
                d = c.recv(4096)
                if not d:
                    return
                buf += d
            while buf:
                if buf[0] != IAC:
                    if fd is None:
                        break
                    n = buf.find(b"\xff") if b"\xff" in buf else len(buf)
                    os.write(fd, buf[:n].replace(b"\r\n", b"\r").replace(b"\r\0", b"\r"))
                    buf = buf[n:]
                elif len(buf) < 2:
                    break
                elif buf[1] == SB:
                    e = buf.find(bytes([IAC, SE]))
                    if e < 0:
                        break
                    if buf[2] == TTYPE:
                        term = buf[4:e].decode().lower()
                    elif buf[2] == NAWS:
                        size = struct.unpack(">HH", buf[3:7])
                        if fd:
                            fcntl.ioctl(fd, termios.TIOCSWINSZ, struct.pack("HHHH", size[1], size[0], 0, 0))
                    buf = buf[e + 2:]
                elif 251 <= buf[1] <= 254:
                    if len(buf) < 3:
                        break
                    if buf[1] == WILL and buf[2] == TTYPE:
                        c.sendall(bytes([IAC, SB, TTYPE, 1, IAC, SE]))
                    buf = buf[3:]
                else:
                    buf = buf[2:]
            if fd is None and term and size:
                pid, fd = pty.fork()
                if pid == 0:
                    os.execve("/bin/bash", ["bash", "--norc"], {**os.environ, "TERM": term, "PS1": "telnet$ ", "BASH_SILENCE_DEPRECATION_WARNING": "1"})
                fcntl.ioctl(fd, termios.TIOCSWINSZ, struct.pack("HHHH", size[1], size[0], 0, 0))
    _serve(port, go)


def raw_service(port: int, banner: bytes, record) -> None:
    def go(c):
        c.sendall(banner)
        with open(record, "ab", buffering=0) as f:
            while d := c.recv(4096):
                f.write(d)
    _serve(port, go)


def serial_pair(a, z) -> None:
    """Two linked pseudo-terminals, like a null-modem cable between two serial ports."""
    (m1, s1), (m2, s2) = pty.openpty(), pty.openpty()
    for s, link in ((s1, a), (s2, z)):
        tty.setraw(s)
        os.symlink(os.ttyname(s), link)

    def copy(x, y):
        while d := os.read(x, 4096):
            os.write(y, d)
    for x, y in ((m1, m2), (m2, m1)):
        threading.Thread(target=copy, args=(x, y), daemon=True).start()
