# DVSynq AI for macOS: user guide

Version 1.1.31. Screenshots were taken from the real app on macOS 15 during the automated test run, using lab accounts.

- [Install](#install)
- [Bring your sessions](#bring-your-sessions)
- [Connect](#connect)
- [Work with tabs](#work-with-tabs)
- [Copy, find and save](#copy-find-and-save)
- [Transfer files](#transfer-files)
- [Tunnels](#tunnels)
- [Monitor hosts](#monitor-hosts)
- [Kubernetes](#kubernetes)
- [AI assistant](#ai-assistant)
- [Passwords and the Keychain](#passwords-and-the-keychain)
- [Keyboard shortcuts](#keyboard-shortcuts)
- [Command line](#command-line)
- [Where files are kept](#where-files-are-kept)
- [Troubleshooting](#troubleshooting)

## Install

1. Download the DMG for your Mac from the [release page](https://github.com/dheer629/DVSyncmac/releases/latest): **AppleSilicon** for M1 and later, **Intel** for older Macs. To check which you have, choose  → About This Mac.
2. Check the file against `SHA256SUMS.txt`:

   ```bash
   shasum -a 256 ~/Downloads/DVSynq-1.1.31-AppleSilicon.dmg
   ```

3. Open the DMG and drag **DVSynq** to **Applications**.
4. Open DVSynq. macOS blocks it because this build is not notarised by Apple. Go to **System Settings → Privacy & Security**, click **Open Anyway** and confirm.

![DVSynq opened from Finder for the first time](images/mac/first-start.png)

macOS may also ask about:

| Question | Why | Answer |
|---|---|---|
| Find devices on local networks | SSH to machines on your own network | Allow |
| Use the Keychain item "DVSynq AI" | Read the key that protects saved passwords, usually after an update | Always Allow |
| Access Desktop, Documents or Downloads | Transfer reads or saves files there | Allow, if you use those folders |

## Bring your sessions

Choose **File → Import** (⇧⌘I) and pick one or more files.

| From | File |
|---|---|
| DVSynq on Windows | The file from **File → Export configuration**. Enter its passphrase to include passwords. |
| SuperPuTTY | `Sessions.XML` |
| PuTTY, KiTTY | A `.reg` export. On the PC: `reg export HKCU\Software\SimonTatham\PuTTY\Sessions putty.reg` |
| MobaXterm | `.mxtsessions` or `MobaXterm.ini` |
| SecureCRT | Its Sessions folder on this Mac, or a zip of one |
| OpenSSH | `~/.ssh/config` |

![Import from SuperPuTTY](images/mac/import.png)

Import the SuperPuTTY file and the PuTTY `.reg` together. DVSynq links them, so proxies and tunnels come across too.

## Connect

- **Saved session:** double-click it in the Connect panel.
- **Quick connect:** press ⌘T, type `user@host:port` and press Return.
- **This Mac:** choose **Local** in the list next to quick connect and click **Connect**.
- **New session:** press ⌘N.

DVSynq asks for the password inside the terminal, as PuTTY does.

![Logged in over SSH](images/mac/ssh-login.png)

A local tab uses your login shell and its PATH, so Homebrew tools, `kubectl` and `helm` work.

![Local shell on this Mac](images/mac/local-shell.png)

RDP sessions open in Windows App, which you install from the App Store. VNC sessions open in Screen Sharing. Right-click a session to open it in Terminal, or in an SFTP app such as Cyberduck.

## Work with tabs

Press ⇧⌘G for the grid. The current tab is highlighted, and tabs with unseen output are marked **NEW**.

![Four sites in a grid](images/mac/four-sites-grid.png)

To run one command on several hosts, press ⇧⌘B, tick the tabs, choose **Collect** and send the command. Different results are highlighted.

![One command on four hosts](images/mac/multi-run.png)

**MultiExec** (⇧⌘M) mirrors every key you type to the ticked tabs. Turn it off before typing a password.

## Copy, find and save

- Select text to copy it, or press ⌘C. Press ⌘V to paste.
- ⌃ keys always go to the shell: ⌃C interrupts, ⌃R searches history, ⌃A moves to the start of the line.
- ⌘F finds text in the tab. ⇧⌘H searches every tab.
- ⌘S saves the tab's output to Downloads. Click **Show in Finder** in the message to see the file.
- ⌘K clears the scrollback.

![Find in a macOS log](images/mac/find.png)

## Transfer files

Press ⇧⌘S. The Local pane shows this Mac, the Remote pane shows the host. Drag between them, or drop files from Finder.

![Transfer panel](images/mac/transfer.png)

DVSynq uses SFTP, and SCP when the server has no SFTP. To get a remote file onto the Mac, use **Download** or drag it to the Local pane. Dragging straight from the Remote pane to the Finder desktop is not supported on macOS.

## Tunnels

Add forwards in a session under **Change Settings → SSH → Tunnels**, or for the current tab with **Session → Tunnels**.

| Type | Use |
|---|---|
| Local (-L) | Reach a remote service from this Mac |
| Remote (-R) | Let the server reach a service on this Mac |
| Dynamic (-D) | A SOCKS proxy through the server |

![Local and SOCKS tunnels with traffic](images/mac/tunnels.png)

Press ⇧⌘U to test every forward of the current tab. If a port is taken, DVSynq names the program that holds it and offers a free one.

## Monitor hosts

Open **View → Pulse**. It reads load, memory, disk and uptime from Linux and Mac hosts without typing in your terminal.

![Pulse](images/mac/pulse.png)

## Kubernetes

Open **View → Kube** on a tab where `kubectl` works, either a remote host or this Mac. Pick the context and namespace, then run the health check. It lists nodes, pods that are not running, restarts and warnings. Changes such as a restart are typed into the terminal for you to review and are never run for you.

## AI assistant

1. Open **AI → AI Settings** and choose a provider.
2. Enter a key or sign in with the browser. See [browser sign-in](BROWSER_SIGN_IN.md).
3. Click **Test connection**, then **Save**.
4. Press ⇧⌘A and ask a question.

Every shell command waits for your approval. The card shows the command, the reason and the terminal it will run in.

![Approve a command](images/mac/ai-approval.png)

![The answer uses the command's output](images/mac/ai-answer.png)

Terminal output and files you attach are sent to the provider you choose. Review them first. For a local model, choose Ollama or LM Studio.

To let the AI see your screen, allow DVSynq in **System Settings → Privacy & Security → Screen Recording**.

## Passwords and the Keychain

Passwords are saved only when you tick **save**. They are encrypted with AES-256, and the key is kept in your login Keychain as **DVSynq AI vault key**. API keys and sign-in tokens are protected the same way.

- Copying the data folder to another Mac does not copy the passwords. Use **File → Export configuration** with a passphrase.
- If you delete the Keychain item, saved passwords cannot be recovered. Enter them again.

## Keyboard shortcuts

Press ⌘/ in the app for a searchable list.

| Keys | Action | Keys | Action |
|---|---|---|---|
| ⌘N / ⌘T | New session / quick connect | ⌘F / ⌥⌘F | Find / find and replace |
| ⌘W | Close tab | ⌘G / ⇧F3 | Next / previous match |
| ⌃Tab / ⌃⇧Tab | Next / previous tab | ⇧⌘H | Find in all tabs |
| ⌘1 to ⌘8 / ⌘9 | Tab by number / last tab | ⌘L | Go to line |
| ⇧⌘Space | Find an open tab | ⌘K | Clear scrollback |
| ⇧⌘G | Grid | ⌘S | Save output |
| ⇧⌘B / ⇧⌘M | Multi-tab / MultiExec | ⌘+ / ⌘- / ⌘0 | Zoom |
| ⇧⌘S / ⇧⌘A | Transfer / AI | ⌘, | Settings |
| ⇧⌘U | Check tunnels | ⇧⌘P | Command palette |
| ⌥⌘T | Show or hide the toolbar | ⌘/ | Shortcut list |

**Option key.** Option works as Meta, so ⌥B and ⌥F move by word. If you need Option to type characters such as # or @, turn off **Edit → Option key is Meta** in the DVSynq window.

![Shortcut list](images/mac/shortcuts.png)

## Command line

Choose **File → Install the dvsynq command**. macOS may ask for an administrator password.

```bash
dvsynq help
dvsynq sessions --json
dvsynq connect ALPHA9
dvsynq kube ALPHA9 -n prod-demo
dvsynq monitor ALPHA9 BRAVO9 --watch 30
dvsynq sftp ALPHA9 ls
```

If you move or rename DVSynq.app, install the command again.

## Where files are kept

| What | Where |
|---|---|
| Sessions, settings, history, logs | `~/Library/Application Support/DVSynq` |
| Start-up log | `~/Library/Application Support/DVSynq/logs/startup.log` |
| Saved output and downloads | `~/Downloads` |

To remove DVSynq, delete the app, that folder, `/usr/local/bin/dvsynq` and the Keychain item **DVSynq AI vault key**.

## Troubleshooting

| Problem | Fix |
|---|---|
| "DVSynq cannot be opened" | System Settings → Privacy & Security → **Open Anyway** |
| No route to host for a machine on your network | System Settings → Privacy & Security → **Local Network** → allow DVSynq, then reconnect |
| Saved passwords are asked for again | Unlock the login Keychain and choose **Always Allow** when asked |
| `kubectl` not found in a local tab | Set PATH in `~/.zprofile`, then restart DVSynq |
| RDP does not open | Install **Windows App** from the App Store |
| No window appears | Read `startup.log`, or run `/Applications/DVSynq.app/Contents/MacOS/DVSynq --browser` |
| Check the installation | Run `/Applications/DVSynq.app/Contents/MacOS/DVSynq --smoke` |
