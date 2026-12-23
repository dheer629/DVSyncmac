<div align="center">
  <img src="assets/dvsynq.png" width="104" alt="DVSynq AI logo">
  <h1>DVSynq AI for macOS</h1>
  <p><strong>Think. Connect. Command.</strong></p>
  <p>SSH tabs, file transfer, tunnels, Kubernetes and monitoring in one native Mac window,<br>with an AI assistant that runs a command only after you approve it.</p>
  <p>
    <a href="https://github.com/dheer629/DVSyncmac/releases/latest"><strong>Download</strong></a> &nbsp;·&nbsp;
    <a href="docs/USER_GUIDE.md">User guide</a> &nbsp;·&nbsp;
    <a href="docs/GALLERY.md">Feature gallery</a> &nbsp;·&nbsp;
    <a href="docs/SCREENSHOTS.md">Screenshots</a> &nbsp;·&nbsp;
    <a href="docs/validation/1.1.37/README.md">Test report</a> &nbsp;·&nbsp;
    <a href="CHANGELOG.md">Changelog</a>
  </p>
  <a href="https://github.com/dheer629/DVSyncmac/actions/workflows/mac.yml"><img alt="Mac build and tests" src="https://github.com/dheer629/DVSyncmac/actions/workflows/mac.yml/badge.svg?branch=main"></a>
</div>

![Four sites side by side in DVSynq on macOS](docs/images/mac/four-sites-grid.png)

The Mac edition of [DVSynq](https://github.com/dheer629/DVSynq) 1.1.37, with the same features, sessions and export files.

## Install

| Your Mac | File on the [release page](https://github.com/dheer629/DVSyncmac/releases/latest) |
|---|---|
| Apple silicon (M1 and later) | `DVSynq-1.1.37-AppleSilicon.dmg` |
| Intel | `DVSynq-1.1.37-Intel.dmg` |

Built for macOS 14 or later, tested on macOS 15.

1. Open the DMG and drag **DVSynq** to **Applications**.
2. Open DVSynq. macOS blocks it the first time because the build is not notarised by Apple.
3. Go to **System Settings → Privacy & Security** and click **Open Anyway**.
4. When you first connect to a machine on your own network, allow **Local Network** access.

Moving from Windows? Choose **File → Export configuration** on the PC, then **File → Import** on the Mac.

## What you can do

| | |
|---|---|
| ![SFTP transfer beside a terminal](docs/images/mac/transfer.png) | ![AI command waiting for approval](docs/images/mac/ai-approval.png) |
| **Transfer** files over SFTP, or SCP when the server has no SFTP. | **Ask the AI.** You see the command, reason and target before anything runs. |
| ![Tunnels carrying traffic](docs/images/mac/tunnels.png) | ![Load, memory and disk of a Mac host](docs/images/mac/pulse.png) |
| **Tunnel** with -L, -R and SOCKS. Tunnel Doctor finds the cause of a failure. | **Monitor** load, memory, disk and uptime of Linux and Mac hosts. |

- Log in with your PuTTY `.ppk` keys (v2 and v3), OpenSSH or PEM keys.
- Import sessions from SuperPuTTY, PuTTY (`.reg`), MobaXterm, SecureCRT and `~/.ssh/config`.
- Run one command on many hosts and see which result differs.
- Check Kubernetes health, logs and events through your own `kubectl`.
- Search runbooks and past commands, and read text in screenshots offline.
- Write MOPs and cheat sheets. Each one is also saved in your local Memory folder, so the AI can find and cite it.

## Made for the Mac

- **⌘ is for DVSynq and ⌃ is for the shell.** ⌘C copies; ⌃C always interrupts. [All shortcuts](docs/USER_GUIDE.md#20-mac-keyboard-shortcuts)
- **Saved passwords are encrypted** with a key kept in your login Keychain.
- **Local tabs use your own shell setup**, so `brew`, `kubectl` and `helm` are found.
- **Tunnels stay up** when the window is hidden.

## Command line

Choose **File → Install the dvsynq command**, then in Terminal:

```bash
dvsynq sessions
dvsynq connect ALPHA9
dvsynq kube ALPHA9 -n prod-demo
dvsynq monitor ALPHA9 BRAVO9 --watch 30
```

## Build it yourself

You need a Mac with Python 3.12.

```bash
python3.12 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
.venv/bin/python -m pytest -q tests
PYTHON=.venv/bin/python bash tools/build_mac.sh
```

The DMG is written to `dist/`. To sign and notarise it with an Apple Developer ID, set `CODESIGN_IDENTITY`, `NOTARY_APPLE_ID`, `NOTARY_TEAM_ID` and `NOTARY_PASSWORD` first.

[MIT license](LICENSE) · Created by [Dheeraj Vishwakarma](https://www.linkedin.com/in/dheeraj-vishwakarma-61350918)
