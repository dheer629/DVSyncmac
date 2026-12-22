# Mac test report: DVSynq AI 1.1.36

Run on GitHub's macOS machines by [mac.yml](../../../.github/workflows/mac.yml), against real macOS OpenSSH servers. In the native window key presses go through macOS, and results are checked outside the app: files on the host, the pasteboard, the Keychain and HTTP answers through a tunnel. The seven suites drive the same app in WebKit, the Mac web engine, with Mac keys. Pictures are in the [feature gallery](../../GALLERY.md).

| | Apple silicon | Intel |
|---|---|---|
| macOS | 15.8.3 | 15.8.3 |
| Native window | 20/20 steps, 70 checks | 20/20 steps, 70 checks |
| Installed app from the DMG | 15/15 checks | 15/15 checks |
| Workspace, sessions and terminals | 70/70 scenarios, 214 checks | 70/70 scenarios, 214 checks |
| Formatting, Page view, spelling, safe commands | 14/14 scenarios, 69 checks | 14/14 scenarios, 69 checks |
| DVSynq Brain (local test model) | 18/18 scenarios, 95 checks | 18/18 scenarios, 95 checks |
| PuTTY import and tunnels | 14/14 scenarios, 69 checks | 14/14 scenarios, 69 checks |
| Local document search, MOPs and cheat sheets | 13/13 scenarios, 53 checks | 13/13 scenarios, 53 checks |
| Notepad++ files and OCR | 13/13 scenarios, 74 checks | 13/13 scenarios, 74 checks |
| Connect, Transfer, Kube, Pulse, Memory, Vault, command line | 47/47 scenarios, 214 checks | 47/47 scenarios, 214 checks |
| Kubernetes used by the Kube scenarios | stand-in `kubectl` | real kind cluster |

## Not covered

- A live cloud AI model on the Mac. The AI scenarios use a local server that speaks the same protocol.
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

## Workspace, sessions and terminals

| Scenario | Checks |
|---|---|
| S01 Start DVSynq (empty workspace) | ✓ app loaded with token auth<br>✓ status bar shows version |
| S02 Theme menu: Light (white background, system colours) | ✓ Light theme applied (white, system colours)<br>✓ panels are white (Canvas system colour) |
| S03 Import SuperPuTTY Sessions.XML | ✓ 2 sessions imported from SuperPuTTY XML<br>✓ folders preserved (E2E/ALPHA, E2E/CHARLIE) |
| S04 Import OpenSSH config (with LocalForward) | ✓ ssh_config host imported with its LocalForward |
| S05 New session editor (password, logon action, startup command, logging) | ✓ session saved in E2E/UI<br>✓ password stored encrypted (not in sessions.json) |
| S06 Credential vault identity (shared by sessions) | ✓ identity saved in vault |
| S07 Connect (double-click) + logon actions + startup commands | ✓ connected to real OpenSSH<br>✓ logon action (expect/send) ran<br>✓ startup command ran<br>✓ remote shell works (whoami = opsuser) |
| S08 Keyword highlighting on a real log | ✓ ERROR highlighted red (SecureCRT keyword rules)<br>✓ WARN highlighted yellow |
| S09 Connect using the vault identity | ✓ connected with vault identity (no password prompt) |
| S10 Terminal fits above the command bar (no hidden last line) | ✓ 1600x940: last terminal row is above the command bar and the view is on the newest line<br>✓ 1366x768: last terminal row is above the command bar and the view is on the newest line<br>✓ 1920x1050: last terminal row is above the command bar and the view is on the newest line<br>✓ scrollback defaults to 100,000 lines |
| S11 Active tab stands out; background output is flagged | ✓ current tab has a distinct surface, explicit label and 7:1 text contrast<br>✓ window title names the session you are in<br>✓ background tab with new output gets the activity marker<br>✓ the marker clears when you switch to it |
| S12 Quick connect user@host:port with password prompt | ✓ password asked in the terminal (opsuser@127.0.0.1's password:)<br>✓ quick connect + password typed in the terminal -> connected<br>✓ the password is never shown |
| S13 Views: grid, split vertical, split horizontal | ✓ grid view<br>✓ split-v view<br>✓ split-v switches in place<br>✓ split-h view<br>✓ split-h switches in place<br>✓ one current terminal |
| S14 Command bar broadcast to selected tabs | ✓ no implicit recipient<br>✓ recipient preview<br>✓ tab 1 received<br>✓ tab 2 received<br>✓ tab 3 (not selected) untouched |
| S15 MultiExec (MobaXterm-style mirrored typing) | ✓ keyboard broadcast warning<br>✓ typed once, ran in tab 1<br>✓ mirrored to tab 2<br>✓ unchecked terminal excluded<br>✓ leaving confirmed group stops mirroring |
| S16 Snippet stops on focus change without retargeting | ✓ first line reached original tab<br>✓ focus change cancelled remaining lines<br>✓ new focus received no lines |
| S17 Button bar snippet | ✓ button-bar snippet ran df -h |
| S18 Command builder snippet with {{placeholder}} choices | ✓ builder filled placeholder and ran it (real svc-b.log) |
| S19 Mac search shortcuts in a terminal and scratch copy | ✓ Find all reveals a hidden toolbar<br>✓ F3 selects text in the terminal<br>✓ Replace all edits only the copy<br>✓ Undo restores the copy<br>✓ Esc closes the find bar, then the dialog |
| S20 Find in scrollback (⇧⌘F) | ✓ find box opened |
| S21 Macro record + replay | ✓ macro recorded<br>✓ macro replayed |
| S22 Session logging + log viewer | ✓ session log file is being written<br>✓ log has timestamped lines with real output<br>✓ log viewer lists it |
| S23 SFTP browser: list, upload, download | ✓ SFTP lists /home/opsuser/logs<br>✓ upload landed on host byte-identical<br>✓ download returns the remote file |
| S24 SFTP remote editor, rename, delete | ✓ remote file saved via SFTP editor<br>✓ rename on host (content moved)<br>✓ no error toasts<br>✓ delete on host |
| S25 Create -L tunnel in the UI (Find free port) | ✓ -L tunnel running; real sshd banner through it |
| S26 Create SOCKS5 (-D) tunnel | ✓ SOCKS5 CONNECT through -D reaches real sshd |
| S27 Tunnel Doctor on real hardened sshd (AllowTcpForwarding no) | ✓ start refused by live probe -> Tunnel Doctor opened automatically<br>✓ root cause: AllowTcpForwarding (live probe on real sshd)<br>✓ fix offered with impact warning |
| S28 Tunnel Doctor: port in use -> Apply fix | ✓ port conflict diagnosed + fix applied after confirm<br>✓ tunnel restarted on the free port and works |
| S29 Tunnel manager overview | ✓ tunnel list shows running + failed tunnels |
| S30 Network tools: port scan with banners | ✓ port scan finds real sshd on 2222 and 2223<br>✓ service banner captured |
| S31 JWT decoder | ✓ subject, roles and validity decoded offline |
| S32 SecureCRT-style Python script (dt API) | ✓ Python script opened a session and ran a real command |
| S33 Layouts: save, close all, restore | ✓ layout saved<br>✓ layout restored 4 tabs |
| S34 Knowledge base search + article | ✓ offline knowledge base finds the tunnel guide |
| S35 MOP generator (txt / pdf / html / md) + Documents panel | ✓ Notepad++ txt (CRLF) with literal commands<br>✓ native PDF valid<br>✓ html + md also written<br>✓ the MOP is also filed in the local RAG folder (kb/MOP) |
| S36 A new MOP is searchable in Memory (automatic RAG folder) | ✓ Memory finds the new MOP at once, no upload needed |
| S37 AI chat attachments: image, log, PDF, XLSX, ZIP, terminal capture | ✓ 6 attachments pending (5 files + terminal capture)<br>✓ uploaded + classified<br>✓ XLSX text extracted locally<br>✓ PDF text extracted locally |
| S38 Command palette (⇧⌘P) | ✓ typed text went to the palette, not the shell<br>✓ palette switched the theme |
| S39 Settings: theme swatches (app + terminal colours) | ✓ theme swatch applies live<br>✓ terminal follows with white scheme |
| S40 Settings: AI providers + OpenRouter sign-in | ✓ 16 AI providers listed<br>✓ Sign in with OpenRouter button present |
| S41 Duplicate tab + reconnect | ✓ duplicate tab opened + connected<br>✓ reconnect works |
| S42 Export sessions as OpenSSH config | ✓ ssh_config export |
| S43 Session context menu: delete | ✓ session deleted via context menu |
| S44 Hot-button toolbar above the terminals | ✓ hot-button toolbar above the terminals (>= 25 buttons)<br>✓ toolbar sits directly above the terminal area<br>✓ every hot button has a tooltip |
| S45 Find in all tabs -> Search results panel (Notepad++ style) | ✓ ⇧⌘H focuses Find in all tabs<br>✓ Find all searches every tab (results grouped by tab)<br>✓ Search results panel opens docked at the bottom<br>✓ clicking a result jumps to the tab and selects the match<br>✓ F4 moves to the next result<br>✓ previous searches kept (collapsible history) |
| S46 Mark all + bookmarks (⌘F2 / F2) | ✓ Mark all highlights matches<br>✓ bookmark added on a line<br>✓ next-bookmark scrolls to it<br>✓ bookmarks listed in the results panel<br>✓ Clear marks |
| S47 Filter lines (grep the output, invert, context) | ✓ results use the full width of the dialog<br>✓ Filter lines keeps only matching lines<br>✓ invert (grep -v) works<br>✓ context lines (±N) |
| S48 Compare two tabs side by side | ✓ compare two tabs shows added/removed lines<br>✓ side-by-side diff rows coloured<br>✓ unified diff available |
| S49 Text workbench (Notepad++ TextFX-style tools) | ✓ extract pod names<br>✓ extract IPs<br>✓ epoch -> date<br>✓ error/warning lines<br>✓ JSON pretty<br>✓ JSON -> YAML<br>✓ Base64 round-trip (chained)<br>✓ regex replace with groups<br>✓ SHA-256 |
| S50 Regex tester + save / copy output | ✓ regex tester highlights matches + groups<br>✓ grep command generated<br>✓ Save output downloads the tab text<br>✓ Copy output to clipboard<br>✓ ⋯ menu lists more tools |
| S51 Workspace: resize docks with splitters | ✓ left dock resized by dragging the splitter<br>✓ dock width applied on screen<br>✓ double-click splitter restores default size<br>✓ terminal re-fitted after resize |
| S52 Workspace: drag panels to dock bottom / onto another group | ✓ drop-zone overlay shows 'Dock bottom'<br>✓ Snippets dragged into the bottom dock<br>✓ bottom dock visible with Snippets tree<br>✓ Tools dropped onto right group as a tab |
| S53 Workspace: split a dock into resizable panes | ✓ left dock split into 2 panes<br>✓ pane splitter resizes the stacked panes<br>✓ panel ⋮ menu offers dock/float/split/close/reset |
| S54 Workspace: float a panel as a movable, resizable window | ✓ SFTP floats as its own window<br>✓ window moved by dragging its title bar<br>✓ window resized from its corner<br>✓ floating SFTP still lists remote files |
| S55 Workspace: layout persists across restart + View menu | ✓ layout saved to ui_layout.json<br>✓ custom layout restored after restart<br>✓ floating window restored<br>✓ View menu lists panels, docks, focus and Reset view |
| S56 Workspace: focus mode + Reset view (⇧⌘0) | ✓ focus mode hides all docks<br>✓ ⇧⌘0 resets to the default layout<br>✓ saved layout file removed<br>✓ default panels usable again |
| S57 Theme gallery: dvsynq | ✓ dvsynq applied<br>✓ terminal (CLI) really renders the scheme background #07090D<br>✓ distinct look (toolbar colour + accent differ from every other theme)<br>✓ coloured CLI output visible in the terminal |
| S58 Theme gallery: windows-light | ✓ windows-light applied<br>✓ terminal (CLI) really renders the scheme background #ffffff<br>✓ white/light CLI background (#ffffff)<br>✓ distinct look (toolbar colour + accent differ from every other theme)<br>✓ uses Windows system colours (Canvas, Highlight, CanvasText)<br>✓ coloured CLI output visible in the terminal |
| S59 Theme gallery: system | ✓ system applied<br>✓ terminal (CLI) really renders the scheme background #ffffff<br>✓ coloured CLI output visible in the terminal |
| S60 Theme gallery: windows-dark | ✓ windows-dark applied<br>✓ terminal (CLI) really renders the scheme background #0c0c0c<br>✓ distinct look (toolbar colour + accent differ from every other theme)<br>✓ coloured CLI output visible in the terminal |
| S61 Theme gallery: light | ✓ light applied<br>✓ terminal (CLI) really renders the scheme background #fafafa<br>✓ white/light CLI background (#fafafa)<br>✓ distinct look (toolbar colour + accent differ from every other theme)<br>✓ coloured CLI output visible in the terminal |
| S62 Theme gallery: midnight | ✓ midnight applied<br>✓ terminal (CLI) really renders the scheme background #0b0e14<br>✓ distinct look (toolbar colour + accent differ from every other theme)<br>✓ coloured CLI output visible in the terminal |
| S63 Theme gallery: solarized-light | ✓ solarized-light applied<br>✓ terminal (CLI) really renders the scheme background #fdf6e3<br>✓ white/light CLI background (#fdf6e3)<br>✓ distinct look (toolbar colour + accent differ from every other theme)<br>✓ coloured CLI output visible in the terminal |
| S64 Theme gallery: solarized-dark | ✓ solarized-dark applied<br>✓ terminal (CLI) really renders the scheme background #002b36<br>✓ distinct look (toolbar colour + accent differ from every other theme)<br>✓ coloured CLI output visible in the terminal |
| S65 Theme gallery: dracula | ✓ dracula applied<br>✓ terminal (CLI) really renders the scheme background #282a36<br>✓ distinct look (toolbar colour + accent differ from every other theme)<br>✓ coloured CLI output visible in the terminal |
| S66 Theme gallery: nord | ✓ nord applied<br>✓ terminal (CLI) really renders the scheme background #2e3440<br>✓ distinct look (toolbar colour + accent differ from every other theme)<br>✓ coloured CLI output visible in the terminal |
| S67 Theme gallery: high-contrast | ✓ high-contrast applied<br>✓ terminal (CLI) really renders the scheme background #000000<br>✓ distinct look (toolbar colour + accent differ from every other theme)<br>✓ coloured CLI output visible in the terminal |
| S68 Theme gallery: matrix | ✓ matrix applied<br>✓ terminal (CLI) really renders the scheme background #000800<br>✓ distinct look (toolbar colour + accent differ from every other theme)<br>✓ coloured CLI output visible in the terminal |
| S69 System theme follows Light/dark mode live (white CLI in light mode) | ✓ System theme + Dark mode -> Dark (dark CLI)<br>✓ System theme + Light mode -> Light (white CLI) |
| S70 High Contrast mode: app follows the system colours | ✓ High Contrast (forced colours) overrides the app theme with system colours<br>✓ the CLI switches to a high-contrast scheme too |

## Formatting, Page view, spelling, safe commands

| Scenario | Checks |
|---|---|
| S01 Two real SSH tabs with output | ✓ ALPHA-gw: real SSH tab connected with sample output<br>✓ BRAVO-gw: real SSH tab connected with sample output<br>✓ format bar is visible above the terminal |
| S02 Format bar: − / + / size box / Ctrl± / ⌘wheel / Reset | ✓ + twice: 14 -> 16 px on the active tab<br>✓ zoom applies to every open tab (All tabs)<br>✓ size field shows the new size<br>✓ − shrinks by 1 px<br>✓ typing 20 in the size box sets 20 px<br>✓ ⌘zooms in from the keyboard<br>✓ ⌘− zooms out from the keyboard<br>✓ ⌘mouse wheel zooms<br>✓ zoomed terminal still ends above the command bar<br>✓ Reset restores the session size |
| S03 Format bar: bold, italic, underline, strike, fonts, spacing, colours, Save default | ✓ B makes the terminal text bold<br>✓ B button shows pressed<br>✓ I renders the text in italics<br>✓ U and S add underline and strikethrough<br>✓ font choice applies to the other tab too<br>✓ sans-serif fonts are offered for the terminal<br>✓ Format ▾ opens spacing and colour options<br>✓ line spacing 1.5×<br>✓ tracking +2 px<br>✓ colour scheme changes the terminal colours<br>✓ custom background colour applied<br>✓ Save default stores the formatting for future launches<br>✓ after reloading the window the saved formatting is back<br>✓ Reset clears emphasis on all tabs |
| S04 Page view: snapshot with reading fonts and formatting | ✓ Page view shows the terminal's real output<br>✓ Page view uses a reading font (Georgia, Word-style)<br>✓ Page view bold<br>✓ Page view zoom follows the terminal<br>✓ closing Page view returns to the live terminal<br>✓ Page view never wrote anything to the shell |
| S05 Brain spelling: offline suggestions, DevOps words ignored | ✓ spelling suggestions appear under the AI box<br>✓ suggestions are correct (plese → please, chek → check)<br>✓ commands and DevOps words are not flagged<br>✓ clicking a suggestion fixes that word only<br>✓ dictionary catches words outside the common-typo list (deploymnet → deployment) |
| S06 Switch terminal with ⇧⌘Space | ✓ ⇧⌘Space opens the switcher and filters by name<br>✓ choosing it makes BRAVO the current terminal |
| S07 Find and Replace in editable text | ✓ ⌥⌘F Replace all changes every match in the editor<br>✓ the terminal's own output was not changed |
| S08 Command bar shows recipients and keeps the command when none is connected | ✓ command bar names its recipient before sending<br>✓ no checked tab -> 'No target'<br>✓ with no recipient the command stays in the bar<br>✓ and nothing was sent to any terminal |
| S09 MultiExec needs a checked, confirmed group and stops when it changes | ✓ MultiExec will not start without a checked group<br>✓ with both tabs checked and confirmed, MultiExec turns on<br>✓ the stop button lists both recipients<br>✓ typing is mirrored to both real terminals<br>✓ changing the group turns MultiExec off |
| S10 AI commands are shown in the target terminal and run only after approval (auto and ask) | ✓ auto: the command waits for approval and has not run<br>✓ auto: the approval card names the target terminal<br>✓ auto: after approval it runs in the visible terminal<br>✓ auto: it ran once, only in ALPHA<br>✓ ask: the command waits for approval and has not run<br>✓ ask: the approval card names the target terminal<br>✓ ask: after approval it runs in the visible terminal<br>✓ ask: it ran once, only in ALPHA |
| S11 Commands stay pinned to the connection they were sent to | ✓ reconnect gives the tab a new connection id<br>✓ a command addressed to the old connection is rejected |
| S12 Safe diagnosis: local review, masking, signals and report | ✓ 'Use last 300 lines' loads the terminal output<br>✓ Review locally masks the IMSI before anything is shared<br>✓ local signals find the error and the crash loop<br>✓ nothing was sent to the AI before approval<br>✓ Save report writes a plain-text incident report |
| S13 Searchable keyboard guide | ✓ keyboard guide lists Mac shortcuts |
| S14 AI settings: provider list and browser sign-in | ✓ provider list has 16 providers<br>✓ OpenRouter offers browser sign-in |

## DVSynq Brain (local test model)

| Scenario | Checks |
|---|---|
| S01 Two real SSH tabs (ALPHA / BRAVO) with pod output | ✓ ALPHA-k8s1: real SSH tab connected with sample output<br>✓ BRAVO-k8s1: real SSH tab connected with sample output |
| S02 Provider matrix: 16 providers, Test connection + auth headers | ✓ openrouter: Test connection OK, correct protocol + auth header<br>✓ openai: Test connection OK, correct protocol + auth header<br>✓ groq: Test connection OK, correct protocol + auth header<br>✓ deepseek: Test connection OK, correct protocol + auth header<br>✓ mistral: Test connection OK, correct protocol + auth header<br>✓ gemini: Test connection OK, correct protocol + auth header<br>✓ xai: Test connection OK, correct protocol + auth header<br>✓ together: Test connection OK, correct protocol + auth header<br>✓ perplexity: Test connection OK, correct protocol + auth header<br>✓ fireworks: Test connection OK, correct protocol + auth header<br>✓ cerebras: Test connection OK, correct protocol + auth header<br>✓ azure: Test connection OK, correct protocol + auth header<br>✓ ollama: Test connection OK, correct protocol + auth header<br>✓ lmstudio: Test connection OK, correct protocol + auth header<br>✓ anthropic: Test connection OK, correct protocol + auth header<br>✓ custom: Test connection OK, correct protocol + auth header<br>✓ all 16 providers listed in Settings |
| S03 AI helper ✦🩺 Diagnose tab (OpenRouter, streaming, ask mode) | ✓ agent run finished<br>✓ tools ran on the real tab (read_terminal + search_tabs)<br>✓ streaming (SSE) requests used<br>✓ tool calls round-tripped to the model<br>✓ search_tabs opened the Search results panel<br>✓ answer rendered as table + code block with Run/Copy |
| S04 AI helper ✦? Explain selection (OpenAI, JSON mode) | ✓ run finished<br>✓ selection sent and explained<br>✓ non-streaming JSON request (OpenAI) |
| S05 AI helper ✦🔎 Analyse search results (Anthropic) | ✓ run finished<br>✓ Anthropic Messages protocol used<br>✓ search hits sent and analysed |
| S06 AI helpers in Filter lines + Compare tabs (Azure OpenAI) | ✓ Filter -> Ask AI finished<br>✓ filtered lines analysed<br>✓ Azure api-key header<br>✓ Compare -> Ask AI finished<br>✓ diff explained |
| S07 AI helper # natural language -> command (Ollama, no key) | ✓ run finished<br>✓ command bar filled with the generated literal command (not executed)<br>✓ local provider (Ollama) needs no API key |
| S08 Approval modes: readonly / ask (reject + approve) / auto / dangerous | ✓ readonly: write command denied, nothing changed<br>✓ ask: approval card shows command + reason<br>✓ ask + Reject: command not run<br>✓ ask + Approve: command ran on the real host<br>✓ auto: command waits for approval<br>✓ auto: approved command ran<br>✓ auto: dangerous command (rm -rf) STILL needs approval + impact warning |
| S09 Attachments (image + log) and text-only model fallback | ✓ image + log sent as multimodal parts<br>✓ request carried image_url part<br>✓ text-only model: auto-retried without the image, still answered |
| S10 Privacy masking on / off | ✓ privacy ON: IMSI never leaves the PC (pseudonymised)<br>✓ privacy OFF: sent as typed |
| S11 Agent drives the UI: find in all tabs, dock panel, reset layout | ✓ search_tabs + text_transform tools answer from real tab data<br>✓ agent opened Find-all results for the user<br>✓ agent docked Search results on the right<br>✓ agent reset the window layout |
| S12 Quick chips + new conversation | ✓ K8s health chip runs a sweep and renders a table<br>✓ New conversation clears the chat |
| S13 Conversation history, export, Stop | ✓ conversation history lists past chats<br>✓ chat exported<br>✓ Stop interrupts streaming |
| S14 AI helper: Tunnel doctor chip (real sshd probe, port conflict) | ✓ Tunnel doctor chip: run finished<br>✓ agent listed tunnels and ran the Tunnel Doctor on the failing ones<br>✓ root cause AllowTcpForwarding found on the hardened sshd (real probe)<br>✓ port conflict found for the clashing tunnel<br>✓ tool chain list_tunnels -> diagnose_tunnel |
| S15 AI helper: apply the Tunnel Doctor fix after approval | ✓ fix needs approval and shows what it changes<br>✓ run finished<br>✓ tunnel moved to a free port and running<br>✓ real traffic through the fixed tunnel (sshd banner) |
| S16 AI helper: create a tunnel from a sentence | ✓ creating a tunnel asks first (ask mode)<br>✓ run finished<br>✓ agent created + started the tunnel<br>✓ real sshd banner through the AI-made tunnel<br>✓ Tunnels panel shows it running |
| S17 Custom AI APIs and locally running AI (find, test, use) | ✓ Find local AI: GPT4All on port 4891 found with its models<br>✓ Use this: the local server is saved and selected as the provider<br>✓ shown as a local model server, URL from the custom API<br>✓ Test connection works against the local server<br>✓ run finished<br>✓ Brain answered through the local server<br>✓ request went to the local port without any key<br>✓ status bar names the local server<br>✓ custom API: Test connection with a named key header<br>✓ key sent in X-Gateway-Key, extra header X-Tenant, no Bearer<br>✓ Save and use: gateway selected; both custom APIs listed with the built-in providers<br>✓ key kept in the vault, not in settings.json<br>✓ run finished<br>✓ Brain answered through the gateway |
| S18 Custom AI API with company browser sign-in (SSO) | ✓ Credentials: browser sign-in shows the SSO fields and hides the API key<br>✓ Sign in: browser round trip with PKCE on the registered redirect port<br>✓ dialog shows the signed-in user<br>✓ Company AI selected; key box explains browser sign-in<br>✓ run finished<br>✓ Brain answered with the signed-in token as Bearer<br>✓ tokens kept out of the settings file |

## PuTTY import and tunnels

| Scenario | Checks |
|---|---|
| S01 Import SuperPuTTY Sessions.XML + PuTTY .reg together (Tools -> Import) | ✓ Sessions.XML imported (3 SuperPuTTY sessions)<br>✓ putty_sessions.reg (UTF-16 reg export) imported, Default Settings skipped<br>✓ SuperPuTTY session linked to its PuTTY session (file order XML -> REG)<br>✓ serial session shown as COM3 @ 9600<br>✓ results table lists every session with its tunnels |
| S02 Imported fields mapped correctly (folders, ports, forwards, keepalive, proxy, serial) | ✓ PuTTY: name URL-decoded, user@host split, port, folder<br>✓ PuTTY PortForwardings -> L, D (4D), R tunnels<br>✓ PuTTY keepalive (PingIntervalSecs) and terminal type<br>✓ PuTTY SSH proxy (ProxyMethod 6) -> DVSynq jump host<br>✓ PuTTY serial session<br>✓ SuperPuTTY folder tree kept (PROD/ALPHA)<br>✓ SuperPuTTY PuttySession inherits the PuTTY tunnels + keepalive<br>✓ SuperPuTTY ExtraArgs -L / -D / -R / -A parsed<br>✓ SuperPuTTY telnet session<br>✓ session tree starts with every folder collapsed<br>✓ session tree shows PROD/ALPHA/BRAVO/DELTA and PuTTY folders |
| S03 Session editor shows the imported tunnels | ✓ PuTTY-style Tunnels page lists the inherited forwards<br>✓ settings window has the PuTTY categories |
| S04 PuTTY session: -L, -D (SOCKS5), -R tunnels carry real traffic | ✓ password asked in the terminal for the imported PuTTY session; connected to real sshd<br>✓ PuTTY: 3 tunnels started with the tab<br>✓ PuTTY: -L 49447 -> web server through SSH<br>✓ PuTTY: -D 49448 SOCKS5 CONNECT -> web server<br>✓ PuTTY: -R 49449 on the SSH server -> back to this PC<br>✓ PuTTY: live connection counters (each tunnel used once)<br>✓ PuTTY: Tunnels panel lists them under 'Running inside tabs'<br>✓ PuTTY: status bar shows 3 tunnel(s) |
| S05 Change Settings on an open tab: add and remove a forward live | ✓ Tunnels page marks the forwards running on this connection<br>✓ Check tunnels: L forwards verified through the server, D and R listed<br>✓ Apply started L49471 on the open connection (real traffic)<br>✓ the change was saved to the session<br>✓ Remove + Apply stopped it again |
| S06 SuperPuTTY session using a PuTTY saved session: same tunnels work | ✓ closing the tab stops its tunnels (port freed)<br>✓ SuperPuTTY session connected<br>✓ SuperPuTTY (via PuTTY session): 3 tunnels started with the tab<br>✓ SuperPuTTY (via PuTTY session): -L 49447 -> web server through SSH<br>✓ SuperPuTTY (via PuTTY session): -D 49448 SOCKS5 CONNECT -> web server<br>✓ SuperPuTTY (via PuTTY session): -R 49449 on the SSH server -> back to this PC<br>✓ SuperPuTTY (via PuTTY session): live connection counters (each tunnel used once)<br>✓ SuperPuTTY (via PuTTY session): Tunnels panel lists them under 'Running inside tabs'<br>✓ SuperPuTTY (via PuTTY session): status bar shows 3 tunnel(s) |
| S07 SuperPuTTY ExtraArgs (-L -D -R) tunnels carry real traffic | ✓ SuperPuTTY ExtraArgs session connected<br>✓ ExtraArgs: 3 tunnels started with the tab<br>✓ ExtraArgs: -L 49451 -> web server through SSH<br>✓ ExtraArgs: -D 49452 SOCKS5 CONNECT -> web server<br>✓ ExtraArgs: -R 49453 on the SSH server -> back to this PC<br>✓ ExtraArgs: live connection counters (each tunnel used once)<br>✓ ExtraArgs: Tunnels panel lists them under 'Running inside tabs'<br>✓ ExtraArgs: status bar shows 3 tunnel(s) |
| S08 PuTTY session on hardened sshd: refused forward reported + Tunnel Doctor | ✓ hardened sshd session connects (shell works)<br>✓ forward refused by AllowTcpForwarding no is reported as a notification when used, not silent<br>✓ nothing is written into the shell session<br>✓ the tunnel shows the refusal as its error<br>✓ Tunnel Doctor opens and names AllowTcpForwarding as root cause<br>✓ Doctor offers a fix with an impact warning |
| S09 Saved tunnel (Tunnels panel) using an imported PuTTY session | ✓ password saved at first connect is reused (no prompt)<br>✓ saved tunnel on an imported session (own SSH connection) works |
| S10 Export to OpenSSH config and re-import (round trip) | ✓ OpenSSH export contains LocalForward / DynamicForward / RemoteForward<br>✓ re-import of exported config keeps the 3 forwards |
| S11 Tunnel overview after all imports | ✓ overview: saved + per-tab tunnels visible |
| S12 PuTTY key: import a .ppk in the session editor | ✓ Import key… reads a PuTTYgen v3 key: type, protection and fingerprint shown<br>✓ the key is copied into the data folder, readable only by this user<br>✓ session saved with the key |
| S13 PuTTY key: connect with the passphrase on real OpenSSH | ✓ asks for the passphrase in the terminal, says when it is wrong<br>✓ the passphrase is never shown<br>✓ logged in with the .ppk key, no password |
| S14 PuTTY key: sessions from a .reg export connect with their .ppk | ✓ 3 PuTTY sessions with key files imported<br>✓ BRAVO rsa v2 ppk: opens at once with its key, nothing asked<br>✓ CHARLIE ecdsa v3 ppk: opens at once with its key, nothing asked<br>✓ key file missing on this computer: named in the terminal, password still works |

## Local document search, MOPs and cheat sheets

| Scenario | Checks |
|---|---|
| S01 Knowledge base panel | ✓ KB panel open with built-in guide indexed<br>✓ upload takes multiple files of any type (PDF/Office/images/any Notepad++ text file); the server decides |
| S02 Upload real runbooks in 6 formats + a scanned PDF | ✓ ALPHA_k8s1_operations_runbook.pdf: indexed (6 passages), original kept<br>✓ CHARLIE_GenericDB_failover_MOP.docx: indexed (1 passages), original kept<br>✓ PROD_port_matrix.xlsx: indexed (1 passages), original kept<br>✓ PROD_architecture_overview.pptx: indexed (2 passages), original kept<br>✓ scanned_handover_notes.pdf: image-only PDF read by local OCR and indexed<br>✓ delta_gr_site_notes.md: indexed (3 passages), original kept<br>✓ node_housekeeping.log.txt: indexed (80 passages), original kept<br>✓ document list shows types, passage counts and the OCR badge for the scanned PDF |
| S03 Golden question set: retrieval quality (hit@1 / hit@3) | ✓ 'how do I recover fileserver6 crashloopbackoff on alpha' -> ALPHA_k8s1_operations_runbook.pdf (rank 0, answer text in excerpt)<br>✓ 'patroni genericdb failover candidate command' -> CHARLIE_GenericDB_failover_MOP.docx (rank 0, answer text in excerpt)<br>✓ 'which port does sec-access-mgmt keycloak admin use' -> PROD_port_matrix.xlsx (rank 0, answer text in excerpt)<br>✓ 'UPSTREAM FEEDER to PROD data flow file mediation ingest' -> PROD_architecture_overview.pptx (rank 1, answer text in excerpt)<br>✓ 'certificate expiry renew ingress tls secret' -> ALPHA_k8s1_operations_runbook.pdf (rank 0, answer text in excerpt)<br>✓ 'delta GR site stopped flows expected' -> delta_gr_site_notes.md (rank 0, answer text in excerpt)<br>✓ 'disk pressure evicted pods housekeeping var log' -> node_housekeeping.log.txt (rank 1, answer text in excerpt)<br>✓ 'rollback helm release bss-em' -> CHARLIE_GenericDB_failover_MOP.docx (rank 0, answer text in excerpt)<br>✓ 'oidc login token expired kubelogin' -> ALPHA_k8s1_operations_runbook.pdf (rank 0, answer text in excerpt)<br>✓ 'who owns tunnel jump host bravo bastion port' -> PROD_port_matrix.xlsx (rank 0, answer text in excerpt)<br>✓ hit@3 = 10/10 (required 100%)<br>✓ hit@1 = 8/10 (required >= 80%)<br>✓ matched words highlighted in excerpts |
| S04 Citations: open the document at the cited line + original file | ✓ citation opens the PDF text at the cited line (highlighted)<br>✓ page marker visible for PDF citations<br>✓ 'Open original .pdf' serves the uploaded PDF unchanged |
| S05 Live folder sync: drop, edit, delete | ✓ file dropped into the KB folder is searchable without restart<br>✓ edited file re-indexed automatically<br>✓ Delete in the UI removes it from disk and the index |
| S06 Security: traversal, file-name sanitising, unsupported types | ✓ path traversal / absolute paths / cache refused (404)<br>✓ upload file name sanitised into the KB folder<br>✓ unsupported type rejected with a clear message |
| S07 Agent RAG answer with citation (OpenRouter / OpenAI protocol) | ✓ Ask the agent: run finished<br>✓ answer quotes the literal command from the DOCX MOP<br>✓ answer cites the source passage [doc:line]<br>✓ agent used kb_search then kb_read (line range) |
| S08 Agent RAG from the compressed PDF (Anthropic protocol) | ✓ Anthropic protocol run finished<br>✓ answer quotes the PDF command and cites the page |
| S09 Agent RAG: question not covered by the KB | ✓ no matching passage -> agent says it is not in the KB (no invented runbook) |
| S10 Learned fixes join the RAG index | ✓ agent-learned fix is searchable and ranked first (learned boost) |
| S11 User cheat sheets are filed in the RAG folder automatically | ✓ New cheat sheet dialog: 'also save to the local RAG folder' is ticked by default<br>✓ cheat sheet saved in Documents (md, html, pdf)<br>✓ Markdown copy filed in the RAG folder kb\Cheatsheets<br>✓ HTML cheat sheet shows sections and commands<br>✓ Memory search finds the cheat sheet first<br>✓ Brain's create_cheatsheet files it in the RAG folder and returns its Memory id<br>✓ the Brain-made cheat sheet is searchable right away |
| S12 Persistence across restart (extraction cache reused) | ✓ all uploaded documents still indexed after restart<br>✓ restart re-index 50 ms using cached PDF/Office text<br>✓ same answer after restart |
| S13 Scale: 300 runbooks (3.4 MB, 5599 passages) | ✓ full index built in 0.8 s<br>✓ median search 4 ms<br>✓ needle-in-haystack: 20/20 unique markers found at rank 1 |

## Notepad++ files and OCR

| Scenario | Checks |
|---|---|
| S01 Upload 26 Notepad++ files at once (KB panel) | ✓ upload picker accepts any file (hosts, *.bak, *.log.1 have no/odd extensions)<br>✓ all 22 Notepad++ files indexed (22/22)<br>✓ summary toast instead of 26 toasts |
| S02 Every Notepad++ encoding: UTF-8, UTF-8-BOM, ANSI, UCS-2 LE/BE BOM, UTF-16 without BOM | ✓ npp_utf8.txt: found by search and decoded correctly ('€1200')<br>✓ npp_utf8_bom.txt: found by search and decoded correctly ('“approval”')<br>✓ npp_ansi_cp1252.txt: found by search and decoded correctly ('€1200 — owner’s “approval”')<br>✓ npp_ucs2_le_bom.txt: found by search and decoded correctly ('€1200')<br>✓ npp_ucs2_be_bom.txt: found by search and decoded correctly ('€1200')<br>✓ npp_utf16le_nobom.txt: found by search and decoded correctly ('€1200')<br>✓ ANSI file shows € — ’ “ ” correctly in the viewer |
| S03 Every EOL: Windows CR LF, Unix LF, Macintosh CR, mixed | ✓ eol_windows_crlf.txt: searchable, split into 4 lines<br>✓ eol_unix_lf.txt: searchable, split into 4 lines<br>✓ eol_old_mac_cr.txt: searchable, split into 4 lines<br>✓ eol_mixed.txt: searchable, split into 4 lines<br>✓ old-Mac CR-only file shows as separate numbered lines |
| S04 Odd / no extensions: .bak .cfg .conf .log.1 .out .nfo .text .config hosts | ✓ sshd_config.bak: indexed and found<br>✓ hosts: indexed and found<br>✓ server.cfg: indexed and found<br>✓ nginx.conf: indexed and found<br>✓ app.log.1: indexed and found<br>✓ job.out: indexed and found<br>✓ readme.nfo: indexed and found<br>✓ notes.text: indexed and found<br>✓ kube.config: indexed and found |
| S05 Content corner cases: Hindi/emoji, tabs, 5 MB single line | ✓ Hindi + emoji text searchable<br>✓ tab-separated file indexed<br>✓ 5 MB single-line minified JSON: needle found in 10 ms, cited as line 1 |
| S06 Edge files: empty, whitespace, renamed binary, NUL bytes, duplicate upload | ✓ empty file flagged 'empty file' (not a silent 0-passage doc)<br>✓ whitespace-only file flagged<br>✓ renamed binary (.exe as .txt) rejected, not indexed as garbage<br>✓ upload API explains the rejection<br>✓ log with NUL bytes indexed (NULs stripped)<br>✓ uploading the same file again replaces it (no duplicate) |
| S07 Drop a Notepad++ file (UTF-16, no extension) into the KB folder | ✓ UTF-16 file without extension dropped into the KB folder is picked up live |
| S08 Upload images and scans: PNG, JPG photo, thin-font photo, GIF, BMP, WEBP, TIFF, tiny, huge, transparent, EXIF, blank, corrupt, scanned PDF | ✓ 13 images / scanned docs uploaded and OCR'd in 51.0 s<br>✓ terminal_screenshot.png: OCR text found by search (rank 1)<br>✓ whiteboard_photo.jpg: OCR text found by search (rank 1)<br>✓ network_diagram.gif: OCR text found by search (rank 1)<br>✓ legacy_capture.bmp: OCR text found by search (rank 1)<br>✓ teams_paste.webp: OCR text found by search (rank 1)<br>✓ scanned_mop_2pages.tiff: OCR text found by search (rank 1)<br>✓ tiny_crop.png: OCR text found by search (rank 1)<br>✓ huge_phone_photo.jpg: OCR text found by search (rank 1)<br>✓ transparent_overlay.png: OCR text found by search (rank 1)<br>✓ rotated_exif.jpg: OCR text found by search (rank 1)<br>✓ blank_image.png: flagged with a clear reason<br>✓ corrupt.png: flagged with a clear reason<br>✓ scanned_handover.pdf: OCR text found by search (rank 1) |
| S09 Image search results, image viewer with OCR text, scanned PDF and TIFF pages | ✓ whiteboard photo found, marked OCR<br>✓ viewer shows the image and its OCR text<br>✓ scanned PDF (image only) OCR'd and cited with its page<br>✓ multi-page TIFF: page 2 cited |
| S10 AI: screenshot to a text-only model (OCR), RAG answer from a whiteboard photo | ✓ text-only model: screenshot answered from local OCR text<br>✓ agent RAG answer quotes the whiteboard photo and cites it [OCR] |
| S11 Text workbench: open Notepad++ files (encoding + EOL detection), save as UTF-8-BOM / CRLF | ✓ open npp_utf8.txt: status 'UTF-8 · Unix (LF) · 4 lines'<br>✓ open npp_utf8_bom.txt: status 'UTF-8-BOM · Unix (LF) · 4 lines'<br>✓ open npp_ansi_cp1252.txt: status 'ANSI (Windows-1252) · Unix (LF) · 4 lines'<br>✓ ANSI text decoded (€ — ’ “ ”)<br>✓ open npp_ucs2_le_bom.txt: status 'UTF-16 LE BOM · Unix (LF) · 4 lines'<br>✓ open npp_ucs2_be_bom.txt: status 'UTF-16 BE BOM · Unix (LF) · 4 lines'<br>✓ open npp_utf16le_nobom.txt: status 'UTF-16 LE · Unix (LF) · 4 lines'<br>✓ open eol_windows_crlf.txt: status 'UTF-8 · Mixed EOL: Windows (CR LF) + Unix (LF) · 4 lines'<br>✓ open eol_unix_lf.txt: status 'UTF-8 · Unix (LF) · 4 lines'<br>✓ open eol_old_mac_cr.txt: status 'UTF-8 · Macintosh (CR) · 4 lines'<br>✓ open eol_mixed.txt: status 'UTF-8 · Mixed EOL: Windows (CR LF) + Unix (LF) + Macintosh (CR) · 4 lines'<br>✓ binary file refused with a message<br>✓ Save as UTF-8-BOM + Windows CR LF: BOM present, only CRLF line ends<br>✓ saved file keeps the original name |
| S12 MOP .txt export opens cleanly in Notepad++ (UTF-8-BOM, CR LF) | ✓ MOP .txt starts with UTF-8 BOM (Notepad++ shows UTF-8-BOM)<br>✓ MOP .txt uses Windows CR LF only<br>✓ typographic dash/quotes folded to ASCII (copy-paste safe into a shell), command literal<br>✓ same bytes from the MOP generator |
| S13 Restart: OCR results cached (no re-OCR), everything still searchable | ✓ re-index after restart 0.63 s (13 images would take ~15 s to OCR again)<br>✓ image + Notepad++ needles still found |

## Connect, Transfer, Kube, Pulse, Memory, Vault, command line

| Scenario | Checks |
|---|---|
| S01 Brand: home screen (logo, tagline, Import / Export / New session) | ✓ window title is 'DVSynq AI'<br>✓ logo shown (toolbar, home, status bar)<br>✓ home screen: product name and tagline<br>✓ home screen is clean: no developer name, LinkedIn or module blurbs<br>✓ home screen: Import / Export / New session buttons |
| S02 Brand: subtle toolbar + status bar (name and LinkedIn only in About) | ✓ status bar: just 'DVSynq AI v1.1.36' (opens About)<br>✓ toolbar: no name or LinkedIn; Import and Export visible with their words<br>✓ toolbar module buttons: Brain, Transfer, Kube, Pulse, Memory<br>✓ every toolbar control fits and nothing overlaps<br>✓ status bar version opens About<br>✓ only DVSynq's own links can be opened (arbitrary URL refused) |
| S03 Brand: About dialog - product ecosystem table + identity + LinkedIn | ✓ ecosystem table has the 11 modules exactly as specified<br>✓ identity shows DVSynq.app<br>✓ identity shows dvsynq.yaml<br>✓ identity shows dvsynq.db<br>✓ identity shows #07090D<br>✓ identity shows #00E5FF<br>✓ identity shows #A855F7<br>✓ identity shows macOS-native, local-first, AI-enabled<br>✓ identity shows Dheeraj Vishwakarma<br>✓ About -> Connect on LinkedIn opens https://www.linkedin.com/in/dheeraj-vishwakarma-61350918 |
| S04 Brand: ecosystem rows open their module; module names on every panel | ✓ clicking 'DVSynq Kube' opens the Kube panel<br>✓ clicking 'DVSynq Memory' opens the Memory panel<br>✓ panel names: Connect, Flow, Brain, Transfer, Kube, Pulse, Memory<br>✓ Brain panel header 'DVSynq Brain', Vault and Insight in Tools |
| S05 Brand: theme (Midnight Black, Electric Cyan, Neon Violet) | ✓ DVSynq brand theme is the default<br>✓ Midnight Black / Electric Cyan / Neon Violet<br>✓ terminal colours follow the brand (background #07090D)<br>✓ brand theme listed first in Settings |
| S06 Migration: DheerTerm data -> DVSynq (sessions, settings, KB) on first start | ✓ DheerTerm data folder copied to the DVSynq folder on first start<br>✓ sessions carried over<br>✓ settings carried over (font 15) and old default theme -> DVSynq brand theme<br>✓ KB documents carried over<br>✓ settings now live in dvsynq.yaml<br>✓ the DheerTerm folder is left untouched (rollback possible) |
| S07 Configuration dvsynq.yaml + local database dvsynq.db | ✓ dvsynq.yaml written with a header and no secrets<br>✓ hand-edited dvsynq.yaml is applied (theme nord, font 17, readonly) and defaults fill the rest<br>✓ a broken dvsynq.yaml is set aside and DVSynq still starts with defaults<br>✓ dvsynq.db created (SQLite command history) |
| S08 DVSynq Connect: sessions by folder, open ALPHA9 over SSH | ✓ Connect panel lists the PROD sessions by folder<br>✓ ALPHA9 connected to the real SSH host |
| S09 Terminal typography, page view and local spelling | ✓ Spelling leaves flags intact<br>✓ Zoom and emphasis<br>✓ Formatting retains earlier output and updates the terminal<br>✓ Read-only page<br>✓ Page typography follows through to live output<br>✓ Session font restored |
| S10 DVSynq Transfer: SFTP upload + download (byte-identical) | ✓ upload over SFTP: byte-identical on the host<br>✓ download over SFTP returns the same size |
| S11 DVSynq Transfer: SCP mode - list, upload, download, mkdir, move, edit, delete | ✓ SCP mode lists the folder (ls over the exec channel)<br>✓ upload over SCP: byte-identical on the host<br>✓ download over SCP: same SHA-256<br>✓ mkdir in SCP mode<br>✓ rename/move in SCP mode<br>✓ remote editor read/write in SCP mode<br>✓ delete in SCP mode |
| S12 DVSynq Transfer: host without SFTP subsystem -> automatic SCP fallback | ✓ the DELTA host really has no SFTP subsystem (SFTP-only request fails)<br>✓ Auto mode falls back to SCP and lists the folder<br>✓ download works on the no-SFTP host (via SCP) |
| S13 DVSynq Kube: health sweep + pods (kubectl stand-in: no cluster on this machine) | ✓ health sweep summary: nodes Ready, crashy not running<br>✓ crashy shown in CrashLoopBackOff / Error<br>✓ pods view runs the literal command (no variables)<br>✓ pods: web Running |
| S14 DVSynq Kube: previous logs of the crash-looping pod (root cause) | ✓ previous logs of the crashed container show the root cause<br>✓ runtime had discarded the previous log -> fell back to the current container and said so<br>✓ commands are literal (kubectl -n prod-demo logs crashy ...) |
| S15 DVSynq Kube: changing actions are typed for review, never run; injection refused | ✓ rollout restart is typed into the terminal for review<br>✓ ... and NOT executed (deployment generation unchanged)<br>✓ panel says it was typed, not run<br>✓ shell injection in a namespace is refused<br>✓ switching hosts clears the Kubernetes target and result |
| S16 DVSynq Pulse: host health checked against the kernel and df on the host | ✓ 3 open tabs monitored<br>✓ CPU count matches the host<br>✓ memory total matches the host<br>✓ memory used % within 5 points of the host<br>✓ root disk % matches df<br>✓ hostname and uptime reported<br>✓ Pulse probes on the exec channel - nothing typed into the terminal<br>✓ overall state pill shown |
| S17 DVSynq Pulse: thresholds (warn / crit) and failed units | ✓ load 7.9 on 4 CPU -> warn<br>✓ 98% memory and 97% disk -> crit<br>✓ failed systemd unit reported |
| S18 DVSynq Memory: command history in dvsynq.db (command bar, Flow, Kube, Transfer) | ✓ clicking the Flow tab opens Flow (never closes it)<br>✓ command bar command recorded (source cmdbar, session ALPHA9, host)<br>✓ Flow snippet recorded (source flow)<br>✓ Kube commands recorded with exit codes (source kube)<br>✓ Transfer operations recorded (source transfer)<br>✓ search filters the history<br>✓ click puts the command back in the command bar |
| S19 DVSynq Flow: snippets, macros, MultiExec and scripts in one panel | ✓ inactive dock tabs' close buttons can't be hit by a click on the tab<br>✓ switching Flow/Tools tabs repeatedly never closes a panel<br>✓ Flow panel: snippets, macros, scripts & automation<br>✓ empty selection cannot broadcast<br>✓ MultiExec toggled from Flow<br>✓ Python scripts opened from Flow |
| S20 DVSynq Insight: root-cause workflows -> Brain | ✓ Insight offers 6 root-cause workflows<br>✓ Safe diagnosis masks evidence before approval<br>✓ Local review detects memory and restart signals without a model request<br>✓ Insight hands the question to DVSynq Brain |
| S21 DVSynq Vault + DVSynq Brain / Agents identity | ✓ Vault dialog opens from 'DVSynq Vault'<br>✓ Brain greets as DVSynq Brain with the tagline and Agents<br>✓ approval selector is labelled for DVSynq Agents<br>✓ agent system prompt carries the brand and every module |
| S22 Brand on MOP exports (txt / html / sh) | ✓ MOP .txt footer: Generated by DVSynq AI (no personal name in documents)<br>✓ MOP .html and .sh carry the product brand only<br>✓ MOP author defaults to DVSynq Agents |
| S23 Tab colours: every tab its own colour (tab, terminal frame, status bar) + Alt+number | ✓ 5 open tabs, every one with its own colour<br>✓ the tab bar shows each tab's colour<br>✓ the active terminal is framed in its tab colour<br>✓ status bar shows the active tab's colour chip<br>✓ ⌘2 switches to the second tab |
| S24 Tab colours: colour picker, Auto, and 'one colour per site folder' mode | ✓ picked colour applied to the tab<br>✓ 'Auto' picks a colour no other open tab uses<br>✓ 'one colour per site folder' mode: same folder -> same colour |
| S25 Multi-tab mode - Type: one command typed into 3 selected terminals (grid view, colour-framed) | ✓ Multi-tab bar opens with a chip per tab<br>✓ 3 tabs selected via chips<br>✓ typed into all 3 selected terminals<br>✓ ... and not into the unselected DELTA9-site tab<br>✓ the alpha site tab ran it as its own user<br>✓ recorded in the command history (source multitab) |
| S26 Multi-tab mode - Collect: one command on 3 site tabs, results side by side, differences highlighted | ✓ 3 result cards, one per selected tab<br>✓ each card shows that host's real file (DELTA: geo-redundant, file_mediation=stopped)<br>✓ differences against the first tab are highlighted<br>✓ 'outputs differ' summary<br>✓ nothing was typed into the terminals (exec channel)<br>✓ 'differences only' hides identical lines |
| S27 Multi-tab mode: dangerous commands ask first; select by site folder, All, Invert | ✓ dangerous multi-tab command needs confirmation, with impact<br>✓ Cancel: nothing ran on any tab<br>✓ site folder 'SITES' selects every open tab of that folder<br>✓ Invert selects the other connected tabs |
| S28 Multi-tab with DVSynq Brain: '#' on selected tabs, Brain selects tabs and runs side by side | ✓ '#' in multi-tab mode: Brain ran on exactly the selected tabs and compared them<br>✓ Brain's run appears in the Multi-run panel<br>✓ Brain ticked the site tabs and switched the bar to Collect (select_tabs)<br>✓ Brain's comparison shows both roles |
| S29 Multi-tab mode keyboard toggle (⇧⌘B) | ✓ ⇧⌘B toggles Multi-tab mode off<br>✓ ... and on again |
| S30 CLI: dvsynq sessions / version / help | ✓ dvsynq sessions lists all three PROD sessions by folder<br>✓ --json is machine-readable<br>✓ dvsynq version -> DVSynq AI 1.1.36<br>✓ help lists connect, sessions, kube, monitor, sftp, ai, ask |
| S31 CLI: dvsynq connect ALPHA9-style -> tab opens in the running window | ✓ dvsynq connect hands the session to the running window<br>✓ a new BRAVO9 tab opened in the window<br>✓ unknown session -> clear error, exit 2 |
| S32 CLI: dvsynq monitor (DVSynq Pulse in the console) | ✓ Pulse table for both hosts<br>✓ memory % / disk % columns match the host (~53.1% / 86%) |
| S33 CLI: dvsynq sftp / scp put + get (SHA-256) and SCP fallback | ✓ sftp: put is byte-identical<br>✓ sftp: get is byte-identical (via sftp)<br>✓ scp: put is byte-identical<br>✓ scp: get is byte-identical (via scp)<br>✓ no-SFTP host: dvsynq sftp falls back to SCP and lists files |
| S34 CLI: dvsynq kube (health sweep + previous logs) - kubectl stand-in | ✓ health sweep in the console: crashy found, exit 1 (problem)<br>✓ previous logs show the root cause |
| S35 CLI: dvsynq ask / ai (DVSynq Brain in the console, tools on the real host) | ✓ Noninteractive --yes cannot authorize a terminal command<br>✓ the tool step is shown in the console<br>✓ Certificate command requires interactive approval<br>✓ model received real tool output from the host<br>✓ dvsynq ai: interactive chat answers and exits cleanly |
| S36 CLI: dvsynq history + dvsynq config | ✓ CLI runs are in the shared history (dvsynq.db)<br>✓ history search finds the Kube panel's kubectl commands<br>✓ dvsynq config --path -> dvsynq.yaml<br>✓ dvsynq config shows the YAML without secrets |
| S37 DVSynq Transfer: WinSCP-style dual pane - Local (this PC) / Remote, wide view | ✓ Wide view docks Transfer full-width at the bottom<br>✓ Local pane lists this PC's folder<br>✓ Remote pane lists the host folder side by side<br>✓ panes are side by side in wide view<br>✓ Places menu offers Home (and Desktop/Downloads/Documents where present) |
| S38 DVSynq Transfer: drag a local folder onto Remote -> recursive upload | ✓ dragging a local folder onto Remote uploads it recursively<br>✓ byte-identical (400 KB binary)<br>✓ transfer queue shows files, folders, size and protocol |
| S39 DVSynq Transfer: drag a remote file/folder onto Local -> download (folder-row targets) | ✓ dragging a remote file onto Local downloads it into the open folder<br>✓ dropping on a local folder row targets that folder (deploy-bundle/deploy-bundle) |
| S40 DVSynq Transfer: multi-select, Upload ->, overwrite confirm, F5 | ✓ ⌘click selects several local items<br>✓ Upload -> copies the selection to the remote folder<br>✓ re-upload asks before overwriting and overwrites after OK<br>✓ F5 in the Remote pane downloads the selection |
| S41 DVSynq Transfer: double-click navigation, New folder, drop from Finder, drag out to Finder | ✓ double-click opens a local folder<br>✓ Up goes to the parent folder<br>✓ double-click opens a remote folder<br>✓ double-click on a remote file downloads it<br>✓ New local folder<br>✓ files dropped from Windows Finder onto Local are copied into that folder<br>✓ remote files can be dragged out to Finder/desktop (DownloadURL) |
| S42 DVSynq Transfer: folder download by drag on the host without SFTP (SCP) | ✓ no-SFTP host browses over SCP<br>✓ whole remote folder downloaded over SCP (drag) |
| S43 DVSynq Transfer with DVSynq Brain (transfer_files) | ✓ the transfer asked for approval first (DVSynq Agents, ask mode)<br>✓ DVSynq Brain downloaded the folder with transfer_files<br>✓ Brain's transfer is in the command history |
| S44 Configuration export: everything to one file, passwords encrypted with a passphrase | ✓ one file saved to Downloads (native window safe - no browser download needed)<br>✓ all sessions, folders, settings, snippets and layouts are in it<br>✓ passwords and the API key are encrypted, never in plain text<br>✓ dialog shows what was exported |
| S45 Configuration import: preview, wrong passphrase refused, merge restores sessions + passwords + settings, backup first | ✓ BRAVO9 deleted and theme changed (to be restored)<br>✓ a wrong passphrase is refused and nothing is imported<br>✓ merge restored BRAVO9 with its saved password<br>✓ existing sessions updated, not duplicated<br>✓ settings restored (theme back from dracula)<br>✓ the configuration before the import was backed up<br>✓ Connect panel shows the restored session at once |
| S46 CLI: dvsynq config --export / --import (move to a new computer) | ✓ dvsynq config --export writes the same configuration<br>✓ dvsynq config --import on a new computer (merge)<br>✓ the new computer has every session<br>✓ passwords decrypted on the new computer |
| S47 Minimal look (SuperPuTTY style): menu bar + quick connect + sessions; View -> Full toolbar | ✓ menu bar File / View / Tools / AI / Help shown<br>✓ only the essentials: logo, menus, quick connect<br>✓ hot-button toolbar hidden (View menu brings it back)<br>✓ File menu: New session, Import, Export, Vault, Settings<br>✓ View menu: quick-access toolbar on/off, show any panel or bar<br>✓ Familiar menu bar: File Edit View Session Tools AI Window Help<br>✓ The Edit menu opens Edit (Copy, Paste, Find)<br>✓ arrow keys move to the next menu (View)<br>✓ Window menu lists the open tabs<br>✓ the ▾ Toolbar button expands the quick-access toolbar (menus stay)<br>✓ ⌥⌘T minimises it again<br>✓ full toolbar restored |
