<div align="center">
  <img src="assets/dvsynq.png" width="80" alt="DVSynq AI logo">
  <h1>DVSynq AI for macOS</h1>
  <p><strong>SSH, file transfer, Kubernetes and a careful AI assistant in one Mac terminal.</strong></p>
  <p>
    <a href="https://github.com/dheer629/DVSyncmac/releases/latest">Download</a> ·
    <a href="docs/getting-started.md">Get started</a> ·
    <a href="docs/README.md">Documentation</a> ·
    <a href="CHANGELOG.md">Changelog</a>
  </p>
  <p>
    <a href="https://github.com/dheer629/DVSyncmac/actions/workflows/mac.yml"><img alt="Build status" src="https://github.com/dheer629/DVSyncmac/actions/workflows/mac.yml/badge.svg?branch=main"></a>
    <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-37465f"></a>
    <img alt="macOS 14 or later" src="https://img.shields.io/badge/macOS-14%2B-00676e">
  </p>
</div>

![A failing pod in the terminal, and Brain's answer with the evidence it found](docs/images/brain-answer.webp)

DVSynq AI is a terminal for people who run servers. It imports your PuTTY and SuperPuTTY sessions, opens them with their tunnels, and adds the tools you usually need a second program for. The built-in assistant, **Brain**, can investigate a problem in your terminal. It shows every command first and waits for your approval.

You can use everything except Brain without an AI account.

## What you can do

| | |
|---|---|
| **[Connect](docs/sessions.md)** | SSH, Telnet, serial and local shells. Import from PuTTY, SuperPuTTY, MobaXterm, SecureCRT and OpenSSH. PuTTY `.ppk` and AWS `.pem` keys work without conversion. |
| **[Work in many terminals](docs/terminal.md)** | Tabs, grids and splits. Run one command on several hosts and see the differences side by side. Search all tabs at once. Take screenshots of one or all terminals. |
| **[Tunnel](docs/tunnels.md)** | Local, remote and SOCKS forwards. Sessions that depend on another session's tunnel open it first. Every forward can be tested. |
| **[Transfer files](docs/file-transfer.md)** | Two-pane SFTP and SCP with drag and drop, a queue and a remote editor. |
| **[Check clusters and hosts](docs/kubernetes-and-monitoring.md)** | Kubernetes health sweep, logs and events. CPU, memory and disk of every open host. |
| **[Ask Brain](docs/brain.md)** | Investigate, explain and document. Works with 16 providers, your company's AI gateway or a model on your own Mac. |
| **[Keep what you learn](docs/knowledge-and-documents.md)** | Search your runbooks locally, and turn work into procedures and cheat sheets. |

## You approve every command

![Approval card: the command, where it runs, what it does, why it is needed and each step](docs/images/brain-card.webp)

- **What it does** and **why it is needed** come from the AI. **Step by step** is worked out by DVSynq from the command itself, without AI, so you can check one against the other.
- A task stays on the tab you started it from. Brain asks before it uses another one, and production tabs carry a red label.
- Copy the command with its summary to have it checked by a colleague, or save it to your Downloads folder.

[How approval works](docs/brain.md#approve-or-reject-a-command) · [Security and privacy](SECURITY.md)

## Install

| Your Mac | File on the [release page](https://github.com/dheer629/DVSyncmac/releases/latest) |
|---|---|
| Apple silicon (M1 and later) | `DVSynq-1.1.41-AppleSilicon.dmg` |
| Intel | `DVSynq-1.1.41-Intel.dmg` |

1. Compare the file with `SHA256SUMS.txt` from the same release:

   ```bash
   shasum -a 256 ~/Downloads/DVSynq-1.1.41-AppleSilicon.dmg
   ```

2. Open the DMG and drag **DVSynq** to **Applications**.
3. Open DVSynq. macOS blocks it the first time, because the build is not notarised by Apple. Go to **System Settings → Privacy & Security** and choose **Open Anyway**.
4. Press **⌘T**, type `user@host` and press Enter.

Built for macOS 14 or later, tested on macOS 15. Moving from Windows? Choose **File → Export configuration** there, then **File → Import sessions** on the Mac. [Getting started](docs/getting-started.md) covers installation, upgrades and the first session.

## Made for the Mac

- **⌘ is for DVSynq and ⌃ is for the shell.** ⌘C copies, ⌃C always interrupts. [All shortcuts](docs/keyboard-shortcuts.md)
- **Saved passwords are encrypted** with a key in your login Keychain.
- **Local tabs use your own shell setup**, so `brew`, `kubectl` and `helm` are found.
- **Tunnels stay up** when the window is hidden.

## See more

| | |
|---|---|
| ![The same file on three hosts, differences highlighted](docs/images/multi-run.webp) | ![Local and remote folders with an upload in the queue](docs/images/transfer.webp) |
| One command on three hosts, differences highlighted | Two-pane file transfer |
| ![Kubernetes health sweep next to the terminal](docs/images/kube-health.webp) | ![The same workspace in the light theme](docs/images/theme-light.webp) |
| Kubernetes health sweep | Light theme, one of 12 |

Screenshots show the current version with an invented demo company. Cluster data and AI answers are samples.

## Tested

The [test report](docs/test-report/README.md) lists every feature and each test case, with steps, checked results and pictures from real Macs, both Apple silicon and Intel.

## Command line

Choose **File → Install the dvsynq command**, then in Terminal:

```bash
dvsynq connect web-01
dvsynq kube web-01 -n shop
dvsynq monitor web-01 web-02 --watch 30
dvsynq ask "Why are my pods restarting?" --session web-01
```

[Command-line reference](docs/command-line.md)

## Contribute

[CONTRIBUTING.md](CONTRIBUTING.md) explains how to build, test and release. Report a problem in [Issues](https://github.com/dheer629/DVSyncmac/issues), and a vulnerability as described in [SECURITY.md](SECURITY.md).

DVSynq AI is available under the [MIT license](LICENSE). Created by [Dheeraj Vishwakarma](https://www.linkedin.com/in/dheeraj-vishwakarma-61350918).
