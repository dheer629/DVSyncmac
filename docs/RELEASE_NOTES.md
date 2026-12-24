DVSynq AI for the Mac: SSH tabs, SFTP/SCP, tunnels, Kubernetes, monitoring and an approval-gated AI assistant in one native window.

| Your Mac | Download |
|---|---|
| Apple silicon (M1 and later) | `DVSynq-1.1.41-AppleSilicon.dmg` |
| Intel | `DVSynq-1.1.41-Intel.dmg` |

macOS 14 or later. Compare the file with `SHA256SUMS.txt`: `shasum -a 256 DVSynq-1.1.41-AppleSilicon.dmg`

**First start.** This build is not notarised by Apple, so macOS blocks it the first time. Drag DVSynq to Applications, open it once, then choose **System Settings → Privacy & Security → Open Anyway**.

**Read this first:** proxy passwords of sessions were stored readable in `sessions.json`. This version encrypts them at the first start. Old copies of your data folder can still contain them.

**New in this version**

- **No hidden commands.** Kube, Pulse, Collect, Tunnel Doctor and scripts run in a terminal where you see them.
- **Every suggested command has a colour**: safe, check first, not safe. Approval cards say what it does, why, and on which tabs.
- **Brain opens sessions only after you approve them**, and you can queue messages while it works.
- **Screenshots** of terminals and the window (**⇧⌘J**), with addresses hidden or parts blacked out.
- **Export** chats and terminal output to Downloads, a file you choose or the end of a log file.
- Many fixes, such as **Save as session** replacing the original and connections left open. See the [changelog](https://github.com/dheer629/DVSyncmac/blob/main/CHANGELOG.md).

Same features, sessions and export format as DVSynq 1.1.41 for Windows. Move your setup with **File → Export configuration** on the PC and **File → Import** on the Mac.

[Documentation](https://github.com/dheer629/DVSyncmac/blob/main/docs/README.md) · [Test report](https://github.com/dheer629/DVSyncmac/blob/main/docs/test-report/README.md)
