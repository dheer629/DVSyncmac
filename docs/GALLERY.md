# DVSynq AI 1.1.37 · feature gallery

[User guide](USER_GUIDE.md) · [Project overview](../README.md) · [Guide figure index](SCREENSHOTS.md) · [Test results](validation/1.1.37/README.md)

Every picture was captured on a Mac (Apple silicon, macOS 15) during an end-to-end run against real macOS OpenSSH servers. The first two sections show the native window and the installed app. The other suites run the same app in WebKit with Mac keys. Click a picture for full size.

**249 scenarios, 1070 checks and 361 screenshots.**

## Contents

- [Session tree, Change Settings and views](#session-tree-change-settings-and-views)
- [Installed app](#installed-app)
- [Native Mac window](#native-mac-window) · 20 scenarios, 70 checks
- [Workspace, sessions and terminals](#workspace-sessions-and-terminals) · 70 scenarios, 214 checks
- [Formatting, Page view, spelling and safe commands](#formatting-page-view-spelling-and-safe-commands) · 14 scenarios, 69 checks
- [PuTTY / SuperPuTTY import and tunnels](#putty--superputty-import-and-tunnels) · 15 scenarios, 79 checks
- [Every PuTTY setting](#every-putty-setting) · 29 scenarios, 103 checks
- [Settings, text tools, network tools and menus](#settings-text-tools-network-tools-and-menus) · 10 scenarios, 99 checks
- [DVSynq Brain (AI helpers)](#dvsynq-brain-ai-helpers) · 18 scenarios, 95 checks
- [DVSynq modules: Connect, Transfer, Kube, Pulse, Memory, Flow, Insight, Vault and the command line](#dvsynq-modules-connect-transfer-kube-pulse-memory-flow-insight-vault-and-the-command-line) · 47 scenarios, 214 checks
- [Local document search](#local-document-search) · 13 scenarios, 53 checks
- [Notepad++-style tools and text from images](#notepad-style-tools-and-text-from-images) · 13 scenarios, 74 checks

## Session tree, Change Settings and views

**The session tree starts with every folder collapsed.**

[![The session tree starts with every folder collapsed.](images/1.1.37/guide/tree-collapsed.jpg)](images/1.1.37/guide/tree-collapsed.jpg)

**Right-click empty space for Expand all folders and Collapse all folders.**

[![Right-click empty space for Expand all folders and Collapse all folders.](images/1.1.37/guide/tree-menu.jpg)](images/1.1.37/guide/tree-menu.jpg)

**Opening the CHARLIE session connects its gateway first, then connects through the gateway's SOCKS tunnel.**

[![Opening the CHARLIE session connects its gateway first, then connects through the gateway's SOCKS tunnel.](images/1.1.37/guide/interdependent.jpg)](images/1.1.37/guide/interdependent.jpg)

**Hover a session to see its host, user, proxy and the session that provides it, tunnels and open tabs.**

[![Hover a session to see its host, user, proxy and the session that provides it, tunnels and open tabs.](images/1.1.37/guide/tree-hover.jpg)](images/1.1.37/guide/tree-hover.jpg)

**Check tunnels on the CHARLIE session: its SOCKS proxy is reachable and provided by the gateway session.**

[![Check tunnels on the CHARLIE session: its SOCKS proxy is reachable and provided by the gateway session.](images/1.1.37/guide/check-tunnels-proxy.jpg)](images/1.1.37/guide/check-tunnels-proxy.jpg)

**Check tunnels on the gateway: the SOCKS listener and the -L forward, each tested through the server.**

[![Check tunnels on the gateway: the SOCKS listener and the -L forward, each tested through the server.](images/1.1.37/guide/check-tunnels-gateway.jpg)](images/1.1.37/guide/check-tunnels-gateway.jpg)

**Change Settings, Session page: host, connection type, the Saved Sessions list with Load / Save / Delete, and close-on-exit.**

[![Change Settings, Session page: host, connection type, the Saved Sessions list with Load / Save / Delete, and close-on-exit.](images/1.1.37/guide/settings-session.jpg)](images/1.1.37/guide/settings-session.jpg)

**Window page: fixed columns and rows, scrollback with a Max button, and the tab title.**

[![Window page: fixed columns and rows, scrollback with a Max button, and the tab title.](images/1.1.37/guide/settings-window.jpg)](images/1.1.37/guide/settings-window.jpg)

**Appearance page: font, size and cursor for this session.**

[![Appearance page: font, size and cursor for this session.](images/1.1.37/guide/settings-appearance.jpg)](images/1.1.37/guide/settings-appearance.jpg)

**Proxy page: the SOCKS proxy, Test proxy now, and Connect this session first.**

[![Proxy page: the SOCKS proxy, Test proxy now, and Connect this session first.](images/1.1.37/guide/settings-proxy.jpg)](images/1.1.37/guide/settings-proxy.jpg)

**Tunnels page on the gateway's open tab: its forwards are marked running; Add / Remove and Apply change them live.**

[![Tunnels page on the gateway's open tab: its forwards are marked running; Add / Remove and Apply change them live.](images/1.1.37/guide/settings-tunnels.jpg)](images/1.1.37/guide/settings-tunnels.jpg)

**A saved session's settings: filter the Saved Sessions list, then Load, Save, Delete or Open.**

[![A saved session's settings: filter the Saved Sessions list, then Load, Save, Delete or Open.](images/1.1.37/guide/settings-saved-sessions.jpg)](images/1.1.37/guide/settings-saved-sessions.jpg)

**View menu: Always show host/IP in the session tree, Command bar, and the minimal view.**

[![View menu: Always show host/IP in the session tree, Command bar, and the minimal view.](images/1.1.37/guide/view-menu.jpg)](images/1.1.37/guide/view-menu.jpg)

**Command bar hidden: the terminal uses the full height. Multi-tab brings it back.**

[![Command bar hidden: the terminal uses the full height. Multi-tab brings it back.](images/1.1.37/guide/cmdbar-hidden.jpg)](images/1.1.37/guide/cmdbar-hidden.jpg)

**View → Always show host/IP adds the address column to the session tree.**

[![View → Always show host/IP adds the address column to the session tree.](images/1.1.37/guide/tree-hosts.jpg)](images/1.1.37/guide/tree-hosts.jpg)

**Find an open terminal by name, host or status.**

[![Find an open terminal by name, host or status.](images/1.1.37/guide/switch-terminal.jpg)](images/1.1.37/guide/switch-terminal.jpg)

**Help → Keyboard shortcuts: the searchable list of shortcuts.**

[![Help → Keyboard shortcuts: the searchable list of shortcuts.](images/1.1.37/guide/keyboard-guide.jpg)](images/1.1.37/guide/keyboard-guide.jpg)

**OpenAI offers ChatGPT plan sign-in and a separate API key option.**

[![OpenAI offers ChatGPT plan sign-in and a separate API key option.](images/1.1.37/guide/signin-openai.jpg)](images/1.1.37/guide/signin-openai.jpg)

**Select Desktop app registration to load a Google OAuth client file.**

[![Select Desktop app registration to load a Google OAuth client file.](images/1.1.37/guide/signin-gemini.jpg)](images/1.1.37/guide/signin-gemini.jpg)

**Microsoft sign-in uses a public desktop client and your Azure resource.**

[![Microsoft sign-in uses a public desktop client and your Azure resource.](images/1.1.37/guide/signin-azure.jpg)](images/1.1.37/guide/signin-azure.jpg)

**The evidence-only action is separated from workflows that can use tools.**

[![The evidence-only action is separated from workflows that can use tools.](images/1.1.37/guide/insight.jpg)](images/1.1.37/guide/insight.jpg)

**The tab color picker helps distinguish open sessions.**

[![The tab color picker helps distinguish open sessions.](images/1.1.37/guide/tab-colour.jpg)](images/1.1.37/guide/tab-colour.jpg)

**Export options let you control which settings travel with the backup.**

[![Export options let you control which settings travel with the backup.](images/1.1.37/guide/export.jpg)](images/1.1.37/guide/export.jpg)

**New MOP window with the Memory option.**

[![New MOP window with the Memory option.](images/1.1.37/guide/mop-new.jpg)](images/1.1.37/guide/mop-new.jpg)

**Memory search finds the MOP that was just created.**

[![Memory search finds the MOP that was just created.](images/1.1.37/guide/mop-memory.jpg)](images/1.1.37/guide/mop-memory.jpg)

## Installed app

DVSynq.app installed from the DMG and started from Finder.

**The DMG**

[![The DMG](images/1.1.37/app/app-01-dmg.jpg)](images/1.1.37/app/app-01-dmg.jpg)

**First start**

[![First start](images/1.1.37/app/app-02-first-start.jpg)](images/1.1.37/app/app-02-first-start.jpg)

**SSH session**

[![SSH session](images/1.1.37/app/app-03-ssh-session.jpg)](images/1.1.37/app/app-03-ssh-session.jpg)

**Settings**

[![Settings](images/1.1.37/app/app-04-settings.jpg)](images/1.1.37/app/app-04-settings.jpg)

**Quit confirm**

[![Quit confirm](images/1.1.37/app/app-05-quit-confirm.jpg)](images/1.1.37/app/app-05-quit-confirm.jpg)

**Second start**

[![Second start](images/1.1.37/app/app-06-second-start.jpg)](images/1.1.37/app/app-06-second-start.jpg)

## Native Mac window

The app's own window, used through real key presses. Results are checked outside the app: files on the host, the pasteboard, the Keychain and HTTP answers through a tunnel.

20 scenarios · 70 checks · all passed

### M01 · Start: native window and menu bar

Checked (6): running on macOS; page runs in the native WKWebView window; status bar shows the version; system font and Menlo terminal font; open-file limit raised for many sessions; macOS menu bar in the usual order.

[![Start: native window and menu bar](images/1.1.37/native/M01-start.jpg)](images/1.1.37/native/M01-start.jpg)

[![Start: native window and menu bar](images/1.1.37/native/desktop-menu-bar.jpg)](images/1.1.37/native/desktop-menu-bar.jpg)

### M02 · Import SuperPuTTY sessions

Checked (2): 7 sessions imported from SuperPuTTY XML; folders kept.

[![Import SuperPuTTY sessions](images/1.1.37/native/M02-import-superputty-sessions.jpg)](images/1.1.37/native/M02-import-superputty-sessions.jpg)

### M03 · SSH login typed on the keyboard

Checked (3): password asked inside the terminal, like PuTTY; logged in to real OpenSSH with a typed password; typed command ran on the host as opsuser.

[![SSH login typed on the keyboard](images/1.1.37/native/M03-ssh-login-typed-on-the-keyboard.jpg)](images/1.1.37/native/M03-ssh-login-typed-on-the-keyboard.jpg)

### M04 · Copy, paste and Control keys

Checked (5): Unicode typed and shown; Command+C puts the selection on the Mac pasteboard; Command+V pastes once, UTF-8 intact; Control+C goes to the shell and interrupts it; Control+A moves to the start of the line (not Select All).

[![Copy, paste and Control keys](images/1.1.37/native/M04-copy-paste-and-control-keys.jpg)](images/1.1.37/native/M04-copy-paste-and-control-keys.jpg)

### M05 · Find in a real macOS log

Checked (2): Command+F opens Find; a match is selected in the terminal.

[![Find in a real macOS log](images/1.1.37/native/M05-find-in-a-real-macos-log.jpg)](images/1.1.37/native/M05-find-in-a-real-macos-log.jpg)

### M06 · Mac keyboard shortcuts

Checked (4): Option+Command+F opens Find and Replace; Command + and Command 0 zoom and restore; Command+K clears scrollback; Command+/ opens the shortcut guide with Mac keys.

[![Mac keyboard shortcuts](images/1.1.37/native/M06-shortcuts.jpg)](images/1.1.37/native/M06-shortcuts.jpg)

### M07 · Local shell on this Mac

Checked (3): local tab connected; login shell with UTF-8 and colours; Homebrew is on PATH.

[![Local shell on this Mac](images/1.1.37/native/M07-local-shell-on-this-mac.jpg)](images/1.1.37/native/M07-local-shell-on-this-mac.jpg)

### M08 · Four sites in a grid, passwords from the Keychain vault

Checked (5): four site tabs logged in with passwords from the vault; each tab shows its own site; saved passwords are encrypted, never plain or base64; the vault key is in the login Keychain; secrets file readable only by the user.

[![Four sites in a grid, passwords from the Keychain vault](images/1.1.37/native/M08-four-sites-grid.jpg)](images/1.1.37/native/M08-four-sites-grid.jpg)

### M09 · Multi-run on four hosts

Checked (1): one command on four hosts; the site that differs stands out.

[![Multi-run on four hosts](images/1.1.37/native/M09-multi-run-on-four-hosts.jpg)](images/1.1.37/native/M09-multi-run-on-four-hosts.jpg)

### M10 · Transfer: SFTP upload, SCP fallback

Checked (3): remote folder listed over SFTP; 6 MB upload over SFTP is identical on the host; download falls back to SCP when the server has no SFTP.

[![Transfer: SFTP upload, SCP fallback](images/1.1.37/native/M10-transfer.jpg)](images/1.1.37/native/M10-transfer.jpg)

### M11 · Save files from the native window

Checked (3): Command+S saves the tab's output to Downloads; Save scrollback writes a file; a toast offers Show in Finder.

[![Save files from the native window](images/1.1.37/native/M11-save-output.jpg)](images/1.1.37/native/M11-save-output.jpg)

[![Save files from the native window](images/1.1.37/native/save-output.jpg)](images/1.1.37/native/save-output.jpg)

### M12 · Tunnels with real traffic, busy port detection

Checked (5): HTTP through a local forward (-L); HTTP through a SOCKS forward (-D); a port another program holds on all interfaces is reported busy; the program holding it is named (lsof); the reason is in plain words.

[![Tunnels with real traffic, busy port detection](images/1.1.37/native/M12-tunnels.jpg)](images/1.1.37/native/M12-tunnels.jpg)

### M13 · Pulse monitoring of Mac hosts

Checked (2): load, CPU count, memory, disk and uptime read from a Mac host; memory total matches the machine.

[![Pulse monitoring of Mac hosts](images/1.1.37/native/M13-pulse.jpg)](images/1.1.37/native/M13-pulse.jpg)

### M14 · Local OCR reads a screenshot

Checked (1): text read from a screenshot, offline.

[![Local OCR reads a screenshot](images/1.1.37/native/M14-ocr.jpg)](images/1.1.37/native/M14-ocr.jpg)

### M15 · Light, dark and brand themes

Checked (3): light theme applied; dark theme applied; brand theme applied.

[![Light, dark and brand themes](images/1.1.37/native/M15-themes.jpg)](images/1.1.37/native/M15-themes.jpg)

[![Light, dark and brand themes](images/1.1.37/native/theme-light.jpg)](images/1.1.37/native/theme-light.jpg)

[![Light, dark and brand themes](images/1.1.37/native/theme-dark.jpg)](images/1.1.37/native/theme-dark.jpg)

[![Light, dark and brand themes](images/1.1.37/native/theme-brand.jpg)](images/1.1.37/native/theme-brand.jpg)

### M16 · Native prompt: rename a tab

Checked (1): text prompts work as native dialogs.

[![Native prompt: rename a tab](images/1.1.37/native/M16-rename.jpg)](images/1.1.37/native/M16-rename.jpg)

[![Native prompt: rename a tab](images/1.1.37/native/native-prompt.jpg)](images/1.1.37/native/native-prompt.jpg)

### M17 · Dialogs from the macOS menu bar

Checked (15): menu bar action opens settings; settings: no Windows-only wording; settings: fits without sideways scrolling; settings: expected text; menu bar action opens vault; vault: no Windows-only wording; ….

[![Dialogs from the macOS menu bar](images/1.1.37/native/M17-menus.jpg)](images/1.1.37/native/M17-menus.jpg)

[![Dialogs from the macOS menu bar](images/1.1.37/native/dialog-settings.jpg)](images/1.1.37/native/dialog-settings.jpg)

[![Dialogs from the macOS menu bar](images/1.1.37/native/dialog-vault.jpg)](images/1.1.37/native/dialog-vault.jpg)

[![Dialogs from the macOS menu bar](images/1.1.37/native/dialog-network-tools.jpg)](images/1.1.37/native/dialog-network-tools.jpg)

[![Dialogs from the macOS menu bar](images/1.1.37/native/dialog-about.jpg)](images/1.1.37/native/dialog-about.jpg)

### M18 · Data survives a restart

Checked (2): saved password decrypts after reopening the data folder; sessions persist.

[![Data survives a restart](images/1.1.37/native/M18-persistence.jpg)](images/1.1.37/native/M18-persistence.jpg)

### M19 · DVSynq Brain: approve a command (local test model)

Checked (2): the command waits for approval; after approval it ran in the visible terminal and the answer uses its output.

[![DVSynq Brain: approve a command (local test model)](images/1.1.37/native/M19-ai-brain.jpg)](images/1.1.37/native/M19-ai-brain.jpg)

[![DVSynq Brain: approve a command (local test model)](images/1.1.37/native/ai-approval.jpg)](images/1.1.37/native/ai-approval.jpg)

### M20 · No page errors

Checked (2): no JavaScript errors in the whole run; app memory stays reasonable with 7 sessions.

[![No page errors](images/1.1.37/native/M20-final.jpg)](images/1.1.37/native/M20-final.jpg)

## Workspace, sessions and terminals

Sessions and import, terminal views, MultiExec, command bar, snippets, search, logging, SFTP, tunnels, network tools, scripts, layouts, knowledge base, MOP, AI attachments, settings, themes and accessibility.

70 scenarios · 214 checks · all passed

### S01 · Start DVSynq (empty workspace)

Checked (2): app loaded with token auth; status bar shows version.

[![Start DVSynq (empty workspace)](images/1.1.37/ui/S01_Start_DVSynq__empty_workspace_.jpg)](images/1.1.37/ui/S01_Start_DVSynq__empty_workspace_.jpg)

### S02 · Theme menu: Light (white background, system colours)

Checked (2): Light theme applied (white, system colours); panels are white (Canvas system colour).

[![Theme menu: Light (white background, system colours)](images/1.1.37/ui/S02_Theme_menu__Light__white_background__system_colo.jpg)](images/1.1.37/ui/S02_Theme_menu__Light__white_background__system_colo.jpg)

### S03 · Import SuperPuTTY Sessions.XML

Checked (2): 2 sessions imported from SuperPuTTY XML; folders preserved (E2E/ALPHA, E2E/CHARLIE).

[![Import SuperPuTTY Sessions.XML](images/1.1.37/ui/S03_Import_SuperPuTTY_Sessions_XML.jpg)](images/1.1.37/ui/S03_Import_SuperPuTTY_Sessions_XML.jpg)

### S04 · Import OpenSSH config (with LocalForward)

Checked (1): ssh_config host imported with its LocalForward.

[![Import OpenSSH config (with LocalForward)](images/1.1.37/ui/S04_Import_OpenSSH_config__with_LocalForward_.jpg)](images/1.1.37/ui/S04_Import_OpenSSH_config__with_LocalForward_.jpg)

### S05 · New session editor (password, logon action, startup command, logging)

Checked (2): session saved in E2E/UI; password stored encrypted (not in sessions.json).

[![New session editor (password, logon action, startup command, logging)](images/1.1.37/ui/S05_New_session_editor__password__logon_action__star.jpg)](images/1.1.37/ui/S05_New_session_editor__password__logon_action__star.jpg)

[![New session editor (password, logon action, startup command, logging)](images/1.1.37/ui/S05a_session_editor.jpg)](images/1.1.37/ui/S05a_session_editor.jpg)

### S06 · Credential vault identity (shared by sessions)

Checked (1): identity saved in vault.

[![Credential vault identity (shared by sessions)](images/1.1.37/ui/S06_Credential_vault_identity__shared_by_sessions_.jpg)](images/1.1.37/ui/S06_Credential_vault_identity__shared_by_sessions_.jpg)

### S07 · Connect (double-click) + logon actions + startup commands

Checked (4): connected to real OpenSSH; logon action (expect/send) ran; startup command ran; remote shell works (whoami = opsuser).

[![Connect (double-click) + logon actions + startup commands](images/1.1.37/ui/S07_Connect__double_click____logon_actions___startup.jpg)](images/1.1.37/ui/S07_Connect__double_click____logon_actions___startup.jpg)

### S08 · Keyword highlighting on a real log

Checked (2): ERROR highlighted red (SecureCRT keyword rules); WARN highlighted yellow.

[![Keyword highlighting on a real log](images/1.1.37/ui/S08_Keyword_highlighting_on_a_real_log.jpg)](images/1.1.37/ui/S08_Keyword_highlighting_on_a_real_log.jpg)

### S09 · Connect using the vault identity

Checked (1): connected with vault identity (no password prompt).

[![Connect using the vault identity](images/1.1.37/ui/S09_Connect_using_the_vault_identity.jpg)](images/1.1.37/ui/S09_Connect_using_the_vault_identity.jpg)

[![Connect using the vault identity](images/1.1.37/ui/S09a_password_prompt.jpg)](images/1.1.37/ui/S09a_password_prompt.jpg)

### S10 · Terminal fits above the command bar (no hidden last line)

Checked (4): 1600x940: last terminal row is above the command bar and the view is on the newest line; 1366x768: last terminal row is above the command bar and the view is on the newest line; 1920x1050: last terminal row is above the command bar and the view is on the newest line; scrollback defaults to 100,000 lines.

[![Terminal fits above the command bar (no hidden last line)](images/1.1.37/ui/S10_Terminal_fits_above_the_command_bar__no_hidden_l.jpg)](images/1.1.37/ui/S10_Terminal_fits_above_the_command_bar__no_hidden_l.jpg)

### S11 · Active tab stands out; background output is flagged

Checked (4): current tab has a distinct surface, explicit label and 7:1 text contrast; window title names the session you are in; background tab with new output gets the activity marker; the marker clears when you switch to it.

[![Active tab stands out; background output is flagged](images/1.1.37/ui/S11_Active_tab_stands_out__background_output_is_flag.jpg)](images/1.1.37/ui/S11_Active_tab_stands_out__background_output_is_flag.jpg)

### S12 · Quick connect user@host:port with password prompt

Checked (3): password asked in the terminal (opsuser@127.0.0.1's password:); quick connect + password typed in the terminal -> connected; the password is never shown.

[![Quick connect user@host:port with password prompt](images/1.1.37/ui/S12_Quick_connect_user_host_port_with_password_promp.jpg)](images/1.1.37/ui/S12_Quick_connect_user_host_port_with_password_promp.jpg)

[![Quick connect user@host:port with password prompt](images/1.1.37/ui/S12a_multiexec.jpg)](images/1.1.37/ui/S12a_multiexec.jpg)

### S13 · Views: grid, split vertical, split horizontal

Checked (6): grid view; split-v view; split-v switches in place; split-h view; split-h switches in place; one current terminal.

[![Views: grid, split vertical, split horizontal](images/1.1.37/ui/S13_Views__grid__split_vertical__split_horizontal.jpg)](images/1.1.37/ui/S13_Views__grid__split_vertical__split_horizontal.jpg)

### S14 · Command bar broadcast to selected tabs

Checked (5): no implicit recipient; recipient preview; tab 1 received; tab 2 received; tab 3 (not selected) untouched.

[![Command bar broadcast to selected tabs](images/1.1.37/ui/S14_Command_bar_broadcast_to_selected_tabs.jpg)](images/1.1.37/ui/S14_Command_bar_broadcast_to_selected_tabs.jpg)

[![Command bar broadcast to selected tabs](images/1.1.37/ui/S14a_command_builder.jpg)](images/1.1.37/ui/S14a_command_builder.jpg)

### S15 · MultiExec (MobaXterm-style mirrored typing)

Checked (5): keyboard broadcast warning; typed once, ran in tab 1; mirrored to tab 2; unchecked terminal excluded; leaving confirmed group stops mirroring.

[![MultiExec (MobaXterm-style mirrored typing)](images/1.1.37/ui/S15_MultiExec__MobaXterm_style_mirrored_typing_.jpg)](images/1.1.37/ui/S15_MultiExec__MobaXterm_style_mirrored_typing_.jpg)

### S16 · Snippet stops on focus change without retargeting

Checked (3): first line reached original tab; focus change cancelled remaining lines; new focus received no lines.

[![Snippet stops on focus change without retargeting](images/1.1.37/ui/S16_Snippet_stops_on_focus_change_without_retargetin.jpg)](images/1.1.37/ui/S16_Snippet_stops_on_focus_change_without_retargetin.jpg)

### S17 · Button bar snippet

Checked (1): button-bar snippet ran df -h.

[![Button bar snippet](images/1.1.37/ui/S17_Button_bar_snippet.jpg)](images/1.1.37/ui/S17_Button_bar_snippet.jpg)

### S18 · Command builder snippet with {{placeholder}} choices

Checked (1): builder filled placeholder and ran it (real svc-b.log).

[![Command builder snippet with {{placeholder}} choices](images/1.1.37/ui/S18_Command_builder_snippet_with___placeholder___cho.jpg)](images/1.1.37/ui/S18_Command_builder_snippet_with___placeholder___cho.jpg)

[![Command builder snippet with {{placeholder}} choices](images/1.1.37/ui/S18a_remote_editor.jpg)](images/1.1.37/ui/S18a_remote_editor.jpg)

### S19 · Mac search shortcuts in a terminal and scratch copy

Checked (5): Find all reveals a hidden toolbar; F3 selects text in the terminal; Replace all edits only the copy; Undo restores the copy; Esc closes the find bar, then the dialog.

[![Mac search shortcuts in a terminal and scratch copy](images/1.1.37/ui/S19_Mac_search_shortcuts_in_a_terminal_and_scratch_c.jpg)](images/1.1.37/ui/S19_Mac_search_shortcuts_in_a_terminal_and_scratch_c.jpg)

### S20 · Find in scrollback (⇧⌘F)

Checked (1): find box opened.

[![Find in scrollback (⇧⌘F)](images/1.1.37/ui/S20_Find_in_scrollback____F_.jpg)](images/1.1.37/ui/S20_Find_in_scrollback____F_.jpg)

### S21 · Macro record + replay

Checked (2): macro recorded; macro replayed.

[![Macro record + replay](images/1.1.37/ui/S21_Macro_record___replay.jpg)](images/1.1.37/ui/S21_Macro_record___replay.jpg)

### S22 · Session logging + log viewer

Checked (3): session log file is being written; log has timestamped lines with real output; log viewer lists it.

[![Session logging + log viewer](images/1.1.37/ui/S22_Session_logging___log_viewer.jpg)](images/1.1.37/ui/S22_Session_logging___log_viewer.jpg)

[![Session logging + log viewer](images/1.1.37/ui/S22a_doctor_port_in_use.jpg)](images/1.1.37/ui/S22a_doctor_port_in_use.jpg)

### S23 · SFTP browser: list, upload, download

Checked (3): SFTP lists /home/opsuser/logs; upload landed on host byte-identical; download returns the remote file.

[![SFTP browser: list, upload, download](images/1.1.37/ui/S23_SFTP_browser__list__upload__download.jpg)](images/1.1.37/ui/S23_SFTP_browser__list__upload__download.jpg)

### S24 · SFTP remote editor, rename, delete

Checked (4): remote file saved via SFTP editor; rename on host (content moved); no error toasts; delete on host.

[![SFTP remote editor, rename, delete](images/1.1.37/ui/S24_SFTP_remote_editor__rename__delete.jpg)](images/1.1.37/ui/S24_SFTP_remote_editor__rename__delete.jpg)

### S25 · Create -L tunnel in the UI (Find free port)

Checked (1): -L tunnel running; real sshd banner through it.

[![Create -L tunnel in the UI (Find free port)](images/1.1.37/ui/S25_Create__L_tunnel_in_the_UI__Find_free_port_.jpg)](images/1.1.37/ui/S25_Create__L_tunnel_in_the_UI__Find_free_port_.jpg)

### S26 · Create SOCKS5 (-D) tunnel

Checked (1): SOCKS5 CONNECT through -D reaches real sshd.

[![Create SOCKS5 (-D) tunnel](images/1.1.37/ui/S26_Create_SOCKS5___D__tunnel.jpg)](images/1.1.37/ui/S26_Create_SOCKS5___D__tunnel.jpg)

### S27 · Tunnel Doctor on real hardened sshd (AllowTcpForwarding no)

Checked (3): start refused by live probe -> Tunnel Doctor opened automatically; root cause: AllowTcpForwarding (live probe on real sshd); fix offered with impact warning.

[![Tunnel Doctor on real hardened sshd (AllowTcpForwarding no)](images/1.1.37/ui/S27_Tunnel_Doctor_on_real_hardened_sshd__AllowTcpFor.jpg)](images/1.1.37/ui/S27_Tunnel_Doctor_on_real_hardened_sshd__AllowTcpFor.jpg)

### S28 · Tunnel Doctor: port in use -> Apply fix

Checked (2): port conflict diagnosed + fix applied after confirm; tunnel restarted on the free port and works.

[![Tunnel Doctor: port in use -> Apply fix](images/1.1.37/ui/S28_Tunnel_Doctor__port_in_use____Apply_fix.jpg)](images/1.1.37/ui/S28_Tunnel_Doctor__port_in_use____Apply_fix.jpg)

### S29 · Tunnel manager overview

Checked (1): tunnel list shows running + failed tunnels.

[![Tunnel manager overview](images/1.1.37/ui/S29_Tunnel_manager_overview.jpg)](images/1.1.37/ui/S29_Tunnel_manager_overview.jpg)

### S30 · Network tools: port scan with banners

Checked (2): port scan finds real sshd on 2222 and 2223; service banner captured.

[![Network tools: port scan with banners](images/1.1.37/ui/S30_Network_tools__port_scan_with_banners.jpg)](images/1.1.37/ui/S30_Network_tools__port_scan_with_banners.jpg)

### S31 · JWT decoder

Checked (1): subject, roles and validity decoded offline.

[![JWT decoder](images/1.1.37/ui/S31_JWT_decoder.jpg)](images/1.1.37/ui/S31_JWT_decoder.jpg)

[![JWT decoder](images/1.1.37/ui/S31a_palette.jpg)](images/1.1.37/ui/S31a_palette.jpg)

### S32 · SecureCRT-style Python script (dt API)

Checked (1): Python script opened a session and ran a real command.

[![SecureCRT-style Python script (dt API)](images/1.1.37/ui/S32_SecureCRT_style_Python_script__dt_API_.jpg)](images/1.1.37/ui/S32_SecureCRT_style_Python_script__dt_API_.jpg)

### S33 · Layouts: save, close all, restore

Checked (2): layout saved; layout restored 4 tabs.

[![Layouts: save, close all, restore](images/1.1.37/ui/S33_Layouts__save__close_all__restore.jpg)](images/1.1.37/ui/S33_Layouts__save__close_all__restore.jpg)

### S34 · Knowledge base search + article

Checked (1): offline knowledge base finds the tunnel guide.

[![Knowledge base search + article](images/1.1.37/ui/S34_Knowledge_base_search___article.jpg)](images/1.1.37/ui/S34_Knowledge_base_search___article.jpg)

### S35 · MOP generator (txt / pdf / html / md) + Documents panel

Checked (4): Notepad++ txt (CRLF) with literal commands; native PDF valid; html + md also written; the MOP is also filed in the local RAG folder (kb/MOP).

[![MOP generator (txt / pdf / html / md) + Documents panel](images/1.1.37/ui/S35_MOP_generator__txt___pdf___html___md____Document.jpg)](images/1.1.37/ui/S35_MOP_generator__txt___pdf___html___md____Document.jpg)

### S36 · A new MOP is searchable in Memory (automatic RAG folder)

Checked (1): Memory finds the new MOP at once, no upload needed.

[![A new MOP is searchable in Memory (automatic RAG folder)](images/1.1.37/ui/S36_A_new_MOP_is_searchable_in_Memory__automatic_RAG.jpg)](images/1.1.37/ui/S36_A_new_MOP_is_searchable_in_Memory__automatic_RAG.jpg)

### S37 · AI chat attachments: image, log, PDF, XLSX, ZIP, terminal capture

Checked (4): 6 attachments pending (5 files + terminal capture); uploaded + classified; XLSX text extracted locally; PDF text extracted locally.

[![AI chat attachments: image, log, PDF, XLSX, ZIP, terminal capture](images/1.1.37/ui/S37_AI_chat_attachments__image__log__PDF__XLSX__ZIP_.jpg)](images/1.1.37/ui/S37_AI_chat_attachments__image__log__PDF__XLSX__ZIP_.jpg)

### S38 · Command palette (⇧⌘P)

Checked (2): typed text went to the palette, not the shell; palette switched the theme.

[![Command palette (⇧⌘P)](images/1.1.37/ui/S38_Command_palette____P_.jpg)](images/1.1.37/ui/S38_Command_palette____P_.jpg)

### S39 · Settings: theme swatches (app + terminal colours)

Checked (2): theme swatch applies live; terminal follows with white scheme.

[![Settings: theme swatches (app + terminal colours)](images/1.1.37/ui/S39_Settings__theme_swatches__app___terminal_colours.jpg)](images/1.1.37/ui/S39_Settings__theme_swatches__app___terminal_colours.jpg)

### S40 · Settings: AI providers + OpenRouter sign-in

Checked (2): 16 AI providers listed; Sign in with OpenRouter button present.

[![Settings: AI providers + OpenRouter sign-in](images/1.1.37/ui/S40_Settings__AI_providers___OpenRouter_sign_in.jpg)](images/1.1.37/ui/S40_Settings__AI_providers___OpenRouter_sign_in.jpg)

### S41 · Duplicate tab + reconnect

Checked (2): duplicate tab opened + connected; reconnect works.

[![Duplicate tab + reconnect](images/1.1.37/ui/S41_Duplicate_tab___reconnect.jpg)](images/1.1.37/ui/S41_Duplicate_tab___reconnect.jpg)

### S42 · Export sessions as OpenSSH config

Checked (1): ssh_config export.

[![Export sessions as OpenSSH config](images/1.1.37/ui/S42_evidence.jpg)](images/1.1.37/ui/S42_evidence.jpg)

### S43 · Session context menu: delete

Checked (1): session deleted via context menu.

[![Session context menu: delete](images/1.1.37/ui/S43_Session_context_menu__delete.jpg)](images/1.1.37/ui/S43_Session_context_menu__delete.jpg)

### S44 · Hot-button toolbar above the terminals

Checked (3): hot-button toolbar above the terminals (>= 25 buttons); toolbar sits directly above the terminal area; every hot button has a tooltip.

[![Hot-button toolbar above the terminals](images/1.1.37/ui/S44_Hot_button_toolbar_above_the_terminals.jpg)](images/1.1.37/ui/S44_Hot_button_toolbar_above_the_terminals.jpg)

### S45 · Find in all tabs -> Search results panel (Notepad++ style)

Checked (6): ⇧⌘H focuses Find in all tabs; Find all searches every tab (results grouped by tab); Search results panel opens docked at the bottom; clicking a result jumps to the tab and selects the match; F4 moves to the next result; previous searches kept (collapsible history).

[![Find in all tabs -> Search results panel (Notepad++ style)](images/1.1.37/ui/S45_Find_in_all_tabs____Search_results_panel__Notepa.jpg)](images/1.1.37/ui/S45_Find_in_all_tabs____Search_results_panel__Notepa.jpg)

### S46 · Mark all + bookmarks (⌘F2 / F2)

Checked (5): Mark all highlights matches; bookmark added on a line; next-bookmark scrolls to it; bookmarks listed in the results panel; Clear marks.

[![Mark all + bookmarks (⌘F2 / F2)](images/1.1.37/ui/S46_Mark_all___bookmarks___F2___F2_.jpg)](images/1.1.37/ui/S46_Mark_all___bookmarks___F2___F2_.jpg)

### S47 · Filter lines (grep the output, invert, context)

Checked (4): results use the full width of the dialog; Filter lines keeps only matching lines; invert (grep -v) works; context lines (±N).

[![Filter lines (grep the output, invert, context)](images/1.1.37/ui/S47_Filter_lines__grep_the_output__invert__context_.jpg)](images/1.1.37/ui/S47_Filter_lines__grep_the_output__invert__context_.jpg)

[![Filter lines (grep the output, invert, context)](images/1.1.37/ui/S47a_filter_lines.jpg)](images/1.1.37/ui/S47a_filter_lines.jpg)

### S48 · Compare two tabs side by side

Checked (3): compare two tabs shows added/removed lines; side-by-side diff rows coloured; unified diff available.

[![Compare two tabs side by side](images/1.1.37/ui/S48_Compare_two_tabs_side_by_side.jpg)](images/1.1.37/ui/S48_Compare_two_tabs_side_by_side.jpg)

[![Compare two tabs side by side](images/1.1.37/ui/S48a_compare_tabs.jpg)](images/1.1.37/ui/S48a_compare_tabs.jpg)

### S49 · Text workbench (Notepad++ TextFX-style tools)

Checked (9): extract pod names; extract IPs; epoch -> date; error/warning lines; JSON pretty; JSON -> YAML; ….

[![Text workbench (Notepad++ TextFX-style tools)](images/1.1.37/ui/S49_Text_workbench__Notepad___TextFX_style_tools_.jpg)](images/1.1.37/ui/S49_Text_workbench__Notepad___TextFX_style_tools_.jpg)

[![Text workbench (Notepad++ TextFX-style tools)](images/1.1.37/ui/S49a_text_workbench.jpg)](images/1.1.37/ui/S49a_text_workbench.jpg)

### S50 · Regex tester + save / copy output

Checked (5): regex tester highlights matches + groups; grep command generated; Save output downloads the tab text; Copy output to clipboard; ⋯ menu lists more tools.

[![Regex tester + save / copy output](images/1.1.37/ui/S50_Regex_tester___save___copy_output.jpg)](images/1.1.37/ui/S50_Regex_tester___save___copy_output.jpg)

[![Regex tester + save / copy output](images/1.1.37/ui/S50a_regex_tester.jpg)](images/1.1.37/ui/S50a_regex_tester.jpg)

### S51 · Workspace: resize docks with splitters

Checked (4): left dock resized by dragging the splitter; dock width applied on screen; double-click splitter restores default size; terminal re-fitted after resize.

[![Workspace: resize docks with splitters](images/1.1.37/ui/S51_Workspace__resize_docks_with_splitters.jpg)](images/1.1.37/ui/S51_Workspace__resize_docks_with_splitters.jpg)

### S52 · Workspace: drag panels to dock bottom / onto another group

Checked (4): drop-zone overlay shows 'Dock bottom'; Snippets dragged into the bottom dock; bottom dock visible with Snippets tree; Tools dropped onto right group as a tab.

[![Workspace: drag panels to dock bottom / onto another group](images/1.1.37/ui/S52_Workspace__drag_panels_to_dock_bottom___onto_ano.jpg)](images/1.1.37/ui/S52_Workspace__drag_panels_to_dock_bottom___onto_ano.jpg)

### S53 · Workspace: split a dock into resizable panes

Checked (3): left dock split into 2 panes; pane splitter resizes the stacked panes; panel ⋮ menu offers dock/float/split/close/reset.

[![Workspace: split a dock into resizable panes](images/1.1.37/ui/S53_Workspace__split_a_dock_into_resizable_panes.jpg)](images/1.1.37/ui/S53_Workspace__split_a_dock_into_resizable_panes.jpg)

### S54 · Workspace: float a panel as a movable, resizable window

Checked (4): SFTP floats as its own window; window moved by dragging its title bar; window resized from its corner; floating SFTP still lists remote files.

[![Workspace: float a panel as a movable, resizable window](images/1.1.37/ui/S54_Workspace__float_a_panel_as_a_movable__resizable.jpg)](images/1.1.37/ui/S54_Workspace__float_a_panel_as_a_movable__resizable.jpg)

### S55 · Workspace: layout persists across restart + View menu

Checked (4): layout saved to ui_layout.json; custom layout restored after restart; floating window restored; View menu lists panels, docks, focus and Reset view.

[![Workspace: layout persists across restart + View menu](images/1.1.37/ui/S55_Workspace__layout_persists_across_restart___View.jpg)](images/1.1.37/ui/S55_Workspace__layout_persists_across_restart___View.jpg)

### S56 · Workspace: focus mode + Reset view (⇧⌘0)

Checked (4): focus mode hides all docks; ⇧⌘0 resets to the default layout; saved layout file removed; default panels usable again.

[![Workspace: focus mode + Reset view (⇧⌘0)](images/1.1.37/ui/S56_Workspace__focus_mode___Reset_view____0_.jpg)](images/1.1.37/ui/S56_Workspace__focus_mode___Reset_view____0_.jpg)

### S57 · Theme gallery: dvsynq

Checked (4): dvsynq applied; terminal (CLI) really renders the scheme background #07090D; distinct look (toolbar colour + accent differ from every other theme); coloured CLI output visible in the terminal.

[![Theme gallery: dvsynq](images/1.1.37/ui/S57_Theme_gallery__dvsynq.jpg)](images/1.1.37/ui/S57_Theme_gallery__dvsynq.jpg)

### S58 · Theme gallery: windows-light

Checked (6): windows-light applied; terminal (CLI) really renders the scheme background #ffffff; white/light CLI background (#ffffff); distinct look (toolbar colour + accent differ from every other theme); uses Windows system colours (Canvas, Highlight, CanvasText); coloured CLI output visible in the terminal.

[![Theme gallery: windows-light](images/1.1.37/ui/S58_Theme_gallery__windows_light.jpg)](images/1.1.37/ui/S58_Theme_gallery__windows_light.jpg)

### S59 · Theme gallery: system

Checked (3): system applied; terminal (CLI) really renders the scheme background #ffffff; coloured CLI output visible in the terminal.

[![Theme gallery: system](images/1.1.37/ui/S59_Theme_gallery__system.jpg)](images/1.1.37/ui/S59_Theme_gallery__system.jpg)

### S60 · Theme gallery: windows-dark

Checked (4): windows-dark applied; terminal (CLI) really renders the scheme background #0c0c0c; distinct look (toolbar colour + accent differ from every other theme); coloured CLI output visible in the terminal.

[![Theme gallery: windows-dark](images/1.1.37/ui/S60_Theme_gallery__windows_dark.jpg)](images/1.1.37/ui/S60_Theme_gallery__windows_dark.jpg)

### S61 · Theme gallery: light

Checked (5): light applied; terminal (CLI) really renders the scheme background #fafafa; white/light CLI background (#fafafa); distinct look (toolbar colour + accent differ from every other theme); coloured CLI output visible in the terminal.

[![Theme gallery: light](images/1.1.37/ui/S61_Theme_gallery__light.jpg)](images/1.1.37/ui/S61_Theme_gallery__light.jpg)

### S62 · Theme gallery: midnight

Checked (4): midnight applied; terminal (CLI) really renders the scheme background #0b0e14; distinct look (toolbar colour + accent differ from every other theme); coloured CLI output visible in the terminal.

[![Theme gallery: midnight](images/1.1.37/ui/S62_Theme_gallery__midnight.jpg)](images/1.1.37/ui/S62_Theme_gallery__midnight.jpg)

### S63 · Theme gallery: solarized-light

Checked (5): solarized-light applied; terminal (CLI) really renders the scheme background #fdf6e3; white/light CLI background (#fdf6e3); distinct look (toolbar colour + accent differ from every other theme); coloured CLI output visible in the terminal.

[![Theme gallery: solarized-light](images/1.1.37/ui/S63_Theme_gallery__solarized_light.jpg)](images/1.1.37/ui/S63_Theme_gallery__solarized_light.jpg)

### S64 · Theme gallery: solarized-dark

Checked (4): solarized-dark applied; terminal (CLI) really renders the scheme background #002b36; distinct look (toolbar colour + accent differ from every other theme); coloured CLI output visible in the terminal.

[![Theme gallery: solarized-dark](images/1.1.37/ui/S64_Theme_gallery__solarized_dark.jpg)](images/1.1.37/ui/S64_Theme_gallery__solarized_dark.jpg)

### S65 · Theme gallery: dracula

Checked (4): dracula applied; terminal (CLI) really renders the scheme background #282a36; distinct look (toolbar colour + accent differ from every other theme); coloured CLI output visible in the terminal.

[![Theme gallery: dracula](images/1.1.37/ui/S65_Theme_gallery__dracula.jpg)](images/1.1.37/ui/S65_Theme_gallery__dracula.jpg)

### S66 · Theme gallery: nord

Checked (4): nord applied; terminal (CLI) really renders the scheme background #2e3440; distinct look (toolbar colour + accent differ from every other theme); coloured CLI output visible in the terminal.

[![Theme gallery: nord](images/1.1.37/ui/S66_Theme_gallery__nord.jpg)](images/1.1.37/ui/S66_Theme_gallery__nord.jpg)

### S67 · Theme gallery: high-contrast

Checked (4): high-contrast applied; terminal (CLI) really renders the scheme background #000000; distinct look (toolbar colour + accent differ from every other theme); coloured CLI output visible in the terminal.

[![Theme gallery: high-contrast](images/1.1.37/ui/S67_Theme_gallery__high_contrast.jpg)](images/1.1.37/ui/S67_Theme_gallery__high_contrast.jpg)

### S68 · Theme gallery: matrix

Checked (4): matrix applied; terminal (CLI) really renders the scheme background #000800; distinct look (toolbar colour + accent differ from every other theme); coloured CLI output visible in the terminal.

[![Theme gallery: matrix](images/1.1.37/ui/S68_Theme_gallery__matrix.jpg)](images/1.1.37/ui/S68_Theme_gallery__matrix.jpg)

### S69 · System theme follows Light/dark mode live (white CLI in light mode)

Checked (2): System theme + Dark mode -> Dark (dark CLI); System theme + Light mode -> Light (white CLI).

[![System theme follows Light/dark mode live (white CLI in light mode)](images/1.1.37/ui/S69_System_theme_follows_Light_dark_mode_live__white.jpg)](images/1.1.37/ui/S69_System_theme_follows_Light_dark_mode_live__white.jpg)

[![System theme follows Light/dark mode live (white CLI in light mode)](images/1.1.37/ui/S69a_system_dark.jpg)](images/1.1.37/ui/S69a_system_dark.jpg)

### S70 · High Contrast mode: app follows the system colours

Checked (2): High Contrast (forced colours) overrides the app theme with system colours; the CLI switches to a high-contrast scheme too.

[![High Contrast mode: app follows the system colours](images/1.1.37/ui/S70_High_Contrast_mode__app_follows_the_system_colou.jpg)](images/1.1.37/ui/S70_High_Contrast_mode__app_follows_the_system_colou.jpg)

[![High Contrast mode: app follows the system colours](images/1.1.37/ui/S70a_forced_colours.jpg)](images/1.1.37/ui/S70a_forced_colours.jpg)

## Formatting, Page view, spelling and safe commands

Format bar, Page view, Brain spelling, terminal switcher, Find and Replace, recipients, MultiExec groups, AI command review, connection pinning, Safe diagnosis, keyboard guide and AI settings.

14 scenarios · 69 checks · all passed

### S01 · Two real SSH tabs with output

Checked (3): ALPHA-gw: real SSH tab connected with sample output; BRAVO-gw: real SSH tab connected with sample output; format bar is visible above the terminal.

[![Two real SSH tabs with output](images/1.1.37/features/S01_Two_real_SSH_tabs_with_output.jpg)](images/1.1.37/features/S01_Two_real_SSH_tabs_with_output.jpg)

### S02 · Format bar: − / + / size box / Ctrl± / ⌘wheel / Reset

Checked (10): + twice: 14 -> 16 px on the active tab; zoom applies to every open tab (All tabs); size field shows the new size; − shrinks by 1 px; typing 20 in the size box sets 20 px; ⌘zooms in from the keyboard; ….

[![Format bar: − / + / size box / Ctrl± / ⌘wheel / Reset](images/1.1.37/features/S02_Format_bar__________size_box___Ctrl_____wheel___.jpg)](images/1.1.37/features/S02_Format_bar__________size_box___Ctrl_____wheel___.jpg)

### S03 · Format bar: bold, italic, underline, strike, fonts, spacing, colours, Save default

Checked (14): B makes the terminal text bold; B button shows pressed; I renders the text in italics; U and S add underline and strikethrough; font choice applies to the other tab too; sans-serif fonts are offered for the terminal; ….

[![Format bar: bold, italic, underline, strike, fonts, spacing, colours, Save default](images/1.1.37/features/S03_Format_bar__bold__italic__underline__strike__fon.jpg)](images/1.1.37/features/S03_Format_bar__bold__italic__underline__strike__fon.jpg)

[![Format bar: bold, italic, underline, strike, fonts, spacing, colours, Save default](images/1.1.37/features/S03a_format_bar_styled.jpg)](images/1.1.37/features/S03a_format_bar_styled.jpg)

### S04 · Page view: snapshot with reading fonts and formatting

Checked (6): Page view shows the terminal's real output; Page view uses a reading font (Georgia, Word-style); Page view bold; Page view zoom follows the terminal; closing Page view returns to the live terminal; Page view never wrote anything to the shell.

[![Page view: snapshot with reading fonts and formatting](images/1.1.37/features/S04_Page_view__snapshot_with_reading_fonts_and_forma.jpg)](images/1.1.37/features/S04_Page_view__snapshot_with_reading_fonts_and_forma.jpg)

[![Page view: snapshot with reading fonts and formatting](images/1.1.37/features/S04a_page_view.jpg)](images/1.1.37/features/S04a_page_view.jpg)

### S05 · Brain spelling: offline suggestions, DevOps words ignored

Checked (5): spelling suggestions appear under the AI box; suggestions are correct (plese → please, chek → check); commands and DevOps words are not flagged; clicking a suggestion fixes that word only; dictionary catches words outside the common-typo list (deploymnet → deployment).

[![Brain spelling: offline suggestions, DevOps words ignored](images/1.1.37/features/S05_Brain_spelling__offline_suggestions__DevOps_word.jpg)](images/1.1.37/features/S05_Brain_spelling__offline_suggestions__DevOps_word.jpg)

[![Brain spelling: offline suggestions, DevOps words ignored](images/1.1.37/features/S05a_spelling.jpg)](images/1.1.37/features/S05a_spelling.jpg)

### S06 · Switch terminal with ⇧⌘Space

Checked (2): ⇧⌘Space opens the switcher and filters by name; choosing it makes BRAVO the current terminal.

[![Switch terminal with ⇧⌘Space](images/1.1.37/features/S06_Switch_terminal_with___Space.jpg)](images/1.1.37/features/S06_Switch_terminal_with___Space.jpg)

### S07 · Find and Replace in editable text

Checked (2): ⌥⌘F Replace all changes every match in the editor; the terminal's own output was not changed.

[![Find and Replace in editable text](images/1.1.37/features/S07_Find_and_Replace_in_editable_text.jpg)](images/1.1.37/features/S07_Find_and_Replace_in_editable_text.jpg)

[![Find and Replace in editable text](images/1.1.37/features/S07a_replace.jpg)](images/1.1.37/features/S07a_replace.jpg)

### S08 · Command bar shows recipients and keeps the command when none is connected

Checked (4): command bar names its recipient before sending; no checked tab -> 'No target'; with no recipient the command stays in the bar; and nothing was sent to any terminal.

[![Command bar shows recipients and keeps the command when none is connected](images/1.1.37/features/S08_Command_bar_shows_recipients_and_keeps_the_comma.jpg)](images/1.1.37/features/S08_Command_bar_shows_recipients_and_keeps_the_comma.jpg)

### S09 · MultiExec needs a checked, confirmed group and stops when it changes

Checked (5): MultiExec will not start without a checked group; with both tabs checked and confirmed, MultiExec turns on; the stop button lists both recipients; typing is mirrored to both real terminals; changing the group turns MultiExec off.

[![MultiExec needs a checked, confirmed group and stops when it changes](images/1.1.37/features/S09_MultiExec_needs_a_checked__confirmed_group_and_s.jpg)](images/1.1.37/features/S09_MultiExec_needs_a_checked__confirmed_group_and_s.jpg)

[![MultiExec needs a checked, confirmed group and stops when it changes](images/1.1.37/features/S09a_multiexec.jpg)](images/1.1.37/features/S09a_multiexec.jpg)

### S10 · AI commands are shown in the target terminal and run only after approval (auto and ask)

Checked (8): auto: the command waits for approval and has not run; auto: the approval card names the target terminal; auto: after approval it runs in the visible terminal; auto: it ran once, only in ALPHA; ask: the command waits for approval and has not run; ask: the approval card names the target terminal; ….

[![AI commands are shown in the target terminal and run only after approval (auto and ask)](images/1.1.37/features/S10_AI_commands_are_shown_in_the_target_terminal_and.jpg)](images/1.1.37/features/S10_AI_commands_are_shown_in_the_target_terminal_and.jpg)

[![AI commands are shown in the target terminal and run only after approval (auto and ask)](images/1.1.37/features/S10a_approval.jpg)](images/1.1.37/features/S10a_approval.jpg)

### S11 · Commands stay pinned to the connection they were sent to

Checked (2): reconnect gives the tab a new connection id; a command addressed to the old connection is rejected.

[![Commands stay pinned to the connection they were sent to](images/1.1.37/features/S11_Commands_stay_pinned_to_the_connection_they_were.jpg)](images/1.1.37/features/S11_Commands_stay_pinned_to_the_connection_they_were.jpg)

### S12 · Safe diagnosis: local review, masking, signals and report

Checked (5): 'Use last 300 lines' loads the terminal output; Review locally masks the IMSI before anything is shared; local signals find the error and the crash loop; nothing was sent to the AI before approval; Save report writes a plain-text incident report.

[![Safe diagnosis: local review, masking, signals and report](images/1.1.37/features/S12_Safe_diagnosis__local_review__masking__signals_a.jpg)](images/1.1.37/features/S12_Safe_diagnosis__local_review__masking__signals_a.jpg)

[![Safe diagnosis: local review, masking, signals and report](images/1.1.37/features/S12a_safe_diagnosis.jpg)](images/1.1.37/features/S12a_safe_diagnosis.jpg)

### S13 · Searchable keyboard guide

Checked (1): keyboard guide lists Mac shortcuts.

[![Searchable keyboard guide](images/1.1.37/features/S13_Searchable_keyboard_guide.jpg)](images/1.1.37/features/S13_Searchable_keyboard_guide.jpg)

### S14 · AI settings: provider list and browser sign-in

Checked (2): provider list has 16 providers; OpenRouter offers browser sign-in.

[![AI settings: provider list and browser sign-in](images/1.1.37/features/S14_AI_settings__provider_list_and_browser_sign_in.jpg)](images/1.1.37/features/S14_AI_settings__provider_list_and_browser_sign_in.jpg)

[![AI settings: provider list and browser sign-in](images/1.1.37/features/S14a_ai_settings.jpg)](images/1.1.37/features/S14a_ai_settings.jpg)

## PuTTY / SuperPuTTY import and tunnels

Importing PuTTY and SuperPuTTY sessions, -L / -D / -R forwards carrying real traffic, PuTTY-style Change Settings, Check tunnels and Tunnel Doctor.

15 scenarios · 79 checks · all passed

### S01 · Import SuperPuTTY Sessions.XML + PuTTY .reg together (Tools -> Import)

Checked (5): Sessions.XML imported (3 SuperPuTTY sessions); putty_sessions.reg (UTF-16 reg export) imported, Default Settings skipped; SuperPuTTY session linked to its PuTTY session (file order XML -> REG); serial session shown as COM3 @ 9600; results table lists every session with its tunnels.

[![Import SuperPuTTY Sessions.XML + PuTTY .reg together (Tools -> Import)](images/1.1.37/tunnels/S01_Import_SuperPuTTY_Sessions_XML___PuTTY__reg_toge.jpg)](images/1.1.37/tunnels/S01_Import_SuperPuTTY_Sessions_XML___PuTTY__reg_toge.jpg)

[![Import SuperPuTTY Sessions.XML + PuTTY .reg together (Tools -> Import)](images/1.1.37/tunnels/S01a_import_dialog.jpg)](images/1.1.37/tunnels/S01a_import_dialog.jpg)

### S02 · Imported fields mapped correctly (folders, ports, forwards, keepalive, proxy, serial)

Checked (11): PuTTY: name URL-decoded, user@host split, port, folder; PuTTY PortForwardings -> L, D (4D), R tunnels; PuTTY keepalive (PingIntervalSecs) and terminal type; PuTTY SSH proxy (ProxyMethod 6) -> DVSynq jump host; PuTTY serial session; SuperPuTTY folder tree kept (PROD/ALPHA); ….

[![Imported fields mapped correctly (folders, ports, forwards, keepalive, proxy, serial)](images/1.1.37/tunnels/S02_Imported_fields_mapped_correctly__folders__ports.jpg)](images/1.1.37/tunnels/S02_Imported_fields_mapped_correctly__folders__ports.jpg)

### S03 · Session editor shows the imported tunnels

Checked (2): PuTTY-style Tunnels page lists the inherited forwards; settings window has the PuTTY categories.

[![Session editor shows the imported tunnels](images/1.1.37/tunnels/S03_Session_editor_shows_the_imported_tunnels.jpg)](images/1.1.37/tunnels/S03_Session_editor_shows_the_imported_tunnels.jpg)

[![Session editor shows the imported tunnels](images/1.1.37/tunnels/S03a_session_editor_tunnels.jpg)](images/1.1.37/tunnels/S03a_session_editor_tunnels.jpg)

### S04 · PuTTY session: -L, -D (SOCKS5), -R tunnels carry real traffic

Checked (8): password asked in the terminal for the imported PuTTY session; connected to real sshd; PuTTY: 3 tunnels started with the tab; PuTTY: -L 49502 -> web server through SSH; PuTTY: -D 49503 SOCKS5 CONNECT -> web server; PuTTY: -R 49504 on the SSH server -> back to this PC; PuTTY: live connection counters (each tunnel used once); ….

[![PuTTY session: -L, -D (SOCKS5), -R tunnels carry real traffic](images/1.1.37/tunnels/S04_PuTTY_session___L___D__SOCKS5____R_tunnels_carry.jpg)](images/1.1.37/tunnels/S04_PuTTY_session___L___D__SOCKS5____R_tunnels_carry.jpg)

### S05 · Change Settings on an open tab: add and remove a forward live

Checked (5): Tunnels page marks the forwards running on this connection; Check tunnels: L forwards verified through the server, D and R listed; Apply started L49526 on the open connection (real traffic); the change was saved to the session; Remove + Apply stopped it again.

[![Change Settings on an open tab: add and remove a forward live](images/1.1.37/tunnels/S05_Change_Settings_on_an_open_tab__add_and_remove_a.jpg)](images/1.1.37/tunnels/S05_Change_Settings_on_an_open_tab__add_and_remove_a.jpg)

[![Change Settings on an open tab: add and remove a forward live](images/1.1.37/tunnels/S05a_change_settings_tunnels.jpg)](images/1.1.37/tunnels/S05a_change_settings_tunnels.jpg)

[![Change Settings on an open tab: add and remove a forward live](images/1.1.37/tunnels/S05b_check_tunnels.jpg)](images/1.1.37/tunnels/S05b_check_tunnels.jpg)

### S06 · SuperPuTTY session using a PuTTY saved session: same tunnels work

Checked (9): closing the tab stops its tunnels (port freed); SuperPuTTY session connected; SuperPuTTY (via PuTTY session): 3 tunnels started with the tab; SuperPuTTY (via PuTTY session): -L 49502 -> web server through SSH; SuperPuTTY (via PuTTY session): -D 49503 SOCKS5 CONNECT -> web server; SuperPuTTY (via PuTTY session): -R 49504 on the SSH server -> back to this PC; ….

[![SuperPuTTY session using a PuTTY saved session: same tunnels work](images/1.1.37/tunnels/S06_SuperPuTTY_session_using_a_PuTTY_saved_session__.jpg)](images/1.1.37/tunnels/S06_SuperPuTTY_session_using_a_PuTTY_saved_session__.jpg)

### S07 · SuperPuTTY ExtraArgs (-L -D -R) tunnels carry real traffic

Checked (8): SuperPuTTY ExtraArgs session connected; ExtraArgs: 3 tunnels started with the tab; ExtraArgs: -L 49506 -> web server through SSH; ExtraArgs: -D 49507 SOCKS5 CONNECT -> web server; ExtraArgs: -R 49508 on the SSH server -> back to this PC; ExtraArgs: live connection counters (each tunnel used once); ….

[![SuperPuTTY ExtraArgs (-L -D -R) tunnels carry real traffic](images/1.1.37/tunnels/S07_SuperPuTTY_ExtraArgs___L__D__R__tunnels_carry_re.jpg)](images/1.1.37/tunnels/S07_SuperPuTTY_ExtraArgs___L__D__R__tunnels_carry_re.jpg)

### S08 · PuTTY session on hardened sshd: refused forward reported + Tunnel Doctor

Checked (6): hardened sshd session connects (shell works); forward refused by AllowTcpForwarding no is reported as a notification when used, not silent; nothing is written into the shell session; the tunnel shows the refusal as its error; Tunnel Doctor opens and names AllowTcpForwarding as root cause; Doctor offers a fix with an impact warning.

[![PuTTY session on hardened sshd: refused forward reported + Tunnel Doctor](images/1.1.37/tunnels/S08_PuTTY_session_on_hardened_sshd__refused_forward_.jpg)](images/1.1.37/tunnels/S08_PuTTY_session_on_hardened_sshd__refused_forward_.jpg)

[![PuTTY session on hardened sshd: refused forward reported + Tunnel Doctor](images/1.1.37/tunnels/S08a_tunnel_doctor.jpg)](images/1.1.37/tunnels/S08a_tunnel_doctor.jpg)

### S09 · Saved tunnel (Tunnels panel) using an imported PuTTY session

Checked (2): password saved at first connect is reused (no prompt); saved tunnel on an imported session (own SSH connection) works.

[![Saved tunnel (Tunnels panel) using an imported PuTTY session](images/1.1.37/tunnels/S09_Saved_tunnel__Tunnels_panel__using_an_imported_P.jpg)](images/1.1.37/tunnels/S09_Saved_tunnel__Tunnels_panel__using_an_imported_P.jpg)

### S10 · Export to OpenSSH config and re-import (round trip)

Checked (2): OpenSSH export contains LocalForward / DynamicForward / RemoteForward; re-import of exported config keeps the 3 forwards.

[![Export to OpenSSH config and re-import (round trip)](images/1.1.37/tunnels/S10_evidence.jpg)](images/1.1.37/tunnels/S10_evidence.jpg)

### S11 · PuTTY .ppk keys and an EC2 .pem on a key-only server (EC2 style)

Checked (10): PuTTY sessions with .ppk keys imported; PublicKeyFile -> key file, user ec2-user, port 2225; Ed25519 .ppk (v3): connected to the key-only server without any password; logged in as ec2-user; RSA .ppk (v2, older PuTTYgen): connected; passphrase-protected .ppk: terminal asks 'Passphrase for the private key'; ….

[![PuTTY .ppk keys and an EC2 .pem on a key-only server (EC2 style)](images/1.1.37/tunnels/S11_PuTTY__ppk_keys_and_an_EC2__pem_on_a_key_only_se.jpg)](images/1.1.37/tunnels/S11_PuTTY__ppk_keys_and_an_EC2__pem_on_a_key_only_se.jpg)

[![PuTTY .ppk keys and an EC2 .pem on a key-only server (EC2 style)](images/1.1.37/tunnels/S11a_ec2_ppk_connected.jpg)](images/1.1.37/tunnels/S11a_ec2_ppk_connected.jpg)

[![PuTTY .ppk keys and an EC2 .pem on a key-only server (EC2 style)](images/1.1.37/tunnels/S11b_import_key.jpg)](images/1.1.37/tunnels/S11b_import_key.jpg)

[![PuTTY .ppk keys and an EC2 .pem on a key-only server (EC2 style)](images/1.1.37/tunnels/S11c_key_only_advice.jpg)](images/1.1.37/tunnels/S11c_key_only_advice.jpg)

### S12 · Tunnel overview after all imports

Checked (1): overview: saved + per-tab tunnels visible.

[![Tunnel overview after all imports](images/1.1.37/tunnels/S12_Tunnel_overview_after_all_imports.jpg)](images/1.1.37/tunnels/S12_Tunnel_overview_after_all_imports.jpg)

### S13 · PuTTY key: import a .ppk in the session editor

Checked (3): Import key… reads a PuTTYgen v3 key: type, protection and fingerprint shown; the key is copied into the data folder, readable only by this user; session saved with the key.

[![PuTTY key: import a .ppk in the session editor](images/1.1.37/tunnels/S13_PuTTY_key__import_a__ppk_in_the_session_editor.jpg)](images/1.1.37/tunnels/S13_PuTTY_key__import_a__ppk_in_the_session_editor.jpg)

[![PuTTY key: import a .ppk in the session editor](images/1.1.37/tunnels/S13a_import_ppk.jpg)](images/1.1.37/tunnels/S13a_import_ppk.jpg)

### S14 · PuTTY key: connect with the passphrase on real OpenSSH

Checked (3): asks for the passphrase in the terminal, says when it is wrong; the passphrase is never shown; logged in with the .ppk key, no password.

[![PuTTY key: connect with the passphrase on real OpenSSH](images/1.1.37/tunnels/S14_PuTTY_key__connect_with_the_passphrase_on_real_O.jpg)](images/1.1.37/tunnels/S14_PuTTY_key__connect_with_the_passphrase_on_real_O.jpg)

### S15 · PuTTY key: sessions from a .reg export connect with their .ppk

Checked (4): 3 PuTTY sessions with key files imported; BRAVO rsa v2 ppk: opens at once with its key, nothing asked; CHARLIE ecdsa v3 ppk: opens at once with its key, nothing asked; key file missing on this computer: named in the terminal, password still works.

[![PuTTY key: sessions from a .reg export connect with their .ppk](images/1.1.37/tunnels/S15_PuTTY_key__sessions_from_a__reg_export_connect_w.jpg)](images/1.1.37/tunnels/S15_PuTTY_key__sessions_from_a__reg_export_connect_w.jpg)

## Every PuTTY setting

Terminal, Window, Selection, Connection, SSH, Telnet, Raw and Serial settings, each checked on a real server, a real proxy or a serial line, and the import of all of them from PuTTY.

29 scenarios · 103 checks · all passed

### S01 · Session: save, filter, load, delete, folder, colour, notes

Checked (3): Save stores name, folder, tab colour and notes; filter finds it, Load brings all of it back; Delete asks, then removes the saved session.

[![Session: save, filter, load, delete, folder, colour, notes](images/1.1.37/putty/S01_Session__save__filter__load__delete__folder__col.jpg)](images/1.1.37/putty/S01_Session__save__filter__load__delete__folder__col.jpg)

[![Session: save, filter, load, delete, folder, colour, notes](images/1.1.37/putty/S01a_session_page.jpg)](images/1.1.37/putty/S01a_session_page.jpg)

### S02 · Session: close window on exit (always, never, only on clean exit)

Checked (4): always, exit code 3: tab closes; clean, exit code 0: tab closes; clean, exit code 3: tab stays; never, exit code 0: tab stays.

[![Session: close window on exit (always, never, only on clean exit)](images/1.1.37/putty/S02_Session__close_window_on_exit__always__never__on.jpg)](images/1.1.37/putty/S02_Session__close_window_on_exit__always__never__on.jpg)

### S03 · Logging: all session output to a file

Checked (1): everything the server sent is in the log file.

[![Logging: all session output to a file](images/1.1.37/putty/S03_Logging__all_session_output_to_a_file.jpg)](images/1.1.37/putty/S03_Logging__all_session_output_to_a_file.jpg)

### S04 · Terminal: implicit CR in LF, keyword highlighting

Checked (4): implicit CR in every LF on: next line starts at column 0; implicit CR in every LF off: next line starts at column 6; keyword highlighting on: ERROR is coloured; keyword highlighting off: plain text.

[![Terminal: implicit CR in LF, keyword highlighting](images/1.1.37/putty/S04_Terminal__implicit_CR_in_LF__keyword_highlightin.jpg)](images/1.1.37/putty/S04_Terminal__implicit_CR_in_LF__keyword_highlightin.jpg)

### S05 · Terminal: local echo auto / on / off on real telnet negotiation

Checked (8): server does not echo, local echo auto: typing is shown once; server does not echo, local echo auto: the server got the line; server echoes, local echo auto: typing is shown once; server echoes, local echo auto: the server got the line; server does not echo, local echo on: typing is shown once; server does not echo, local echo on: the server got the line; ….

[![Terminal: local echo auto / on / off on real telnet negotiation](images/1.1.37/putty/S05_Terminal__local_echo_auto___on___off_on_real_tel.jpg)](images/1.1.37/putty/S05_Terminal__local_echo_auto___on___off_on_real_tel.jpg)

### S06 · Keyboard: the Backspace key

Checked (2): Backspace set to Control-?: the server receives 0x7f; Backspace set to ctrl-h: the server receives 0x08.

[![Keyboard: the Backspace key](images/1.1.37/putty/S06_Keyboard__the_Backspace_key.jpg)](images/1.1.37/putty/S06_Keyboard__the_Backspace_key.jpg)

### S07 · Bell: none, visual, beep

Checked (3): none: nothing happens; visual: tab flashes; sound: beep plays.

[![Bell: none, visual, beep](images/1.1.37/putty/S07_Bell__none__visual__beep.jpg)](images/1.1.37/putty/S07_Bell__none__visual__beep.jpg)

### S08 · Features: bracketed paste, title set by the server

Checked (4): bracketed paste disabled: plain text is sent; server title allowed: the tab is renamed; bracketed paste left on: the server sees the markers; server title not allowed: the tab keeps its name.

[![Features: bracketed paste, title set by the server](images/1.1.37/putty/S08_Features__bracketed_paste__title_set_by_the_serv.jpg)](images/1.1.37/putty/S08_Features__bracketed_paste__title_set_by_the_serv.jpg)

### S09 · Window: columns, rows, scrollback, title, automatic size

Checked (4): the server sees 100 columns and 20 rows; window title shown on the tab; scrollback keeps 200 lines plus the screen; 0 x 0: the terminal follows the window size.

[![Window: columns, rows, scrollback, title, automatic size](images/1.1.37/putty/S09_Window__columns__rows__scrollback__title__automa.jpg)](images/1.1.37/putty/S09_Window__columns__rows__scrollback__title__automa.jpg)

[![Window: columns, rows, scrollback, title, automatic size](images/1.1.37/putty/S09a_window_page.jpg)](images/1.1.37/putty/S09a_window_page.jpg)

### S10 · Appearance and Colours: font, size, cursor, blink, scheme

Checked (4): font and size used on screen; cursor is an underline that does not blink; colour scheme of this session only; other sessions keep the global look.

[![Appearance and Colours: font, size, cursor, blink, scheme](images/1.1.37/putty/S10_Appearance_and_Colours__font__size__cursor__blin.jpg)](images/1.1.37/putty/S10_Appearance_and_Colours__font__size__cursor__blin.jpg)

[![Appearance and Colours: font, size, cursor, blink, scheme](images/1.1.37/putty/S10a_appearance_page.jpg)](images/1.1.37/putty/S10a_appearance_page.jpg)

### S11 · Behaviour: warn before closing

Checked (2): warn before closing on: asks, and No keeps the tab; warn before closing off: closes at once.

[![Behaviour: warn before closing](images/1.1.37/putty/S11_Behaviour__warn_before_closing.jpg)](images/1.1.37/putty/S11_Behaviour__warn_before_closing.jpg)

### S12 · Translation: all 8 character sets, both directions

Checked (8): utf-8: € is shown and sent as the right bytes; latin-1: é is shown and sent as the right bytes; cp1252: € is shown and sent as the right bytes; cp437: ═ is shown and sent as the right bytes; cp850: ß is shown and sent as the right bytes; koi8-r: Я is shown and sent as the right bytes; ….

[![Translation: all 8 character sets, both directions](images/1.1.37/putty/S12_Translation__all_8_character_sets__both_directio.jpg)](images/1.1.37/putty/S12_Translation__all_8_character_sets__both_directio.jpg)

### S13 · Selection: right mouse button, copy on select

Checked (5): copy on select on; right mouse button pastes; Shift + right click still opens the menu; copy on select off; right mouse button opens the menu.

[![Selection: right mouse button, copy on select](images/1.1.37/putty/S13_Selection__right_mouse_button__copy_on_select.jpg)](images/1.1.37/putty/S13_Selection__right_mouse_button__copy_on_select.jpg)

### S14 · Connection: seconds between keepalives, 0 = off

Checked (3): keepalive every second: packets on the idle line; 0 = off: the idle line stays silent; telnet: NOP sent as keepalive.

[![Connection: seconds between keepalives, 0 = off](images/1.1.37/putty/S14_Connection__seconds_between_keepalives__0___off.jpg)](images/1.1.37/putty/S14_Connection__seconds_between_keepalives__0___off.jpg)

### S15 · Connection: automatic reconnect, Nagle's algorithm

Checked (4): line cut: reconnects by itself; and the terminal works again; TCP_NODELAY set on the socket; TCP_NODELAY not set on the socket.

[![Connection: automatic reconnect, Nagle's algorithm](images/1.1.37/putty/S15_Connection__automatic_reconnect__Nagle_s_algorit.jpg)](images/1.1.37/putty/S15_Connection__automatic_reconnect__Nagle_s_algorit.jpg)

### S16 · Data: login name, terminal type, environment variables

Checked (1): terminal type, both environment variables and the login name reach the server.

[![Data: login name, terminal type, environment variables](images/1.1.37/putty/S16_Data__login_name__terminal_type__environment_var.jpg)](images/1.1.37/putty/S16_Data__login_name__terminal_type__environment_var.jpg)

### S17 · Proxy: SOCKS4, SOCKS5, HTTP, Telnet, local command, exclusions, test button

Checked (11): SOCKS4: connected through the proxy; SOCKS5: connected through the proxy; HTTP: connected through the proxy; TELNET: connected through the proxy; proxy user name sent; local proxy command carries the connection; ….

[![Proxy: SOCKS4, SOCKS5, HTTP, Telnet, local command, exclusions, test button](images/1.1.37/putty/S17_Proxy__SOCKS4__SOCKS5__HTTP__Telnet__local_comma.jpg)](images/1.1.37/putty/S17_Proxy__SOCKS4__SOCKS5__HTTP__Telnet__local_comma.jpg)

[![Proxy: SOCKS4, SOCKS5, HTTP, Telnet, local command, exclusions, test button](images/1.1.37/putty/S17a_proxy_socks5.jpg)](images/1.1.37/putty/S17a_proxy_socks5.jpg)

### S18 · Proxy: SSH jump host

Checked (1): connected to the target through the jump host's SSH channel.

[![Proxy: SSH jump host](images/1.1.37/putty/S18_Proxy__SSH_jump_host.jpg)](images/1.1.37/putty/S18_Proxy__SSH_jump_host.jpg)

### S19 · SSH: compression measured on the wire, algorithm lists

Checked (4): server and client agreed on zlib@openssh.com; server and client agreed on none; 240 KB of text: 21 KB on the wire with compression, 257 KB without; algorithm pages list what is really offered.

[![SSH: compression measured on the wire, algorithm lists](images/1.1.37/putty/S19_SSH__compression_measured_on_the_wire__algorithm.jpg)](images/1.1.37/putty/S19_SSH__compression_measured_on_the_wire__algorithm.jpg)

### S20 · Auth: saved password, SSH agent, agent forwarding, vault identity

Checked (6): password saved in the session: no question asked; the saved password is not readable in the file; SSH agent: logged in with the key held by the agent; agent forwarding on: the server can use the key; agent forwarding off: no agent on the server; identity from the vault: user and password filled in.

[![Auth: saved password, SSH agent, agent forwarding, vault identity](images/1.1.37/putty/S20_Auth__saved_password__SSH_agent__agent_forwardin.jpg)](images/1.1.37/putty/S20_Auth__saved_password__SSH_agent__agent_forwardin.jpg)

### S21 · Host keys: recorded, and a changed key is refused

Checked (2): new host key recorded on first connect; changed host key: refused, with a clear warning.

[![Host keys: recorded, and a changed key is refused](images/1.1.37/putty/S21_Host_keys__recorded__and_a_changed_key_is_refuse.jpg)](images/1.1.37/putty/S21_Host_keys__recorded__and_a_changed_key_is_refuse.jpg)

### S22 · X11 forwarding to an X server with cookie authentication

Checked (2): a program on the server draws on this computer's X server, which checks the cookie; no X server running: said in the terminal.

[![X11 forwarding to an X server with cookie authentication](images/1.1.37/putty/S22_X11_forwarding_to_an_X_server_with_cookie_authen.jpg)](images/1.1.37/putty/S22_X11_forwarding_to_an_X_server_with_cookie_authen.jpg)

### S23 · Tunnels: local and remote ports, connections from other hosts

Checked (2): local and remote port, other hosts not allowed: loopback yes, network address no; local and remote port, other hosts allowed: loopback yes, network address yes.

[![Tunnels: local and remote ports, connections from other hosts](images/1.1.37/putty/S23_Tunnels__local_and_remote_ports__connections_fro.jpg)](images/1.1.37/putty/S23_Tunnels__local_and_remote_ports__connections_fro.jpg)

[![Tunnels: local and remote ports, connections from other hosts](images/1.1.37/putty/S23a_tunnels_page.jpg)](images/1.1.37/putty/S23a_tunnels_page.jpg)

### S24 · Automation: logon actions and remote commands

Checked (2): logon actions wait for the prompt, then type; remote commands run in order after login.

[![Automation: logon actions and remote commands](images/1.1.37/putty/S24_Automation__logon_actions_and_remote_commands.jpg)](images/1.1.37/putty/S24_Automation__logon_actions_and_remote_commands.jpg)

### S25 · Serial: line, speed, data bits, parity, stop bits, flow control

Checked (4): serial line opened; speed, data bits, parity, stop bits and flow control handed to the port; the line itself runs at 9600 baud; both directions work.

[![Serial: line, speed, data bits, parity, stop bits, flow control](images/1.1.37/putty/S25_Serial__line__speed__data_bits__parity__stop_bit.jpg)](images/1.1.37/putty/S25_Serial__line__speed__data_bits__parity__stop_bit.jpg)

[![Serial: line, speed, data bits, parity, stop bits, flow control](images/1.1.37/putty/S25a_serial_page.jpg)](images/1.1.37/putty/S25a_serial_page.jpg)

### S26 · Telnet and Raw TCP

Checked (3): HTTP typed by hand into a raw connection is answered; typed text is visible (local echo auto); telnet: terminal type and window size negotiated.

[![Telnet and Raw TCP](images/1.1.37/putty/S26_Telnet_and_Raw_TCP.jpg)](images/1.1.37/putty/S26_Telnet_and_Raw_TCP.jpg)

### S27 · Local shell: shell and environment

Checked (1): chosen shell and environment used.

[![Local shell: shell and environment](images/1.1.37/putty/S27_Local_shell__shell_and_environment.jpg)](images/1.1.37/putty/S27_Local_shell__shell_and_environment.jpg)

### S28 · Change Settings on an open session

Checked (2): font size, colours and title change at once; character set changes on the open connection.

[![Change Settings on an open session](images/1.1.37/putty/S28_Change_Settings_on_an_open_session.jpg)](images/1.1.37/putty/S28_Change_Settings_on_an_open_session.jpg)

### S29 · Import of a PuTTY session with every setting changed

Checked (3): all 20 settings of a PuTTY session survive the import; serial settings too; and work when it is opened.

[![Import of a PuTTY session with every setting changed](images/1.1.37/putty/S29_Import_of_a_PuTTY_session_with_every_setting_cha.jpg)](images/1.1.37/putty/S29_Import_of_a_PuTTY_session_with_every_setting_cha.jpg)

## Settings, text tools, network tools and menus

Global settings, all text operations compared with the system's own tools, filter, compare, regular expressions, network tools, history, scripts, and every entry of every menu.

10 scenarios · 99 checks · all passed

### S01 · Settings, General: protocol, user, keepalive, logging, confirmation, file panel, latency

Checked (8): default protocol preselected in a new session; keepalive left to the global value; default user name used: no login prompt; global keepalive of 1 s: packets on the idle line; closing a connected tab asks first; log all sessions, with a timestamp on every line; ….

[![Settings, General: protocol, user, keepalive, logging, confirmation, file panel, latency](images/1.1.37/tools/S01_Settings__General__protocol__user__keepalive__lo.jpg)](images/1.1.37/tools/S01_Settings__General__protocol__user__keepalive__lo.jpg)

### S02 · Settings, Terminal: font, scrollback, cursor, copy on select, right click

Checked (4): open tabs take font, size and cursor at once; scrollback limited to 1000 lines; copy on select; right click pastes.

[![Settings, Terminal: font, scrollback, cursor, copy on select, right click](images/1.1.37/tools/S02_Settings__Terminal__font__scrollback__cursor__co.jpg)](images/1.1.37/tools/S02_Settings__Terminal__font__scrollback__cursor__co.jpg)

### S03 · Settings, Highlighting: own rule, on and off

Checked (2): own rule colours only the match (magenta); highlighting switched off: plain text.

[![Settings, Highlighting: own rule, on and off](images/1.1.37/tools/S03_Settings__Highlighting__own_rule__on_and_off.jpg)](images/1.1.37/tools/S03_Settings__Highlighting__own_rule__on_and_off.jpg)

[![Settings, Highlighting: own rule, on and off](images/1.1.37/tools/S03a_rules.jpg)](images/1.1.37/tools/S03a_rules.jpg)

### S04 · Text workbench: every operation checked against the system's own tools

Checked (40): Remove duplicates; Remove blank lines; Trim spaces; Reverse lines; Sort numeric; Add line numbers; ….

[![Text workbench: every operation checked against the system's own tools](images/1.1.37/tools/S04_Text_workbench__every_operation_checked_against_.jpg)](images/1.1.37/tools/S04_Text_workbench__every_operation_checked_against_.jpg)

### S05 · Filter lines: every option compared with grep

Checked (9): regex, any case = grep -iE; match case = grep -E; plain text: . and ? are not special; invert = grep -v; context 1 = grep -C1; remove duplicates, line numbers; ….

[![Filter lines: every option compared with grep](images/1.1.37/tools/S05_Filter_lines__every_option_compared_with_grep.jpg)](images/1.1.37/tools/S05_Filter_lines__every_option_compared_with_grep.jpg)

### S06 · Compare: every option, checked with diff

Checked (6): exact comparison = diff -u; ignore whitespace; ignore numbers and ages; ignore case; Copy unified diff; Save .diff.

[![Compare: every option, checked with diff](images/1.1.37/tools/S06_Compare__every_option__checked_with_diff.jpg)](images/1.1.37/tools/S06_Compare__every_option__checked_with_diff.jpg)

### S07 · Regex tester: flags, groups, grep command that really works

Checked (5): i: ignore case; m: ^ at every line; s: . matches line breaks; groups and named groups in the table; the copied grep command finds the same lines.

[![Regex tester: flags, groups, grep command that really works](images/1.1.37/tools/S07_Regex_tester__flags__groups__grep_command_that_r.jpg)](images/1.1.37/tools/S07_Regex_tester__flags__groups__grep_command_that_r.jpg)

### S08 · Network tools: all six

Checked (8): TCP check on an open port shows the SSH banner; TCP check on a closed port; port scan with a range; DNS lookup; DNS lookup of a name that does not exist; ping; ….

[![Network tools: all six](images/1.1.37/tools/S08_Network_tools__all_six.jpg)](images/1.1.37/tools/S08_Network_tools__all_six.jpg)

### S09 · Snippets, palette, command history, articles, scripts, log start / stop

Checked (8): new snippet saved and pinned to the button bar; started from the command palette, both lines run; command history: search, and unique only; clear history asks, then empties it; article written in the app is searchable; Python script: opens a session, runs a command, shows the result; ….

[![Snippets, palette, command history, articles, scripts, log start / stop](images/1.1.37/tools/S09_Snippets__palette__command_history__articles__sc.jpg)](images/1.1.37/tools/S09_Snippets__palette__command_history__articles__sc.jpg)

### S10 · Every entry of every menu

Checked (9): File menu: 12 entries, none fails; Edit menu: 15 entries, none fails; Session menu: 14 entries, none fails; Window menu: 11 entries, none fails; View menu: 23 entries, none fails; Tools menu: 14 entries, none fails; ….

[![Every entry of every menu](images/1.1.37/tools/S10_Every_entry_of_every_menu.jpg)](images/1.1.37/tools/S10_Every_entry_of_every_menu.jpg)

## DVSynq Brain (AI helpers)

16 providers, helpers in the terminal, filter and compare panels, approval modes, attachments, privacy masking, and the agent driving the window. Answers come from a local protocol server; no cloud model was used on the Mac.

18 scenarios · 95 checks · all passed

### S01 · Two real SSH tabs (ALPHA / BRAVO) with pod output

Checked (2): ALPHA-k8s1: real SSH tab connected with sample output; BRAVO-k8s1: real SSH tab connected with sample output.

[![Two real SSH tabs (ALPHA / BRAVO) with pod output](images/1.1.37/ai/S01_Two_real_SSH_tabs__ALPHA___BRAVO__with_pod_outpu.jpg)](images/1.1.37/ai/S01_Two_real_SSH_tabs__ALPHA___BRAVO__with_pod_outpu.jpg)

### S02 · Provider matrix: 16 providers, Test connection + auth headers

Checked (17): openrouter: Test connection OK, correct protocol + auth header; openai: Test connection OK, correct protocol + auth header; groq: Test connection OK, correct protocol + auth header; deepseek: Test connection OK, correct protocol + auth header; mistral: Test connection OK, correct protocol + auth header; gemini: Test connection OK, correct protocol + auth header; ….

[![Provider matrix: 16 providers, Test connection + auth headers](images/1.1.37/ai/S02_Provider_matrix__16_providers__Test_connection__.jpg)](images/1.1.37/ai/S02_Provider_matrix__16_providers__Test_connection__.jpg)

### S03 · AI helper ✦🩺 Diagnose tab (OpenRouter, streaming, ask mode)

Checked (6): agent run finished; tools ran on the real tab (read_terminal + search_tabs); streaming (SSE) requests used; tool calls round-tripped to the model; search_tabs opened the Search results panel; answer rendered as table + code block with Run/Copy.

[![AI helper ✦🩺 Diagnose tab (OpenRouter, streaming, ask mode)](images/1.1.37/ai/S03_AI_helper____Diagnose_tab__OpenRouter__streaming.jpg)](images/1.1.37/ai/S03_AI_helper____Diagnose_tab__OpenRouter__streaming.jpg)

### S04 · AI helper ✦? Explain selection (OpenAI, JSON mode)

Checked (3): run finished; selection sent and explained; non-streaming JSON request (OpenAI).

[![AI helper ✦? Explain selection (OpenAI, JSON mode)](images/1.1.37/ai/S04_AI_helper____Explain_selection__OpenAI__JSON_mod.jpg)](images/1.1.37/ai/S04_AI_helper____Explain_selection__OpenAI__JSON_mod.jpg)

### S05 · AI helper ✦🔎 Analyse search results (Anthropic)

Checked (3): run finished; Anthropic Messages protocol used; search hits sent and analysed.

[![AI helper ✦🔎 Analyse search results (Anthropic)](images/1.1.37/ai/S05_AI_helper____Analyse_search_results__Anthropic_.jpg)](images/1.1.37/ai/S05_AI_helper____Analyse_search_results__Anthropic_.jpg)

### S06 · AI helpers in Filter lines + Compare tabs (Azure OpenAI)

Checked (5): Filter -> Ask AI finished; filtered lines analysed; Azure api-key header; Compare -> Ask AI finished; diff explained.

[![AI helpers in Filter lines + Compare tabs (Azure OpenAI)](images/1.1.37/ai/S06_AI_helpers_in_Filter_lines___Compare_tabs__Azure.jpg)](images/1.1.37/ai/S06_AI_helpers_in_Filter_lines___Compare_tabs__Azure.jpg)

### S07 · AI helper # natural language -> command (Ollama, no key)

Checked (3): run finished; command bar filled with the generated literal command (not executed); local provider (Ollama) needs no API key.

[![AI helper # natural language -> command (Ollama, no key)](images/1.1.37/ai/S07_AI_helper___natural_language____command__Ollama_.jpg)](images/1.1.37/ai/S07_AI_helper___natural_language____command__Ollama_.jpg)

### S08 · Approval modes: readonly / ask (reject + approve) / auto / dangerous

Checked (7): readonly: write command denied, nothing changed; ask: approval card shows command + reason; ask + Reject: command not run; ask + Approve: command ran on the real host; auto: command waits for approval; auto: approved command ran; ….

[![Approval modes: readonly / ask (reject + approve) / auto / dangerous](images/1.1.37/ai/S08_Approval_modes__readonly___ask__reject___approve.jpg)](images/1.1.37/ai/S08_Approval_modes__readonly___ask__reject___approve.jpg)

[![Approval modes: readonly / ask (reject + approve) / auto / dangerous](images/1.1.37/ai/S08a_approval_card.jpg)](images/1.1.37/ai/S08a_approval_card.jpg)

[![Approval modes: readonly / ask (reject + approve) / auto / dangerous](images/1.1.37/ai/S08b_dangerous_card.jpg)](images/1.1.37/ai/S08b_dangerous_card.jpg)

### S09 · Attachments (image + log) and text-only model fallback

Checked (3): image + log sent as multimodal parts; request carried image_url part; text-only model: auto-retried without the image, still answered.

[![Attachments (image + log) and text-only model fallback](images/1.1.37/ai/S09_Attachments__image___log__and_text_only_model_fa.jpg)](images/1.1.37/ai/S09_Attachments__image___log__and_text_only_model_fa.jpg)

### S10 · Privacy masking on / off

Checked (2): privacy ON: IMSI never leaves the PC (pseudonymised); privacy OFF: sent as typed.

[![Privacy masking on / off](images/1.1.37/ai/S10_Privacy_masking_on___off.jpg)](images/1.1.37/ai/S10_Privacy_masking_on___off.jpg)

### S11 · Agent drives the UI: find in all tabs, dock panel, reset layout

Checked (4): search_tabs + text_transform tools answer from real tab data; agent opened Find-all results for the user; agent docked Search results on the right; agent reset the window layout.

[![Agent drives the UI: find in all tabs, dock panel, reset layout](images/1.1.37/ai/S11_Agent_drives_the_UI__find_in_all_tabs__dock_pane.jpg)](images/1.1.37/ai/S11_Agent_drives_the_UI__find_in_all_tabs__dock_pane.jpg)

[![Agent drives the UI: find in all tabs, dock panel, reset layout](images/1.1.37/ai/S11a_agent_docked_panel.jpg)](images/1.1.37/ai/S11a_agent_docked_panel.jpg)

### S12 · Quick chips + new conversation

Checked (2): K8s health chip runs a sweep and renders a table; New conversation clears the chat.

[![Quick chips + new conversation](images/1.1.37/ai/S12_Quick_chips___new_conversation.jpg)](images/1.1.37/ai/S12_Quick_chips___new_conversation.jpg)

### S13 · Conversation history, export, Stop

Checked (3): conversation history lists past chats; chat exported; Stop interrupts streaming.

[![Conversation history, export, Stop](images/1.1.37/ai/S13_Conversation_history__export__Stop.jpg)](images/1.1.37/ai/S13_Conversation_history__export__Stop.jpg)

### S14 · AI helper: Tunnel doctor chip (real sshd probe, port conflict)

Checked (5): Tunnel doctor chip: run finished; agent listed tunnels and ran the Tunnel Doctor on the failing ones; root cause AllowTcpForwarding found on the hardened sshd (real probe); port conflict found for the clashing tunnel; tool chain list_tunnels -> diagnose_tunnel.

[![AI helper: Tunnel doctor chip (real sshd probe, port conflict)](images/1.1.37/ai/S14_AI_helper__Tunnel_doctor_chip__real_sshd_probe__.jpg)](images/1.1.37/ai/S14_AI_helper__Tunnel_doctor_chip__real_sshd_probe__.jpg)

### S15 · AI helper: apply the Tunnel Doctor fix after approval

Checked (4): fix needs approval and shows what it changes; run finished; tunnel moved to a free port and running; real traffic through the fixed tunnel (sshd banner).

[![AI helper: apply the Tunnel Doctor fix after approval](images/1.1.37/ai/S15_AI_helper__apply_the_Tunnel_Doctor_fix_after_app.jpg)](images/1.1.37/ai/S15_AI_helper__apply_the_Tunnel_Doctor_fix_after_app.jpg)

[![AI helper: apply the Tunnel Doctor fix after approval](images/1.1.37/ai/S15a_fix_approval.jpg)](images/1.1.37/ai/S15a_fix_approval.jpg)

### S16 · AI helper: create a tunnel from a sentence

Checked (5): creating a tunnel asks first (ask mode); run finished; agent created + started the tunnel; real sshd banner through the AI-made tunnel; Tunnels panel shows it running.

[![AI helper: create a tunnel from a sentence](images/1.1.37/ai/S16_AI_helper__create_a_tunnel_from_a_sentence.jpg)](images/1.1.37/ai/S16_AI_helper__create_a_tunnel_from_a_sentence.jpg)

[![AI helper: create a tunnel from a sentence](images/1.1.37/ai/S16a_tunnels_panel.jpg)](images/1.1.37/ai/S16a_tunnels_panel.jpg)

### S17 · Custom AI APIs and locally running AI (find, test, use)

Checked (14): Find local AI: GPT4All on port 4891 found with its models; Use this: the local server is saved and selected as the provider; shown as a local model server, URL from the custom API; Test connection works against the local server; run finished; Brain answered through the local server; ….

[![Custom AI APIs and locally running AI (find, test, use)](images/1.1.37/ai/S17_Custom_AI_APIs_and_locally_running_AI__find__tes.jpg)](images/1.1.37/ai/S17_Custom_AI_APIs_and_locally_running_AI__find__tes.jpg)

[![Custom AI APIs and locally running AI (find, test, use)](images/1.1.37/ai/S17a_find_local_ai.jpg)](images/1.1.37/ai/S17a_find_local_ai.jpg)

[![Custom AI APIs and locally running AI (find, test, use)](images/1.1.37/ai/S17b_local_ai_selected.jpg)](images/1.1.37/ai/S17b_local_ai_selected.jpg)

[![Custom AI APIs and locally running AI (find, test, use)](images/1.1.37/ai/S17c_custom_api.jpg)](images/1.1.37/ai/S17c_custom_api.jpg)

### S18 · Custom AI API with company browser sign-in (SSO)

Checked (7): Credentials: browser sign-in shows the SSO fields and hides the API key; Sign in: browser round trip with PKCE on the registered redirect port; dialog shows the signed-in user; Company AI selected; key box explains browser sign-in; run finished; Brain answered with the signed-in token as Bearer; ….

[![Custom AI API with company browser sign-in (SSO)](images/1.1.37/ai/S18_Custom_AI_API_with_company_browser_sign_in__SSO_.jpg)](images/1.1.37/ai/S18_Custom_AI_API_with_company_browser_sign_in__SSO_.jpg)

[![Custom AI API with company browser sign-in (SSO)](images/1.1.37/ai/S18a_company_sso_form.jpg)](images/1.1.37/ai/S18a_company_sso_form.jpg)

[![Custom AI API with company browser sign-in (SSO)](images/1.1.37/ai/S18b_company_sso_signed_in.jpg)](images/1.1.37/ai/S18b_company_sso_signed_in.jpg)

## DVSynq modules: Connect, Transfer, Kube, Pulse, Memory, Flow, Insight, Vault and the command line

Captured on the Intel Mac, where the Kube pictures show a real Kubernetes 1.37 cluster (kind).

47 scenarios · 214 checks · all passed

### S01 · Brand: home screen (logo, tagline, Import / Export / New session)

Checked (5): window title is 'DVSynq AI'; logo shown (toolbar, home, status bar); home screen: product name and tagline; home screen is clean: no developer name, LinkedIn or module blurbs; home screen: Import / Export / New session buttons.

[![Brand: home screen (logo, tagline, Import / Export / New session)](images/1.1.37/dvsynq/S01_Brand__home_screen__logo__tagline__Import___Expo.jpg)](images/1.1.37/dvsynq/S01_Brand__home_screen__logo__tagline__Import___Expo.jpg)

### S02 · Brand: subtle toolbar + status bar (name and LinkedIn only in About)

Checked (6): status bar: just 'DVSynq AI v1.1.37' (opens About); toolbar: no name or LinkedIn; Import and Export visible with their words; toolbar module buttons: Brain, Transfer, Kube, Pulse, Memory; every toolbar control fits and nothing overlaps; status bar version opens About; only DVSynq's own links can be opened (arbitrary URL refused).

[![Brand: subtle toolbar + status bar (name and LinkedIn only in About)](images/1.1.37/dvsynq/S02_Brand__subtle_toolbar___status_bar__name_and_Lin.jpg)](images/1.1.37/dvsynq/S02_Brand__subtle_toolbar___status_bar__name_and_Lin.jpg)

### S03 · Brand: About dialog - product ecosystem table + identity + LinkedIn

Checked (10): ecosystem table has the 11 modules exactly as specified; identity shows DVSynq.app; identity shows dvsynq.yaml; identity shows dvsynq.db; identity shows #07090D; identity shows #00E5FF; ….

[![Brand: About dialog - product ecosystem table + identity + LinkedIn](images/1.1.37/dvsynq/S03_Brand__About_dialog___product_ecosystem_table___.jpg)](images/1.1.37/dvsynq/S03_Brand__About_dialog___product_ecosystem_table___.jpg)

### S04 · Brand: ecosystem rows open their module; module names on every panel

Checked (4): clicking 'DVSynq Kube' opens the Kube panel; clicking 'DVSynq Memory' opens the Memory panel; panel names: Connect, Flow, Brain, Transfer, Kube, Pulse, Memory; Brain panel header 'DVSynq Brain', Vault and Insight in Tools.

[![Brand: ecosystem rows open their module; module names on every panel](images/1.1.37/dvsynq/S04_Brand__ecosystem_rows_open_their_module__module_.jpg)](images/1.1.37/dvsynq/S04_Brand__ecosystem_rows_open_their_module__module_.jpg)

### S05 · Brand: theme (Midnight Black, Electric Cyan, Neon Violet)

Checked (4): DVSynq brand theme is the default; Midnight Black / Electric Cyan / Neon Violet; terminal colours follow the brand (background #07090D); brand theme listed first in Settings.

[![Brand: theme (Midnight Black, Electric Cyan, Neon Violet)](images/1.1.37/dvsynq/S05_Brand__theme__Midnight_Black__Electric_Cyan__Neo.jpg)](images/1.1.37/dvsynq/S05_Brand__theme__Midnight_Black__Electric_Cyan__Neo.jpg)

### S06 · Migration: DheerTerm data -> DVSynq (sessions, settings, KB) on first start

Checked (6): DheerTerm data folder copied to the DVSynq folder on first start; sessions carried over; settings carried over (font 15) and old default theme -> DVSynq brand theme; KB documents carried over; settings now live in dvsynq.yaml; the DheerTerm folder is left untouched (rollback possible).

[![Migration: DheerTerm data -> DVSynq (sessions, settings, KB) on first start](images/1.1.37/dvsynq/S06_evidence.jpg)](images/1.1.37/dvsynq/S06_evidence.jpg)

### S07 · Configuration dvsynq.yaml + local database dvsynq.db

Checked (4): dvsynq.yaml written with a header and no secrets; hand-edited dvsynq.yaml is applied (theme nord, font 17, readonly) and defaults fill the rest; a broken dvsynq.yaml is set aside and DVSynq still starts with defaults; dvsynq.db created (SQLite command history).

[![Configuration dvsynq.yaml + local database dvsynq.db](images/1.1.37/dvsynq/S07_evidence.jpg)](images/1.1.37/dvsynq/S07_evidence.jpg)

### S08 · DVSynq Connect: sessions by folder, open ALPHA9 over SSH

Checked (2): Connect panel lists the PROD sessions by folder; ALPHA9 connected to the real SSH host.

[![DVSynq Connect: sessions by folder, open ALPHA9 over SSH](images/1.1.37/dvsynq/S08_DVSynq_Connect__sessions_by_folder__open_ALPHA9_.jpg)](images/1.1.37/dvsynq/S08_DVSynq_Connect__sessions_by_folder__open_ALPHA9_.jpg)

### S09 · Terminal typography, page view and local spelling

Checked (6): Spelling leaves flags intact; Zoom and emphasis; Formatting retains earlier output and updates the terminal; Read-only page; Page typography follows through to live output; Session font restored.

[![Terminal typography, page view and local spelling](images/1.1.37/dvsynq/S09_Terminal_typography__page_view_and_local_spellin.jpg)](images/1.1.37/dvsynq/S09_Terminal_typography__page_view_and_local_spellin.jpg)

### S10 · DVSynq Transfer: SFTP upload + download (byte-identical)

Checked (2): upload over SFTP: byte-identical on the host; download over SFTP returns the same size.

[![DVSynq Transfer: SFTP upload + download (byte-identical)](images/1.1.37/dvsynq/S10_DVSynq_Transfer__SFTP_upload___download__byte_id.jpg)](images/1.1.37/dvsynq/S10_DVSynq_Transfer__SFTP_upload___download__byte_id.jpg)

### S11 · DVSynq Transfer: SCP mode - list, upload, download, mkdir, move, edit, delete

Checked (7): SCP mode lists the folder (ls over the exec channel); upload over SCP: byte-identical on the host; download over SCP: same SHA-256; mkdir in SCP mode; rename/move in SCP mode; remote editor read/write in SCP mode; ….

[![DVSynq Transfer: SCP mode - list, upload, download, mkdir, move, edit, delete](images/1.1.37/dvsynq/S11_DVSynq_Transfer__SCP_mode___list__upload__downlo.jpg)](images/1.1.37/dvsynq/S11_DVSynq_Transfer__SCP_mode___list__upload__downlo.jpg)

### S12 · DVSynq Transfer: host without SFTP subsystem -> automatic SCP fallback

Checked (3): the DELTA host really has no SFTP subsystem (SFTP-only request fails); Auto mode falls back to SCP and lists the folder; download works on the no-SFTP host (via SCP).

[![DVSynq Transfer: host without SFTP subsystem -> automatic SCP fallback](images/1.1.37/dvsynq/S12_DVSynq_Transfer__host_without_SFTP_subsystem____.jpg)](images/1.1.37/dvsynq/S12_DVSynq_Transfer__host_without_SFTP_subsystem____.jpg)

### S13 · DVSynq Kube: health sweep + pods (real kind cluster)

Checked (4): health sweep summary: nodes Ready, crashy not running; crashy shown in CrashLoopBackOff / Error; pods view runs the literal command (no variables); pods: web Running.

[![DVSynq Kube: health sweep + pods (real kind cluster)](images/1.1.37/dvsynq/S13_DVSynq_Kube__health_sweep___pods.jpg)](images/1.1.37/dvsynq/S13_DVSynq_Kube__health_sweep___pods.jpg)

### S14 · DVSynq Kube: previous logs of the crash-looping pod (root cause)

Checked (3): previous logs of the crashed container show the root cause; runtime had discarded the previous log -> fell back to the current container and said so; commands are literal (kubectl -n prod-demo logs crashy ...).

[![DVSynq Kube: previous logs of the crash-looping pod (root cause)](images/1.1.37/dvsynq/S14_DVSynq_Kube__previous_logs_of_the_crash_looping_.jpg)](images/1.1.37/dvsynq/S14_DVSynq_Kube__previous_logs_of_the_crash_looping_.jpg)

### S15 · DVSynq Kube: changing actions are typed for review, never run; injection refused

Checked (5): rollout restart is typed into the terminal for review; ... and NOT executed (deployment generation unchanged); panel says it was typed, not run; shell injection in a namespace is refused; switching hosts clears the Kubernetes target and result.

[![DVSynq Kube: changing actions are typed for review, never run; injection refused](images/1.1.37/dvsynq/S15_DVSynq_Kube__changing_actions_are_typed_for_revi.jpg)](images/1.1.37/dvsynq/S15_DVSynq_Kube__changing_actions_are_typed_for_revi.jpg)

### S16 · DVSynq Pulse: host health checked against the kernel and df on the host

Checked (8): 3 open tabs monitored; CPU count matches the host; memory total matches the host; memory used % within 5 points of the host; root disk % matches df; hostname and uptime reported; ….

[![DVSynq Pulse: host health checked against the kernel and df on the host](images/1.1.37/dvsynq/S16_DVSynq_Pulse__host_health_checked_against_the_ke.jpg)](images/1.1.37/dvsynq/S16_DVSynq_Pulse__host_health_checked_against_the_ke.jpg)

### S17 · DVSynq Pulse: thresholds (warn / crit) and failed units

Checked (3): load 7.9 on 4 CPU -> warn; 98% memory and 97% disk -> crit; failed systemd unit reported.

[![DVSynq Pulse: thresholds (warn / crit) and failed units](images/1.1.37/dvsynq/S17_evidence.jpg)](images/1.1.37/dvsynq/S17_evidence.jpg)

### S18 · DVSynq Memory: command history in dvsynq.db (command bar, Flow, Kube, Transfer)

Checked (7): clicking the Flow tab opens Flow (never closes it); command bar command recorded (source cmdbar, session ALPHA9, host); Flow snippet recorded (source flow); Kube commands recorded with exit codes (source kube); Transfer operations recorded (source transfer); search filters the history; ….

[![DVSynq Memory: command history in dvsynq.db (command bar, Flow, Kube, Transfer)](images/1.1.37/dvsynq/S18_DVSynq_Memory__command_history_in_dvsynq_db__com.jpg)](images/1.1.37/dvsynq/S18_DVSynq_Memory__command_history_in_dvsynq_db__com.jpg)

### S19 · DVSynq Flow: snippets, macros, MultiExec and scripts in one panel

Checked (6): inactive dock tabs' close buttons can't be hit by a click on the tab; switching Flow/Tools tabs repeatedly never closes a panel; Flow panel: snippets, macros, scripts & automation; empty selection cannot broadcast; MultiExec toggled from Flow; Python scripts opened from Flow.

[![DVSynq Flow: snippets, macros, MultiExec and scripts in one panel](images/1.1.37/dvsynq/S19_DVSynq_Flow__snippets__macros__MultiExec_and_scr.jpg)](images/1.1.37/dvsynq/S19_DVSynq_Flow__snippets__macros__MultiExec_and_scr.jpg)

### S20 · DVSynq Insight: root-cause workflows -> Brain

Checked (4): Insight offers 6 root-cause workflows; Safe diagnosis masks evidence before approval; Local review detects memory and restart signals without a model request; Insight hands the question to DVSynq Brain.

[![DVSynq Insight: root-cause workflows -> Brain](images/1.1.37/dvsynq/S20_DVSynq_Insight__root_cause_workflows____Brain.jpg)](images/1.1.37/dvsynq/S20_DVSynq_Insight__root_cause_workflows____Brain.jpg)

### S21 · DVSynq Vault + DVSynq Brain / Agents identity

Checked (4): Vault dialog opens from 'DVSynq Vault'; Brain greets as DVSynq Brain with the tagline and Agents; approval selector is labelled for DVSynq Agents; agent system prompt carries the brand and every module.

[![DVSynq Vault + DVSynq Brain / Agents identity](images/1.1.37/dvsynq/S21_DVSynq_Vault___DVSynq_Brain___Agents_identity.jpg)](images/1.1.37/dvsynq/S21_DVSynq_Vault___DVSynq_Brain___Agents_identity.jpg)

### S22 · Brand on MOP exports (txt / html / sh)

Checked (3): MOP .txt footer: Generated by DVSynq AI (no personal name in documents); MOP .html and .sh carry the product brand only; MOP author defaults to DVSynq Agents.

[![Brand on MOP exports (txt / html / sh)](images/1.1.37/dvsynq/S22_evidence.jpg)](images/1.1.37/dvsynq/S22_evidence.jpg)

### S23 · Tab colours: every tab its own colour (tab, terminal frame, status bar) + Alt+number

Checked (5): 5 open tabs, every one with its own colour; the tab bar shows each tab's colour; the active terminal is framed in its tab colour; status bar shows the active tab's colour chip; ⌘2 switches to the second tab.

[![Tab colours: every tab its own colour (tab, terminal frame, status bar) + Alt+number](images/1.1.37/dvsynq/S23_Tab_colours__every_tab_its_own_colour__tab__term.jpg)](images/1.1.37/dvsynq/S23_Tab_colours__every_tab_its_own_colour__tab__term.jpg)

### S24 · Tab colours: colour picker, Auto, and 'one colour per site folder' mode

Checked (3): picked colour applied to the tab; 'Auto' picks a colour no other open tab uses; 'one colour per site folder' mode: same folder -> same colour.

[![Tab colours: colour picker, Auto, and 'one colour per site folder' mode](images/1.1.37/dvsynq/S24_Tab_colours__colour_picker__Auto__and__one_colou.jpg)](images/1.1.37/dvsynq/S24_Tab_colours__colour_picker__Auto__and__one_colou.jpg)

### S25 · Multi-tab mode - Type: one command typed into 3 selected terminals (grid view, colour-framed)

Checked (6): Multi-tab bar opens with a chip per tab; 3 tabs selected via chips; typed into all 3 selected terminals; ... and not into the unselected DELTA9-site tab; the alpha site tab ran it as its own user; recorded in the command history (source multitab).

[![Multi-tab mode - Type: one command typed into 3 selected terminals (grid view, colour-framed)](images/1.1.37/dvsynq/S25_Multi_tab_mode___Type__one_command_typed_into_3_.jpg)](images/1.1.37/dvsynq/S25_Multi_tab_mode___Type__one_command_typed_into_3_.jpg)

### S26 · Multi-tab mode - Collect: one command on 3 site tabs, results side by side, differences highlighted

Checked (6): 3 result cards, one per selected tab; each card shows that host's real file (DELTA: geo-redundant, file_mediation=stopped); differences against the first tab are highlighted; 'outputs differ' summary; nothing was typed into the terminals (exec channel); 'differences only' hides identical lines.

[![Multi-tab mode - Collect: one command on 3 site tabs, results side by side, differences highlighted](images/1.1.37/dvsynq/S26_Multi_tab_mode___Collect__one_command_on_3_site_.jpg)](images/1.1.37/dvsynq/S26_Multi_tab_mode___Collect__one_command_on_3_site_.jpg)

### S27 · Multi-tab mode: dangerous commands ask first; select by site folder, All, Invert

Checked (4): dangerous multi-tab command needs confirmation, with impact; Cancel: nothing ran on any tab; site folder 'SITES' selects every open tab of that folder; Invert selects the other connected tabs.

[![Multi-tab mode: dangerous commands ask first; select by site folder, All, Invert](images/1.1.37/dvsynq/S27_Multi_tab_mode__dangerous_commands_ask_first__se.jpg)](images/1.1.37/dvsynq/S27_Multi_tab_mode__dangerous_commands_ask_first__se.jpg)

### S28 · Multi-tab with DVSynq Brain: '#' on selected tabs, Brain selects tabs and runs side by side

Checked (4): '#' in multi-tab mode: Brain ran on exactly the selected tabs and compared them; Brain's run appears in the Multi-run panel; Brain ticked the site tabs and switched the bar to Collect (select_tabs); Brain's comparison shows both roles.

[![Multi-tab with DVSynq Brain: '#' on selected tabs, Brain selects tabs and runs side by side](images/1.1.37/dvsynq/S28_Multi_tab_with_DVSynq_Brain______on_selected_tab.jpg)](images/1.1.37/dvsynq/S28_Multi_tab_with_DVSynq_Brain______on_selected_tab.jpg)

### S29 · Multi-tab mode keyboard toggle (⇧⌘B)

Checked (2): ⇧⌘B toggles Multi-tab mode off; ... and on again.

[![Multi-tab mode keyboard toggle (⇧⌘B)](images/1.1.37/dvsynq/S29_Multi_tab_mode_keyboard_toggle____B_.jpg)](images/1.1.37/dvsynq/S29_Multi_tab_mode_keyboard_toggle____B_.jpg)

### S30 · CLI: dvsynq sessions / version / help

Checked (4): dvsynq sessions lists all three PROD sessions by folder; --json is machine-readable; dvsynq version -> DVSynq AI 1.1.37; help lists connect, sessions, kube, monitor, sftp, ai, ask.

[![CLI: dvsynq sessions / version / help](images/1.1.37/dvsynq/S30_cli.jpg)](images/1.1.37/dvsynq/S30_cli.jpg)

### S31 · CLI: dvsynq connect ALPHA9-style -> tab opens in the running window

Checked (3): dvsynq connect hands the session to the running window; a new BRAVO9 tab opened in the window; unknown session -> clear error, exit 2.

[![CLI: dvsynq connect ALPHA9-style -> tab opens in the running window](images/1.1.37/dvsynq/S31_cli.jpg)](images/1.1.37/dvsynq/S31_cli.jpg)

### S32 · CLI: dvsynq monitor (DVSynq Pulse in the console)

Checked (2): Pulse table for both hosts; memory % / disk % columns match the host (~54.8% / 69%).

[![CLI: dvsynq monitor (DVSynq Pulse in the console)](images/1.1.37/dvsynq/S32_cli.jpg)](images/1.1.37/dvsynq/S32_cli.jpg)

### S33 · CLI: dvsynq sftp / scp put + get (SHA-256) and SCP fallback

Checked (5): sftp: put is byte-identical; sftp: get is byte-identical (via sftp); scp: put is byte-identical; scp: get is byte-identical (via scp); no-SFTP host: dvsynq sftp falls back to SCP and lists files.

[![CLI: dvsynq sftp / scp put + get (SHA-256) and SCP fallback](images/1.1.37/dvsynq/S33_cli.jpg)](images/1.1.37/dvsynq/S33_cli.jpg)

### S34 · CLI: dvsynq kube (health sweep + previous logs) - real kind cluster

Checked (2): health sweep in the console: crashy found, exit 1 (problem); previous logs show the root cause.

[![CLI: dvsynq kube (health sweep + previous logs) - real kind cluster](images/1.1.37/dvsynq/S34_cli.jpg)](images/1.1.37/dvsynq/S34_cli.jpg)

### S35 · CLI: dvsynq ask / ai (DVSynq Brain in the console, tools on the real host)

Checked (5): Noninteractive --yes cannot authorize a terminal command; the tool step is shown in the console; Certificate command requires interactive approval; model received real tool output from the host; dvsynq ai: interactive chat answers and exits cleanly.

[![CLI: dvsynq ask / ai (DVSynq Brain in the console, tools on the real host)](images/1.1.37/dvsynq/S35_cli.jpg)](images/1.1.37/dvsynq/S35_cli.jpg)

### S36 · CLI: dvsynq history + dvsynq config

Checked (4): CLI runs are in the shared history (dvsynq.db); history search finds the Kube panel's kubectl commands; dvsynq config --path -> dvsynq.yaml; dvsynq config shows the YAML without secrets.

[![CLI: dvsynq history + dvsynq config](images/1.1.37/dvsynq/S36_cli.jpg)](images/1.1.37/dvsynq/S36_cli.jpg)

### S37 · DVSynq Transfer: WinSCP-style dual pane - Local (this PC) | Remote, wide view

Checked (5): Wide view docks Transfer full-width at the bottom; Local pane lists this PC's folder; Remote pane lists the host folder side by side; panes are side by side in wide view; Places menu offers Home (and Desktop/Downloads/Documents where present).

[![DVSynq Transfer: WinSCP-style dual pane - Local (this PC) | Remote, wide view](images/1.1.37/dvsynq/S37_DVSynq_Transfer__WinSCP_style_dual_pane___Local_.jpg)](images/1.1.37/dvsynq/S37_DVSynq_Transfer__WinSCP_style_dual_pane___Local_.jpg)

### S38 · DVSynq Transfer: drag a local folder onto Remote -> recursive upload

Checked (3): dragging a local folder onto Remote uploads it recursively; byte-identical (400 KB binary); transfer queue shows files, folders, size and protocol.

[![DVSynq Transfer: drag a local folder onto Remote -> recursive upload](images/1.1.37/dvsynq/S38_DVSynq_Transfer__drag_a_local_folder_onto_Remote.jpg)](images/1.1.37/dvsynq/S38_DVSynq_Transfer__drag_a_local_folder_onto_Remote.jpg)

### S39 · DVSynq Transfer: drag a remote file/folder onto Local -> download (folder-row targets)

Checked (2): dragging a remote file onto Local downloads it into the open folder; dropping on a local folder row targets that folder (deploy-bundle/deploy-bundle).

[![DVSynq Transfer: drag a remote file/folder onto Local -> download (folder-row targets)](images/1.1.37/dvsynq/S39_DVSynq_Transfer__drag_a_remote_file_folder_onto_.jpg)](images/1.1.37/dvsynq/S39_DVSynq_Transfer__drag_a_remote_file_folder_onto_.jpg)

### S40 · DVSynq Transfer: multi-select, Upload ->, overwrite confirm, F5

Checked (4): ⌘click selects several local items; Upload -> copies the selection to the remote folder; re-upload asks before overwriting and overwrites after OK; F5 in the Remote pane downloads the selection.

[![DVSynq Transfer: multi-select, Upload ->, overwrite confirm, F5](images/1.1.37/dvsynq/S40_DVSynq_Transfer__multi_select__Upload_____overwr.jpg)](images/1.1.37/dvsynq/S40_DVSynq_Transfer__multi_select__Upload_____overwr.jpg)

### S41 · DVSynq Transfer: double-click navigation, New folder, drop from Finder, drag out to Finder

Checked (7): double-click opens a local folder; Up goes to the parent folder; double-click opens a remote folder; double-click on a remote file downloads it; New local folder; files dropped from Windows Finder onto Local are copied into that folder; ….

[![DVSynq Transfer: double-click navigation, New folder, drop from Finder, drag out to Finder](images/1.1.37/dvsynq/S41_DVSynq_Transfer__double_click_navigation__New_fo.jpg)](images/1.1.37/dvsynq/S41_DVSynq_Transfer__double_click_navigation__New_fo.jpg)

### S42 · DVSynq Transfer: folder download by drag on the host without SFTP (SCP)

Checked (2): no-SFTP host browses over SCP; whole remote folder downloaded over SCP (drag).

[![DVSynq Transfer: folder download by drag on the host without SFTP (SCP)](images/1.1.37/dvsynq/S42_DVSynq_Transfer__folder_download_by_drag_on_the_.jpg)](images/1.1.37/dvsynq/S42_DVSynq_Transfer__folder_download_by_drag_on_the_.jpg)

### S43 · DVSynq Transfer with DVSynq Brain (transfer_files)

Checked (3): the transfer asked for approval first (DVSynq Agents, ask mode); DVSynq Brain downloaded the folder with transfer_files; Brain's transfer is in the command history.

[![DVSynq Transfer with DVSynq Brain (transfer_files)](images/1.1.37/dvsynq/S43_DVSynq_Transfer_with_DVSynq_Brain__transfer_file.jpg)](images/1.1.37/dvsynq/S43_DVSynq_Transfer_with_DVSynq_Brain__transfer_file.jpg)

### S44 · Configuration export: everything to one file, passwords encrypted with a passphrase

Checked (4): one file saved to Downloads (native window safe - no browser download needed); all sessions, folders, settings, snippets and layouts are in it; passwords and the API key are encrypted, never in plain text; dialog shows what was exported.

[![Configuration export: everything to one file, passwords encrypted with a passphrase](images/1.1.37/dvsynq/S44_Configuration_export__everything_to_one_file__pa.jpg)](images/1.1.37/dvsynq/S44_Configuration_export__everything_to_one_file__pa.jpg)

### S45 · Configuration import: preview, wrong passphrase refused, merge restores sessions + passwords + settings, backup first

Checked (7): BRAVO9 deleted and theme changed (to be restored); a wrong passphrase is refused and nothing is imported; merge restored BRAVO9 with its saved password; existing sessions updated, not duplicated; settings restored (theme back from dracula); the configuration before the import was backed up; ….

[![Configuration import: preview, wrong passphrase refused, merge restores sessions + passwords + settings, backup first](images/1.1.37/dvsynq/S45_Configuration_import__preview__wrong_passphrase_.jpg)](images/1.1.37/dvsynq/S45_Configuration_import__preview__wrong_passphrase_.jpg)

### S46 · CLI: dvsynq config --export / --import (move to a new computer)

Checked (4): dvsynq config --export writes the same configuration; dvsynq config --import on a new computer (merge); the new computer has every session; passwords decrypted on the new computer.

[![CLI: dvsynq config --export / --import (move to a new computer)](images/1.1.37/dvsynq/S46_cli.jpg)](images/1.1.37/dvsynq/S46_cli.jpg)

### S47 · Minimal look (SuperPuTTY style): menu bar + quick connect + sessions; View -> Full toolbar

Checked (12): menu bar File / View / Tools / AI / Help shown; only the essentials: logo, menus, quick connect; hot-button toolbar hidden (View menu brings it back); File menu: New session, Import, Export, Vault, Settings; View menu: quick-access toolbar on/off, show any panel or bar; Familiar menu bar: File Edit View Session Tools AI Window Help; ….

[![Minimal look (SuperPuTTY style): menu bar + quick connect + sessions; View -> Full toolbar](images/1.1.37/dvsynq/S47_Minimal_look__SuperPuTTY_style___menu_bar___quic.jpg)](images/1.1.37/dvsynq/S47_Minimal_look__SuperPuTTY_style___menu_bar___quic.jpg)

## Local document search

PDF, Word, Excel, PowerPoint, Markdown and logs, with citations.

13 scenarios · 53 checks · all passed

### S01 · Knowledge base panel

Checked (2): KB panel open with built-in guide indexed; upload takes multiple files of any type (PDF/Office/images/any Notepad++ text file); the server decides.

[![Knowledge base panel](images/1.1.37/rag/S01_Knowledge_base_panel.jpg)](images/1.1.37/rag/S01_Knowledge_base_panel.jpg)

### S02 · Upload real runbooks in 6 formats + a scanned PDF

Checked (8): ALPHA_k8s1_operations_runbook.pdf: indexed (6 passages), original kept; CHARLIE_GenericDB_failover_MOP.docx: indexed (1 passages), original kept; PROD_port_matrix.xlsx: indexed (1 passages), original kept; PROD_architecture_overview.pptx: indexed (2 passages), original kept; scanned_handover_notes.pdf: image-only PDF read by local OCR and indexed; delta_gr_site_notes.md: indexed (3 passages), original kept; ….

[![Upload real runbooks in 6 formats + a scanned PDF](images/1.1.37/rag/S02_Upload_real_runbooks_in_6_formats___a_scanned_PD.jpg)](images/1.1.37/rag/S02_Upload_real_runbooks_in_6_formats___a_scanned_PD.jpg)

[![Upload real runbooks in 6 formats + a scanned PDF](images/1.1.37/rag/S02a_kb_documents.jpg)](images/1.1.37/rag/S02a_kb_documents.jpg)

### S03 · Golden question set: retrieval quality (hit@1 / hit@3)

Checked (13): 'how do I recover fileserver6 crashloopbackoff on alpha' -> ALPHA_k8s1_operations_runbook.pdf (rank 0, answer text in excerpt); 'patroni genericdb failover candidate command' -> CHARLIE_GenericDB_failover_MOP.docx (rank 0, answer text in excerpt); 'which port does sec-access-mgmt keycloak admin use' -> PROD_port_matrix.xlsx (rank 0, answer text in excerpt); 'UPSTREAM FEEDER to PROD data flow file mediation ingest' -> PROD_architecture_overview.pptx (rank 1, answer text in excerpt); 'certificate expiry renew ingress tls secret' -> ALPHA_k8s1_operations_runbook.pdf (rank 0, answer text in excerpt); 'delta GR site stopped flows expected' -> delta_gr_site_notes.md (rank 0, answer text in excerpt); ….

[![Golden question set: retrieval quality (hit@1 / hit@3)](images/1.1.37/rag/S03_Golden_question_set__retrieval_quality__hit_1___.jpg)](images/1.1.37/rag/S03_Golden_question_set__retrieval_quality__hit_1___.jpg)

[![Golden question set: retrieval quality (hit@1 / hit@3)](images/1.1.37/rag/S03a_search_ALPHA_k8s1_operations_runbook.jpg)](images/1.1.37/rag/S03a_search_ALPHA_k8s1_operations_runbook.jpg)

[![Golden question set: retrieval quality (hit@1 / hit@3)](images/1.1.37/rag/S03b_search_PROD_port_matrix.jpg)](images/1.1.37/rag/S03b_search_PROD_port_matrix.jpg)

### S04 · Citations: open the document at the cited line + original file

Checked (3): citation opens the PDF text at the cited line (highlighted); page marker visible for PDF citations; 'Open original .pdf' serves the uploaded PDF unchanged.

[![Citations: open the document at the cited line + original file](images/1.1.37/rag/S04_Citations__open_the_document_at_the_cited_line__.jpg)](images/1.1.37/rag/S04_Citations__open_the_document_at_the_cited_line__.jpg)

[![Citations: open the document at the cited line + original file](images/1.1.37/rag/S04a_citation_viewer.jpg)](images/1.1.37/rag/S04a_citation_viewer.jpg)

### S05 · Live folder sync: drop, edit, delete

Checked (3): file dropped into the KB folder is searchable without restart; edited file re-indexed automatically; Delete in the UI removes it from disk and the index.

[![Live folder sync: drop, edit, delete](images/1.1.37/rag/S05_Live_folder_sync__drop__edit__delete.jpg)](images/1.1.37/rag/S05_Live_folder_sync__drop__edit__delete.jpg)

### S06 · Security: traversal, file-name sanitising, unsupported types

Checked (3): path traversal / absolute paths / cache refused (404); upload file name sanitised into the KB folder; unsupported type rejected with a clear message.

[![Security: traversal, file-name sanitising, unsupported types](images/1.1.37/rag/S06_evidence.jpg)](images/1.1.37/rag/S06_evidence.jpg)

### S07 · Agent RAG answer with citation (OpenRouter / OpenAI protocol)

Checked (4): Ask the agent: run finished; answer quotes the literal command from the DOCX MOP; answer cites the source passage [doc:line]; agent used kb_search then kb_read (line range).

[![Agent RAG answer with citation (OpenRouter / OpenAI protocol)](images/1.1.37/rag/S07_Agent_RAG_answer_with_citation__OpenRouter___Ope.jpg)](images/1.1.37/rag/S07_Agent_RAG_answer_with_citation__OpenRouter___Ope.jpg)

[![Agent RAG answer with citation (OpenRouter / OpenAI protocol)](images/1.1.37/rag/S07a_agent_rag_answer.jpg)](images/1.1.37/rag/S07a_agent_rag_answer.jpg)

### S08 · Agent RAG from the compressed PDF (Anthropic protocol)

Checked (2): Anthropic protocol run finished; answer quotes the PDF command and cites the page.

[![Agent RAG from the compressed PDF (Anthropic protocol)](images/1.1.37/rag/S08_Agent_RAG_from_the_compressed_PDF__Anthropic_pro.jpg)](images/1.1.37/rag/S08_Agent_RAG_from_the_compressed_PDF__Anthropic_pro.jpg)

### S09 · Agent RAG: question not covered by the KB

Checked (1): no matching passage -> agent says it is not in the KB (no invented runbook).

[![Agent RAG: question not covered by the KB](images/1.1.37/rag/S09_Agent_RAG__question_not_covered_by_the_KB.jpg)](images/1.1.37/rag/S09_Agent_RAG__question_not_covered_by_the_KB.jpg)

### S10 · Learned fixes join the RAG index

Checked (1): agent-learned fix is searchable and ranked first (learned boost).

[![Learned fixes join the RAG index](images/1.1.37/rag/S10_Learned_fixes_join_the_RAG_index.jpg)](images/1.1.37/rag/S10_Learned_fixes_join_the_RAG_index.jpg)

### S11 · User cheat sheets are filed in the RAG folder automatically

Checked (7): New cheat sheet dialog: 'also save to the local RAG folder' is ticked by default; cheat sheet saved in Documents (md, html, pdf); Markdown copy filed in the RAG folder kb\Cheatsheets; HTML cheat sheet shows sections and commands; Memory search finds the cheat sheet first; Brain's create_cheatsheet files it in the RAG folder and returns its Memory id; ….

[![User cheat sheets are filed in the RAG folder automatically](images/1.1.37/rag/S11_User_cheat_sheets_are_filed_in_the_RAG_folder_au.jpg)](images/1.1.37/rag/S11_User_cheat_sheets_are_filed_in_the_RAG_folder_au.jpg)

[![User cheat sheets are filed in the RAG folder automatically](images/1.1.37/rag/S11a_cheatsheet_dialog.jpg)](images/1.1.37/rag/S11a_cheatsheet_dialog.jpg)

[![User cheat sheets are filed in the RAG folder automatically](images/1.1.37/rag/S11b_cheatsheet_html.jpg)](images/1.1.37/rag/S11b_cheatsheet_html.jpg)

[![User cheat sheets are filed in the RAG folder automatically](images/1.1.37/rag/S11c_cheatsheet_in_memory.jpg)](images/1.1.37/rag/S11c_cheatsheet_in_memory.jpg)

### S12 · Persistence across restart (extraction cache reused)

Checked (3): all uploaded documents still indexed after restart; restart re-index 40 ms using cached PDF/Office text; same answer after restart.

[![Persistence across restart (extraction cache reused)](images/1.1.37/rag/S12_evidence.jpg)](images/1.1.37/rag/S12_evidence.jpg)

### S13 · Scale: 300 runbooks (3.4 MB, 5599 passages)

Checked (3): full index built in 0.9 s; median search 4 ms; needle-in-haystack: 20/20 unique markers found at rank 1.

[![Scale: 300 runbooks (3.4 MB, 5599 passages)](images/1.1.37/rag/S13_evidence.jpg)](images/1.1.37/rag/S13_evidence.jpg)

## Notepad++-style tools and text from images

Files, filters, regular expressions and OCR.

13 scenarios · 74 checks · all passed

### S01 · Upload 26 Notepad++ files at once (KB panel)

Checked (3): upload picker accepts any file (hosts, *.bak, *.log.1 have no/odd extensions); all 22 Notepad++ files indexed (22/22); summary toast instead of 26 toasts.

[![Upload 26 Notepad++ files at once (KB panel)](images/1.1.37/npp_ocr/S01_Upload_26_Notepad___files_at_once__KB_panel_.jpg)](images/1.1.37/npp_ocr/S01_Upload_26_Notepad___files_at_once__KB_panel_.jpg)

[![Upload 26 Notepad++ files at once (KB panel)](images/1.1.37/npp_ocr/S01a_npp_uploaded.jpg)](images/1.1.37/npp_ocr/S01a_npp_uploaded.jpg)

### S02 · Every Notepad++ encoding: UTF-8, UTF-8-BOM, ANSI, UCS-2 LE/BE BOM, UTF-16 without BOM

Checked (7): npp_utf8.txt: found by search and decoded correctly ('€1200'); npp_utf8_bom.txt: found by search and decoded correctly ('“approval”'); npp_ansi_cp1252.txt: found by search and decoded correctly ('€1200 — owner’s “approval”'); npp_ucs2_le_bom.txt: found by search and decoded correctly ('€1200'); npp_ucs2_be_bom.txt: found by search and decoded correctly ('€1200'); npp_utf16le_nobom.txt: found by search and decoded correctly ('€1200'); ….

[![Every Notepad++ encoding: UTF-8, UTF-8-BOM, ANSI, UCS-2 LE/BE BOM, UTF-16 without BOM](images/1.1.37/npp_ocr/S02_Every_Notepad___encoding__UTF_8__UTF_8_BOM__ANSI.jpg)](images/1.1.37/npp_ocr/S02_Every_Notepad___encoding__UTF_8__UTF_8_BOM__ANSI.jpg)

[![Every Notepad++ encoding: UTF-8, UTF-8-BOM, ANSI, UCS-2 LE/BE BOM, UTF-16 without BOM](images/1.1.37/npp_ocr/S02a_ansi_viewer.jpg)](images/1.1.37/npp_ocr/S02a_ansi_viewer.jpg)

### S03 · Every EOL: Windows CR LF, Unix LF, Macintosh CR, mixed

Checked (5): eol_windows_crlf.txt: searchable, split into 4 lines; eol_unix_lf.txt: searchable, split into 4 lines; eol_old_mac_cr.txt: searchable, split into 4 lines; eol_mixed.txt: searchable, split into 4 lines; old-Mac CR-only file shows as separate numbered lines.

[![Every EOL: Windows CR LF, Unix LF, Macintosh CR, mixed](images/1.1.37/npp_ocr/S03_Every_EOL__Windows_CR_LF__Unix_LF__Macintosh_CR_.jpg)](images/1.1.37/npp_ocr/S03_Every_EOL__Windows_CR_LF__Unix_LF__Macintosh_CR_.jpg)

[![Every EOL: Windows CR LF, Unix LF, Macintosh CR, mixed](images/1.1.37/npp_ocr/S03a_cr_only_viewer.jpg)](images/1.1.37/npp_ocr/S03a_cr_only_viewer.jpg)

### S04 · Odd / no extensions: .bak .cfg .conf .log.1 .out .nfo .text .config hosts

Checked (9): sshd_config.bak: indexed and found; hosts: indexed and found; server.cfg: indexed and found; nginx.conf: indexed and found; app.log.1: indexed and found; job.out: indexed and found; ….

[![Odd / no extensions: .bak .cfg .conf .log.1 .out .nfo .text .config hosts](images/1.1.37/npp_ocr/S04_Odd___no_extensions___bak__cfg__conf__log_1__out.jpg)](images/1.1.37/npp_ocr/S04_Odd___no_extensions___bak__cfg__conf__log_1__out.jpg)

[![Odd / no extensions: .bak .cfg .conf .log.1 .out .nfo .text .config hosts](images/1.1.37/npp_ocr/S04a_hosts_no_extension.jpg)](images/1.1.37/npp_ocr/S04a_hosts_no_extension.jpg)

### S05 · Content corner cases: Hindi/emoji, tabs, 5 MB single line

Checked (3): Hindi + emoji text searchable; tab-separated file indexed; 5 MB single-line minified JSON: needle found in 12 ms, cited as line 1.

[![Content corner cases: Hindi/emoji, tabs, 5 MB single line](images/1.1.37/npp_ocr/S05_Content_corner_cases__Hindi_emoji__tabs__5_MB_si.jpg)](images/1.1.37/npp_ocr/S05_Content_corner_cases__Hindi_emoji__tabs__5_MB_si.jpg)

[![Content corner cases: Hindi/emoji, tabs, 5 MB single line](images/1.1.37/npp_ocr/S05a_minified_json.jpg)](images/1.1.37/npp_ocr/S05a_minified_json.jpg)

### S06 · Edge files: empty, whitespace, renamed binary, NUL bytes, duplicate upload

Checked (6): empty file flagged 'empty file' (not a silent 0-passage doc); whitespace-only file flagged; renamed binary (.exe as .txt) rejected, not indexed as garbage; upload API explains the rejection; log with NUL bytes indexed (NULs stripped); uploading the same file again replaces it (no duplicate).

[![Edge files: empty, whitespace, renamed binary, NUL bytes, duplicate upload](images/1.1.37/npp_ocr/S06_Edge_files__empty__whitespace__renamed_binary__N.jpg)](images/1.1.37/npp_ocr/S06_Edge_files__empty__whitespace__renamed_binary__N.jpg)

[![Edge files: empty, whitespace, renamed binary, NUL bytes, duplicate upload](images/1.1.37/npp_ocr/S06a_flagged_files.jpg)](images/1.1.37/npp_ocr/S06a_flagged_files.jpg)

### S07 · Drop a Notepad++ file (UTF-16, no extension) into the KB folder

Checked (1): UTF-16 file without extension dropped into the KB folder is picked up live.

[![Drop a Notepad++ file (UTF-16, no extension) into the KB folder](images/1.1.37/npp_ocr/S07_Drop_a_Notepad___file__UTF_16__no_extension__int.jpg)](images/1.1.37/npp_ocr/S07_Drop_a_Notepad___file__UTF_16__no_extension__int.jpg)

### S08 · Upload images and scans: PNG, JPG photo, thin-font photo, GIF, BMP, WEBP, TIFF, tiny, huge, transparent, EXIF, blank, corrupt, scanned PDF

Checked (14): 13 images / scanned docs uploaded and OCR'd in 63.4 s; terminal_screenshot.png: OCR text found by search (rank 1); whiteboard_photo.jpg: OCR text found by search (rank 1); network_diagram.gif: OCR text found by search (rank 1); legacy_capture.bmp: OCR text found by search (rank 1); teams_paste.webp: OCR text found by search (rank 1); ….

[![Upload images and scans: PNG, JPG photo, thin-font photo, GIF, BMP, WEBP, TIFF, tiny, huge, transparent, EXIF, blank, corrupt, scanned PDF](images/1.1.37/npp_ocr/S08_Upload_images_and_scans__PNG__JPG_photo__thin_fo.jpg)](images/1.1.37/npp_ocr/S08_Upload_images_and_scans__PNG__JPG_photo__thin_fo.jpg)

[![Upload images and scans: PNG, JPG photo, thin-font photo, GIF, BMP, WEBP, TIFF, tiny, huge, transparent, EXIF, blank, corrupt, scanned PDF](images/1.1.37/npp_ocr/S08a_images_indexed.jpg)](images/1.1.37/npp_ocr/S08a_images_indexed.jpg)

### S09 · Image search results, image viewer with OCR text, scanned PDF and TIFF pages

Checked (4): whiteboard photo found, marked OCR; viewer shows the image and its OCR text; scanned PDF (image only) OCR'd and cited with its page; multi-page TIFF: page 2 cited.

[![Image search results, image viewer with OCR text, scanned PDF and TIFF pages](images/1.1.37/npp_ocr/S09_Image_search_results__image_viewer_with_OCR_text.jpg)](images/1.1.37/npp_ocr/S09_Image_search_results__image_viewer_with_OCR_text.jpg)

[![Image search results, image viewer with OCR text, scanned PDF and TIFF pages](images/1.1.37/npp_ocr/S09a_image_search.jpg)](images/1.1.37/npp_ocr/S09a_image_search.jpg)

[![Image search results, image viewer with OCR text, scanned PDF and TIFF pages](images/1.1.37/npp_ocr/S09b_image_viewer.jpg)](images/1.1.37/npp_ocr/S09b_image_viewer.jpg)

### S10 · AI: screenshot to a text-only model (OCR), RAG answer from a whiteboard photo

Checked (2): text-only model: screenshot answered from local OCR text; agent RAG answer quotes the whiteboard photo and cites it [OCR].

[![AI: screenshot to a text-only model (OCR), RAG answer from a whiteboard photo](images/1.1.37/npp_ocr/S10_AI__screenshot_to_a_text_only_model__OCR___RAG_a.jpg)](images/1.1.37/npp_ocr/S10_AI__screenshot_to_a_text_only_model__OCR___RAG_a.jpg)

[![AI: screenshot to a text-only model (OCR), RAG answer from a whiteboard photo](images/1.1.37/npp_ocr/S10a_agent_screenshot_ocr.jpg)](images/1.1.37/npp_ocr/S10a_agent_screenshot_ocr.jpg)

[![AI: screenshot to a text-only model (OCR), RAG answer from a whiteboard photo](images/1.1.37/npp_ocr/S10b_agent_rag_from_photo.jpg)](images/1.1.37/npp_ocr/S10b_agent_rag_from_photo.jpg)

### S11 · Text workbench: open Notepad++ files (encoding + EOL detection), save as UTF-8-BOM / CRLF

Checked (14): open npp_utf8.txt: status 'UTF-8 · Unix (LF) · 4 lines'; open npp_utf8_bom.txt: status 'UTF-8-BOM · Unix (LF) · 4 lines'; open npp_ansi_cp1252.txt: status 'ANSI (Windows-1252) · Unix (LF) · 4 lines'; ANSI text decoded (€ — ’ “ ”); open npp_ucs2_le_bom.txt: status 'UTF-16 LE BOM · Unix (LF) · 4 lines'; open npp_ucs2_be_bom.txt: status 'UTF-16 BE BOM · Unix (LF) · 4 lines'; ….

[![Text workbench: open Notepad++ files (encoding + EOL detection), save as UTF-8-BOM / CRLF](images/1.1.37/npp_ocr/S11_Text_workbench__open_Notepad___files__encoding__.jpg)](images/1.1.37/npp_ocr/S11_Text_workbench__open_Notepad___files__encoding__.jpg)

[![Text workbench: open Notepad++ files (encoding + EOL detection), save as UTF-8-BOM / CRLF](images/1.1.37/npp_ocr/S11a_workbench_ansi.jpg)](images/1.1.37/npp_ocr/S11a_workbench_ansi.jpg)

[![Text workbench: open Notepad++ files (encoding + EOL detection), save as UTF-8-BOM / CRLF](images/1.1.37/npp_ocr/S11b_workbench_save.jpg)](images/1.1.37/npp_ocr/S11b_workbench_save.jpg)

### S12 · MOP .txt export opens cleanly in Notepad++ (UTF-8-BOM, CR LF)

Checked (4): MOP .txt starts with UTF-8 BOM (Notepad++ shows UTF-8-BOM); MOP .txt uses Windows CR LF only; typographic dash/quotes folded to ASCII (copy-paste safe into a shell), command literal; same bytes from the MOP generator.

[![MOP .txt export opens cleanly in Notepad++ (UTF-8-BOM, CR LF)](images/1.1.37/npp_ocr/S12_MOP__txt_export_opens_cleanly_in_Notepad____UTF_.jpg)](images/1.1.37/npp_ocr/S12_MOP__txt_export_opens_cleanly_in_Notepad____UTF_.jpg)

[![MOP .txt export opens cleanly in Notepad++ (UTF-8-BOM, CR LF)](images/1.1.37/npp_ocr/S12a_mop_dialog.jpg)](images/1.1.37/npp_ocr/S12a_mop_dialog.jpg)

[![MOP .txt export opens cleanly in Notepad++ (UTF-8-BOM, CR LF)](images/1.1.37/npp_ocr/S12b_mop_documents.jpg)](images/1.1.37/npp_ocr/S12b_mop_documents.jpg)

### S13 · Restart: OCR results cached (no re-OCR), everything still searchable

Checked (2): re-index after restart 0.71 s (13 images would take ~15 s to OCR again); image + Notepad++ needles still found.

[![Restart: OCR results cached (no re-OCR), everything still searchable](images/1.1.37/npp_ocr/S13_evidence.jpg)](images/1.1.37/npp_ocr/S13_evidence.jpg)
