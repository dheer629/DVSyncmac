# DVSynq AI User Guide

DVSynq AI ("Think. Connect. Command.", by Dheeraj Vishwakarma) is an intelligent terminal for macOS (SuperPuTTY-style)
with MobaXterm/SecureCRT features and a built-in AI brain. Modules: DVSynq Connect (sessions), Transfer (SFTP/SCP),
Kube (Kubernetes), Flow (snippets, macros, scripts), Pulse (monitoring), Insight (AI root cause), Vault (credentials),
Memory (local RAG + command history), Brain (natural language to CLI) and Agents (approval-gated operations).

## Tab colours
Every tab gets its own colour (tab, terminal frame, pane header, status bar). Tab menu -> Colour... for swatches, custom, Auto or none.
Settings -> Tab colours: every tab its own colour, one colour per site folder, or off. ⌘1..⌘9 jump to tabs 1-9.

## Multi-tab command mode (⇧⌘B)
The Multi-tab bar above the command bar picks target tabs: coloured chips, All, None, Invert, or a site folder (PROD/ALPHA).
Type mode: Enter types the command into every selected terminal. Collect mode: Enter runs it on every selected tab in parallel
and shows the results side by side in the Multi-run panel (differences highlighted, copy/save/compare with Brain).
Dangerous commands ask for confirmation with their impact. Start with # to let DVSynq Brain run and compare on the selected tabs.

## DVSynq Kube
Open with the Kube toolbar button. Fill context (optional) and namespace (empty = all), then: Health sweep, Nodes, Pods,
Not running, Restarting, Warnings, Top pods, Deployments, Services, PVCs, Logs / Prev. logs / Describe (pod name; double-click
a pod in the output to pick it). Commands run on the active tab's SSH exec channel and are shown literally.
Rollout restart / Delete pod / Scale are only typed into the terminal - review and press Enter yourself.
CLI: `dvsynq kube ALPHA9 -n <namespace>` and `dvsynq kube ALPHA9 previous -n <namespace> --pod <pod>`.

## DVSynq Pulse
Pulse shows every open host: load per CPU, memory, disk (/ and /var), uptime, failed systemd units and latency, plus
tunnel state. Warn at load 1.0/CPU, 85% memory or disk; critical at 2.0/CPU or 95%. Auto refresh every 30 s while visible.
"Insight" asks DVSynq Brain for the root cause of anything not OK. CLI: `dvsynq monitor ALPHA9 BRAVO9 --watch 30`.

## DVSynq Transfer (SFTP and SCP) - WinSCP style
Two panes: Local (this Mac) and Remote (the tab's host). Drag files/folders between them (recursive), drop files from Finder onto either
pane. ⌘/⇧ multi-select, Upload -> / <- Download buttons, F5, double-click to open a folder or
transfer a file. Wide view docks Transfer full-width. Existing files are never overwritten without asking.
Protocol selector: Auto (SFTP, falling back to SCP when the server has no SFTP subsystem), SFTP, or SCP.
CLI: `dvsynq sftp ALPHA9 ls|get|put ...`, `dvsynq scp ...` forces SCP.

## DVSynq Memory - command history
Memory panel -> Command history: every command sent from the command bar, Flow snippets, Brain/Agents, Kube, Transfer
and the CLI, with session, host and exit code (stored in dvsynq.db). Click to reuse, ▶ to run on the active tab.
CLI: `dvsynq history <words> [--source agent|cmdbar|kube|transfer|cli|flow] [--unique]`.

## Command line (dvsynq)
`dvsynq` opens the window; `dvsynq connect ALPHA9` opens a tab in the running window; `dvsynq sessions`;
`dvsynq ask "Why are my Kubernetes pods restarting?" --session ALPHA9`; `dvsynq ai` for a console chat;
`dvsynq config` shows dvsynq.yaml. AI shell commands require interactive approval even with `--yes`. That flag covers eligible non-terminal steps only.

## Configuration
Settings live in `dvsynq.yaml` in the data folder (`~/Library/Application Support/DVSynq`). Edit it while DVSynq is closed, or use Settings.
Secrets are never written there (they stay encrypted in secrets.json).

## Layout of the window
- Left dock: Connect (session tree, folders), Tunnels, Flow (snippets, macros, scripts), Tools (Vault, Insight, network, JWT...).
- Center: terminal tabs. View modes (toolbar): Tabs, Grid (all tabs tiled), Split vertical, Split horizontal.
- Bottom: command bar (SecureCRT "chat window" / SuperPuTTY command bar) and button bar.
- Right dock: Brain (AI, ⇧⌘A), Transfer (SFTP/SCP, ⇧⌘S), Kube, Pulse, Memory (knowledge base + command history), Documents.
- Footer status bar: connection status, latency (SSH keepalive RTT), bytes, log/recording indicators.

## Quick connect
Type `user@host:port` in the quick connect box and press Enter. Prefix with `telnet://`, `raw://`, `serial://COM3@115200` or `local://` for other protocols. Tick "save" to store it as a session.

## Sessions and folders
- New session: sidebar "+" button or ⌘N. Fields: name, folder (use `/` for nesting, e.g. `PROD/ALPHA`), protocol, host, port, username, authentication (auto, password, key, agent), key file (.pem/.key/OpenSSH; convert .ppk with PuTTYgen), identity (credential vault), jump host (another saved SSH session used as bastion).
- Advanced: startup commands (one per line, sent after login), logon actions (SecureCRT expect/send pairs), SSH tunnels started with the session, X11 forwarding (needs VcXsrv/Xming on the PC, display `localhost:0`), agent forwarding, auto-reconnect, session logging, keyword highlighting, tab color, environment variables, terminal type, encoding.
- Right-click a session: Connect, Connect in new window, Edit, Duplicate, Delete, Move to folder, Open in Terminal / SFTP app, Copy as ssh command.
- Drag & drop sessions between folders.
- Passwords are stored only if "save password" is ticked; they are encrypted (AES-256) with a key kept in your macOS login Keychain. macOS may ask once to let DVSynq use it: choose Always Allow.

## Credential vault (identities)
Tools → Identities. An identity holds username + password or key file. Point many sessions to one identity; change the password once.

## Importing sessions
Tools → Import:
- PuTTY saved sessions (a `.reg` export from the Windows PC) including port forwardings, X11, agent forwarding.
- SuperPuTTY `Sessions.XML` (folders preserved).
- MobaXterm `.mxtsessions` or `MobaXterm.ini` (SSH, Telnet, RDP, VNC, serial, folders).
- SecureCRT: the Sessions folder (`~/Library/Application Support/VanDyke/SecureCRT/Config/Sessions`) or a zip of it.
- OpenSSH `~/.ssh/config` (HostName, User, Port, IdentityFile, ProxyJump, Local/Remote/DynamicForward).
- DVSynq JSON export.
## Export / import the configuration (backup, new PC)
- Tools → **Export config** saves `DVSynq-config-<date>.json` to Downloads.
  - It holds sessions + folders, the credential vault, tunnels, snippets (incl. pinned hot buttons), macros, layouts and settings.
  - Saved passwords and API keys are added only when you set a passphrase, and are then encrypted.
- Tools → **Import / restore** → DVSynq configuration: Merge (default) or Replace.
  - Enter the passphrase if the file has passwords. A wrong one imports nothing.
  - The current configuration is first saved to `~/Library/Application Support/DVSynq/backups/`.
- CLI: `dvsynq config --export FILE [--passphrase P]`, `dvsynq config --import FILE [--replace] [--passphrase P | --skip-secrets]`.
- Other formats: sessions-only JSON and an OpenSSH config (Export dialog links).

## Tabs
- Right-click a tab: Duplicate, Reconnect, Rename, Color, Start/stop logging, Record macro, Save scrollback, Save as session, Close.
- ⌃Tab / ⌃⇧Tab switch tabs, ⌘W closes, ⇧⌘D duplicates, ⌘F searches the scrollback.
- Tick the checkbox on tabs to put them in the broadcast group.
- Copy on select and right-click paste work like PuTTY (configurable).

## MultiExec (MobaXterm) and command bar
- Check the current terminal and at least one other connected terminal. Press ⇧⌘M and confirm the list. MultiExec mirrors typing only to that group. Changing selection, leaving the group, losing a connection or reloading stops mirroring. Disable it before typing credentials.
- A snippet keeps its initial destinations. If delivery stops, inspect each terminal before retrying. Earlier commands can already have run.
- Command bar: type a command, choose target (Active / Selected / All) and press Enter. History with Up/Down.
- Start the command bar line with `#` to ask the AI to write the command for you (it is inserted, not executed).

## Snippets, command builder and button bar
- Snippets panel: saved commands in folders. Click to send to the active tab, Shift+click to send to selected tabs.
- Placeholders: `{{namespace}}`, `{{pod}}`, `{{context:alpha9-11-k8s2-oidc|alpha9-11-k8s1-oidc|charlie9-11-k8s1-oidc}}` open a form before sending (choices after `:` separated by `|`).
- Pin a snippet to the button bar (star icon) for one-click access.

## Macros
Tab menu → Record macro, type, then Stop and name it. Replay from the Snippets panel (Macros section) on any tab. Timing is preserved (max 2 s per step).

## Scripts (SecureCRT style)
Tools → Scripts. Python scripts with the `dt` object:
`dt.open(session)`, `dt.send(tab, text)`, `dt.sendline(tab, text)`, `dt.wait_for(tab, regex, timeout)`, `dt.run(tab, command)`, `dt.screen(tab, lines)`, `dt.broadcast(text)`, `dt.log(...)`, `dt.sleep(s)`, `dt.tabs()`.
Scripts are stored in `~/Library/Application Support/DVSynq/scripts`.

## SFTP browser
Opens automatically for SSH tabs (setting "SFTP side panel on connect"). Navigate, upload (button or drag files in), download, rename, delete, mkdir, chmod, open a file in the built-in editor (⌘S saves back), "Tail in terminal", "Analyze with AI".

## Tunnels (MobaSSHTunnel)
Sidebar → Tunnels. Types: Local (-L), Remote (-R), Dynamic SOCKS5 (-D). Start/stop, autostart at launch, Diagnose (Tunnel Doctor). Tunnels can also be attached to a session (start with the tab).

## Network tools
Tools → Network: ping, TCP port check, port scanner (ranges like `8000-8100`), DNS lookup, which process holds a local port, find a free port.

## Keyword highlighting
Settings → Highlighting. Regex rules with ANSI colors (`1;31` bold red, `1;33` yellow, `32` green, `36` cyan, `35` magenta). Not applied inside full-screen apps (vim, top, less).

## Logging
Per session or global. Logs go to `~/Library/Application Support/DVSynq/logs` with optional timestamp per line. File → Session logs lists and opens them.

## Layouts
Toolbar → Layouts: save the open tabs and view, restore later. The last layout is restored at startup (setting).

## External tools
RDP and VNC sessions open in Windows App (App Store) and Screen Sharing. Sessions can also open in Terminal and in an SFTP app such as Cyberduck: Settings → General.

## JWT decoder
Tools → JWT: paste a token (Keycloak / Entra / OIDC). Shows header, claims, expiry, roles, groups. Signature is not verified (offline).

## Documents and MOPs
Documents panel lists MOPs and reports. Formats: `.txt` (Notepad++ friendly, CRLF), `.pdf`, `.html` (print / open in Word), `.md`, `.sh`, `.ps1`. Ask the agent "make a MOP of what we just did".
Every new MOP is also saved to the `MOP` folder of the knowledge base (local RAG), so search and Brain find it at once. Creating the same MOP again (title + environment) replaces it there; a copy you edited is kept. Turn it off in Settings → General, or untick **Memory** in the New MOP window.

## Command line
Install the `dvsynq` command with File → Install the dvsynq command. Options: `dvsynq --browser` (browser window), `--port N`, `--data-dir PATH`, `--smoke` (installation checks), `--selftest` (end-to-end tests), `--version`.

## Review and format output
Use − and + to zoom all open and future tabs, including previous output. ⌘0 resets zoom. Choose Sans serif, emphasis and spacing from the toolbar. Page view displays a snapshot with natural spacing. Use Format → Save default to retain changes. Reset clears overrides and Save default persists the reset.

## Keyboard shortcuts
| Keys | Action |
|---|---|
| ⇧⌘P | Command palette (all actions, sessions, snippets) |
| ⌘T | Quick connect |
| ⌘N | New session |
| ⌘W | Close tab |
| ⇧⌘D | Duplicate tab |
| ⌃Tab | Next tab |
| ⌘F | Find in scrollback |
| ⌥⌘F | Replace in an editable copy of terminal output |
| ⇧⌘H | Find across all terminal tabs |
| F3 / Shift+F3 | Next / previous match |
| ⌘/ | Search keyboard shortcuts |
| ⇧⌘M | MultiExec on/off |
| ⇧⌘A | AI agent panel |
| ⇧⌘S | SFTP panel |
| ⇧⌘G | Grid view |
| ⇧⌘E | Explain selection with AI |
| ⌘= / ⌘- | Font size |


## Knowledge base (local document RAG)
- Open **KB** (toolbar) and press ⤒ to upload your runbooks and MOPs: PDF, Word (.docx), Excel (.xlsx), PowerPoint (.pptx), Markdown, text, logs, YAML/JSON, scripts. Several files at once are fine.
- You can also copy files into the KB folder (hover the counter next to "Knowledge base" to see it); they are indexed automatically.
- Extraction, indexing and search run locally. AI features can send retrieved passages to your selected provider. Review sensitive documents before using them with AI.
- Search shows passages with highlighted words and a citation such as `user:ALPHA_runbook.pdf:43 (page 2)`. Click it to open the document at that line; "Open original" opens the PDF or Office file.
- **Ask the agent about …** answers from your documents and cites the passage. Check each citation against the original document before acting.
- Scanned PDFs and images (PNG/JPG/GIF/BMP/WEBP/TIFF screenshots, whiteboard photos) are read with **local OCR**, offline, and get an OCR badge. Recognition can contain small errors (0/O, l/1).
- Any Notepad++ text file works: UTF-8, UTF-8-BOM, ANSI, UCS-2/UTF-16, any line ending, any extension (hosts, .bak, .log.1, .cfg ...).
- Text workbench → "⇤ file" opens a file and shows its encoding and line endings, like Notepad++'s status bar. Save .txt lets you choose UTF-8 / UTF-8-BOM and CR LF / LF.

## Custom APIs and locally running AI

Settings -> AI agent -> **+ Add custom API** saves your own AI endpoint by name: a company AI gateway, another cloud, or a
model server on this Mac or the LAN. Set the base URL, protocol (OpenAI-compatible or Anthropic Messages), how the key is
sent (Authorization Bearer, api-key, x-api-key, a custom header name, or no key), extra headers, model and TLS (company CA
file, or verification off for a trusted lab server). Test connection, then Save and use.
**Find local AI** scans this Mac (or one host you name) for Ollama 11434, LM Studio 1234, llama.cpp/LocalAI 8080, vLLM 8000,
Jan 1337, text-generation-webui 5000, KoboldCpp 5001, GPT4All 4891, Open WebUI 3000, LiteLLM 4000 and Xinference 9997,
then adds the model you pick. Local servers are reached directly (no proxy) and nothing leaves the Mac.
Command line, for one run: `dvsynq ask "question" --provider "Ollama (this Mac:11434)"`.
A custom API's **Credentials** can be an API key, **Browser sign-in (company SSO)** - OAuth 2.0 / OpenID Connect with
issuer URL, client ID, scopes and the registered redirect URI such as http://localhost:8400/callback; Save and use opens
the company login, tokens renew automatically - or a **token printed by a command** (a company CLI; plain text or a JSON
field). Console: `dvsynq login "<name>"`, `--status`, `--logout`.
