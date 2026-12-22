"""An SFTP client that several threads may use at once.

paramiko's SFTPClient lets every waiting thread read the channel. A thread that reads the reply to another thread's
request drops it, and that other thread then waits for good: refreshing the file list during a transfer could freeze both.
Here one thread at a time reads, and hands each reply to the request it belongs to."""
from __future__ import annotations

import threading

import paramiko
from paramiko.message import Message
from paramiko.sftp import CMD_STATUS
from paramiko.ssh_exception import SSHException


class SafeSFTPClient(paramiko.SFTPClient):
    def __init__(self, sock):
        self._cv = threading.Condition()
        self._reading = False
        self._inbox: dict[int, tuple] = {}
        self._wlock = threading.Lock()
        super().__init__(sock)

    def _send_packet(self, t, packet):
        with self._wlock:                            # a large packet goes out in pieces; keep them together
            super()._send_packet(t, packet)

    def _read_response(self, waitfor=None):
        while True:
            with self._cv:
                while True:
                    if waitfor is not None and waitfor in self._inbox:
                        t, msg = self._inbox.pop(waitfor)
                        if t == CMD_STATUS:
                            self._convert_status(msg)
                        return t, msg
                    if not self._reading:
                        self._reading = True
                        break
                    self._cv.wait()
                    if waitfor is None:              # prefetch: the caller checks its own buffers and comes back
                        return None, None
            num = fileobj = msg = t = None
            try:
                try:
                    t, data = self._read_packet()
                except EOFError as e:
                    raise SSHException(f"Server connection dropped: {e}") from None
                msg = Message(data)
                num = msg.get_int()
                with self._lock:
                    fileobj = self._expecting.pop(num, None)
                if fileobj is not None and fileobj is not type(None):
                    fileobj._async_response(t, msg, num)
            finally:
                with self._cv:
                    self._reading = False
                    if fileobj is type(None) and num != waitfor:
                        self._inbox[num] = (t, msg)
                    self._cv.notify_all()
            if num == waitfor and fileobj is not None:
                if t == CMD_STATUS:
                    self._convert_status(msg)
                return t, msg
            if waitfor is None:
                return None, None
