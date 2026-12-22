# Mac test report: DVSynq AI 1.1.31

Run on GitHub's macOS machines by [mac.yml](../../../.github/workflows/mac.yml), against real macOS OpenSSH servers. Key presses go through macOS, and results are checked outside the app: files on the host, the pasteboard, the Keychain and HTTP answers through a tunnel.

| | Apple silicon | Intel |
|---|---|---|
| macOS | 15.8.3 | 15.8.3 |
| Native window | 20/20 steps, 70 checks | 20/20 steps, 70 checks |
| Installed app from the DMG | 15/15 checks | 15/15 checks |

## Not covered

- A real Kubernetes cluster. These Macs cannot run one; the Kube panel was tested on Linux with a stand-in `kubectl`.
- A live cloud AI model. The AI steps use a local server that speaks the same protocol.
- RDP, VNC and serial connections, and Macs running macOS 14.

## Native window

| Step | Checks |
|---|---|
| M01 Start: native window and menu bar | ✓ running on macOS<br>✓ page runs in the native WKWebView window<br>✓ status bar shows the version<br>✓ system font and Menlo terminal font<br>✓ open-file limit raised for many sessions<br>✓ macOS menu bar in the usual order |
| M02 Import SuperPuTTY sessions | ✓ 7 sessions imported from SuperPuTTY XML<br>✓ folders kept |
| M03 SSH login typed on the keyboard | ✓ password asked inside the terminal, like PuTTY<br>✓ logged in to real OpenSSH with a typed password<br>✓ typed command ran on the host as opsuser |
| M04 Copy, paste and Control keys | ✓ Unicode typed and shown<br>✓ Command+C puts the selection on the Mac pasteboard<br>✓ Command+V pastes once, UTF-8 intact<br>✓ Control+C goes to the shell and interrupts it<br>✓ Control+A moves to the start of the line (not Select All) |
| M05 Find in a real macOS log | ✓ Command+F opens Find<br>✓ a match is selected in the terminal |
| M06 Mac keyboard shortcuts | ✓ Option+Command+F opens Find and Replace<br>✓ Command + and Command 0 zoom and restore<br>✓ Command+K clears scrollback<br>✓ Command+/ opens the shortcut guide with Mac keys |
| M07 Local shell on this Mac | ✓ local tab connected<br>✓ login shell with UTF-8 and colours<br>✓ Homebrew is on PATH |
| M08 Four sites in a grid, passwords from the Keychain vault | ✓ four site tabs logged in with passwords from the vault<br>✓ each tab shows its own site<br>✓ saved passwords are encrypted, never plain or base64<br>✓ the vault key is in the login Keychain<br>✓ secrets file readable only by the user |
| M09 Multi-run on four hosts | ✓ one command on four hosts; the site that differs stands out |
| M10 Transfer: SFTP upload, SCP fallback | ✓ remote folder listed over SFTP<br>✓ 6 MB upload over SFTP is identical on the host<br>✓ download falls back to SCP when the server has no SFTP |
| M11 Save files from the native window | ✓ Command+S saves the tab's output to Downloads<br>✓ Save scrollback writes a file<br>✓ a toast offers Show in Finder |
| M12 Tunnels with real traffic, busy port detection | ✓ HTTP through a local forward (-L)<br>✓ HTTP through a SOCKS forward (-D)<br>✓ a port another program holds on all interfaces is reported busy<br>✓ the program holding it is named (lsof)<br>✓ the reason is in plain words |
| M13 Pulse monitoring of Mac hosts | ✓ load, CPU count, memory, disk and uptime read from a Mac host<br>✓ memory total matches the machine |
| M14 Local OCR reads a screenshot | ✓ text read from a screenshot, offline |
| M15 Light, dark and brand themes | ✓ light theme applied<br>✓ dark theme applied<br>✓ brand theme applied |
| M16 Native prompt: rename a tab | ✓ text prompts work as native dialogs |
| M17 Dialogs from the macOS menu bar | ✓ menu bar action opens settings<br>✓ settings: no Windows-only wording<br>✓ settings: fits without sideways scrolling<br>✓ settings: expected text<br>✓ menu bar action opens vault<br>✓ vault: no Windows-only wording<br>✓ vault: fits without sideways scrolling<br>✓ vault: expected text<br>✓ menu bar action opens network-tools<br>✓ network-tools: no Windows-only wording<br>✓ network-tools: fits without sideways scrolling<br>✓ menu bar action opens about<br>✓ about: no Windows-only wording<br>✓ about: fits without sideways scrolling<br>✓ about: expected text |
| M18 Data survives a restart | ✓ saved password decrypts after reopening the data folder<br>✓ sessions persist |
| M19 DVSynq Brain: approve a command (local test model) | ✓ the command waits for approval<br>✓ after approval it ran in the visible terminal and the answer uses its output |
| M20 No page errors | ✓ no JavaScript errors in the whole run<br>✓ app memory stays reasonable with 7 sessions |

## Installed app

- ✓ DMG mounts with the app and an Applications shortcut
- ✓ code signature is intact
- ✓ version command
- ✓ installation checks (--smoke)
- ✓ self-test: SSH, SFTP, tunnel, agent (--selftest)
- ✓ window opened from Finder in 5 s
- ✓ data folder is in ~/Library/Application Support/DVSynq
- ✓ commands find Homebrew tools although Finder starts apps with a bare PATH
- ✓ dvsynq connect opens the session in the running window
- ✓ SSH session in the installed app runs typed commands
- ✓ opening it again keeps one copy
- ✓ password saved encrypted, key in the Keychain
- ✓ Command+Q asks, then quits
- ✓ second start in 2 s
- ✓ saved password still works after a restart (Keychain read)
