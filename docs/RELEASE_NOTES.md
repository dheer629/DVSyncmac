DVSynq AI for the Mac: SSH tabs, SFTP/SCP, tunnels, Kubernetes, monitoring and an approval-gated AI assistant in one native window.

| Your Mac | Download |
|---|---|
| Apple silicon (M1 and later) | `DVSynq-1.1.37-AppleSilicon.dmg` |
| Intel | `DVSynq-1.1.37-Intel.dmg` |

macOS 14 or later. Compare the file with `SHA256SUMS.txt`: `shasum -a 256 DVSynq-1.1.37-AppleSilicon.dmg`

**First start.** This build is not notarised by Apple, so macOS blocks it the first time. Drag DVSynq to Applications, open it once, then choose **System Settings → Privacy & Security → Open Anyway**.

**New in this version**

- **Security: a remote forward (`-R`) without a listen address** opened its port on the server's network. It now listens on `localhost` only.
- **PuTTY settings that did nothing now work**: proxy for Telnet and Raw, proxy test, keepalive, local echo, window size while connecting, character set, close on clean exit, X11 cookie, serial flow control.
- **PuTTY import** brings over about 20 more settings.
- Servers that accept only keys (Amazon EC2, for example) say what to change.
- Text tools: 64-bit numbers in JSON stay exact, sorting no longer adds an empty line, and **Copy grep command** works in `grep -E`.

Same features, sessions and export format as DVSynq 1.1.37 for Windows. Move your setup with **File → Export configuration** on the PC and **File → Import** on the Mac.

[User guide](https://github.com/dheer629/DVSyncmac/blob/main/docs/USER_GUIDE.md) · [Feature gallery](https://github.com/dheer629/DVSyncmac/blob/main/docs/GALLERY.md) · [Test report](https://github.com/dheer629/DVSyncmac/blob/main/docs/validation/1.1.37/README.md)
