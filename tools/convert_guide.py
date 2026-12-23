"""Mac edition of the DVSynq user guide, generated from the Windows guide so the two stay in step.

    python tools/convert_guide.py WINDOWS_USER_GUIDE.md REPORTS VERSION

REPORTS holds the Mac test run: one folder per suite (ui, features, ai, tunnels, rag, npp_ocr, dvsynq, guide) and native/, app/.
Every figure is replaced by the matching Mac capture. The run stops if a figure has no capture or Windows wording is left.
"""
import re
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SRC, REP, VER = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]

# Windows figure -> (report folder, start or part of the file name of the Mac capture)
FIG = {
    "1.1.23/brand": ("app", "app-02-first-start"), "1.1.23/connect": ("native", "M03-"), "1.1.23/palette": ("ui", "a_palette"),
    "1.1.31/guide/": ("guide", None), "1.1.23/home": ("native", "M19-"), "handbook/toolbar": ("ui", "Hot_button_toolbar"),
    "1.1.23/session": ("ui", "S05a_session_editor"), "handbook/import": ("native", "M02-"), "1.1.23/export": ("guide", "export"),
    "1.1.23/restore": ("dvsynq", "S45_"), "terminal-focus": ("features", "Command_bar_shows_recipients"), "1.1.23/grid": ("native", "M08-"),
    "handbook/logs": ("ui", "Session_logging"), "1.1.23/group": ("ui", "Command_bar_broadcast"), "1.1.23/compare": ("native", "M09-"),
    "handbook/comparison": ("ui", "a_compare_tabs"), "1.1.28/format": ("features", "a_format_bar_styled"), "1.1.28/document": ("features", "a_page_view"),
    "handbook/find": ("native", "M05-"), "1.1.23/replace": ("features", "a_replace"), "1.1.23/filter": ("ui", "a_filter_lines"),
    "handbook/regex": ("ui", "a_regex_tester"), "handbook/text": ("ui", "a_text_workbench"), "handbook/claims": ("ui", "JWT_decoder"),
    "1.1.23/diff": ("ui", "a_compare_tabs"), "1.1.23/transfer": ("native", "M10-"), "handbook/upload": ("dvsynq", "S10_"),
    "1.1.23/folders": ("dvsynq", "S38_"), "handbook/fileeditor": ("ui", "a_remote_editor"), "1.1.23/doctor": ("ui", "Tunnel_Doctor_on_real"),
    "handbook/tunnelform": ("ui", "Create__L_tunnel"), "handbook/trace": ("tunnels", "a_tunnel_doctor"), "handbook/dns": ("ui", "Network_tools"),
    "1.1.23/kube": ("dvsynq", "S13_"), "1.1.23/logs": ("dvsynq", "S14_"), "handbook/kubecli": ("dvsynq", "S34_"),
    "1.1.23/pulse": ("native", "M13-"), "handbook/clihealth": ("dvsynq", "S32_"), "1.1.24/openai": ("guide", "signin-openai"),
    "1.1.24/gemini": ("guide", "signin-gemini"), "1.1.24/azure": ("guide", "signin-azure"), "handbook/settings": ("features", "a_ai_settings"),
    "1.1.23/spelling": ("features", "a_spelling"), "handbook/approve": ("native", "ai-approval"), "1.1.23/review": ("features", "a_approval"),
    "1.1.23/attach": ("ai", "Attachments__image"), "handbook/insight": ("guide", "insight"), "1.1.27/safe": ("features", "a_safe_diagnosis"),
    "1.1.27/findings": ("features", "Safe_diagnosis__local"), "handbook/evidence": ("rag", "S01_"), "1.1.23/citation": ("rag", "itation"),
    "handbook/ocr": ("npp_ocr", "S09b_"), "handbook/result": ("rag", "earch"), "1.1.23/history": ("dvsynq", "S18_"),
    "1.1.23/snippet": ("ui", "Command_builder"), "handbook/script": ("ui", "Python_script"), "1.1.23/vault": ("native", "dialog-vault"),
    "1.1.23/mop": ("ui", "MOP_generator"), "1.1.37/ec2-ppk-connected": ("tunnels", "a_ec2_ppk_connected"), "1.1.37/import-key": ("tunnels", "S11b_import_key"), "1.1.37/key-only-advice": ("tunnels", "S11_PuTTY__ppk"), "mac/ppk-login": ("tunnels", "S13_PuTTY_key"),
    "1.1.36/company-sso-form": ("ai", "company_sso_form"), "1.1.36/company-sso-signed-in": ("ai", "company_sso_signed_in"),
    "1.1.35/find-local-ai": ("ai", "a_find_local_ai"), "1.1.35/local-ai-selected": ("ai", "b_local_ai_selected"),
    "1.1.35/custom-api": ("ai", "c_custom_api"), "1.1.34/cheatsheet-dialog": ("rag", "a_cheatsheet_dialog"), "1.1.34/cheatsheet-html": ("rag", "b_cheatsheet_html"),
    "1.1.34/cheatsheet-memory": ("rag", "c_cheatsheet_in_memory"), "1.1.33/mop-new": ("guide", "mop-new"), "1.1.33/mop-memory": ("guide", "mop-memory"),
    "1.1.23/workspace": ("ui", "drag_panels_to_dock"), "handbook/layouts": ("ui", "Layouts__save"), "1.1.23/theme": ("native", "dialog-settings"),
    "handbook/theme": ("guide", "tab-colour"), "handbook/cli": ("dvsynq", "S30_"), "1.1.23/config": ("dvsynq", "S46_"),
    "1.1.23/keys": ("native", "M06-"), "1.1.23/cli": ("dvsynq", "S31_"),
}
CAPTIONS = {      # figures whose Mac picture shows something else than the Windows one
    "15": "Compare tabs marks the lines that differ between two sessions.",
    "18": "Find selects a match in a macOS install log. The shell input is left untouched.",
    "23": "A synthetic token decoded offline: claims, roles and validity.",
    "29d": "Check tunnels on the gateway: the SOCKS listener and the -L forward both work.",
    "30": "A local forward (-L) created on a free port and running in the Tunnels panel.",
    "32": "A port scan of localhost lists the open ports and the SSH banner of each.",
    "36": "Pulse shows load, memory, disk and uptime of each host.",
    "43": "The approval card shows the command, its reason and the target before anything runs.",
    "44": "A command that creates a file waits for approval in the named terminal.",
    "55": "A Python script opens a session, runs a command on the host and logs the result.",
    "59": "A saved layout reopened its tabs after all tabs were closed.",
    "58": "A workspace with panels docked below and beside the terminal.",
}
KEYS = [
    (r"Ctrl\+Shift\+Tab", "⌃⇧Tab"), (r"Ctrl\+Tab", "⌃Tab"), (r"Ctrl\+Shift\+([CV])\b", r"⌘\1"), (r"Ctrl\+F1\b", "⌥⌘T"), (r"Ctrl\+H\b", "⌥⌘F"),
    (r"Ctrl\+G\b", "⌘L"), (r"Ctrl\+F2", "⌘F2"), (r"Ctrl\+PgDn and Ctrl\+PgUp", "⇧⌘] and ⇧⌘["), (r"Ctrl\+W, Ctrl\+F4", "⌘W"), (r"Ctrl\+Z, Ctrl\+Y", "⌘Z, ⇧⌘Z"),
    (r"Ctrl\+Shift\+", "⇧⌘"), (r"Ctrl\+plus", "⌘+"), (r"Ctrl\+minus", "⌘-"), (r"Ctrl\+comma", "⌘,"), (r"Ctrl\+mouse wheel", "⌘ and scroll"),
    (r"Ctrl\+click", "⌘-click"), (r"Alt\+click", "Option-click"), (r"Alt\+1 … Alt\+9", "⌘1 … ⌘9"), (r"Ctrl\+", "⌘"),
]


def section(s, start, end, new):
    i = s.index(start)
    j = s.index(end, i + len(start)) if end else len(s)
    return s[:i] + new + s[j:]


INSTALL = """## 1. Install and upgrade

**macOS 14 or later** · Choose the file for your Mac. To check which you have, open the Apple menu → **About This Mac**.

| Your Mac | File |
|---|---|
| Apple silicon (M1 and later) | `DVSynq-%(v)s-AppleSilicon.dmg` |
| Intel | `DVSynq-%(v)s-Intel.dmg` |

1. Download the file and `SHA256SUMS.txt` from the [release page](https://github.com/dheer629/DVSyncmac/releases/latest) and compare the hash:

```bash
shasum -a 256 ~/Downloads/DVSynq-%(v)s-AppleSilicon.dmg
```

2. Open the DMG and drag **DVSynq** to **Applications**.
3. Open DVSynq. macOS blocks it, because this build is not notarised by Apple. Go to **System Settings → Privacy & Security**, click **Open Anyway** and confirm. This is asked once per version.

macOS can ask three more questions:

| Question | Why | Answer |
|---|---|---|
| Find devices on local networks | SSH to machines on your own network | Allow |
| Use the Keychain item "DVSynq AI" | Read the key that protects saved passwords, usually after an update | Always Allow |
| Access Desktop, Documents or Downloads | Transfer reads or saves files there | Allow, if you use those folders |

**Verify installation** Run `/Applications/DVSynq.app/Contents/MacOS/DVSynq --smoke` in Terminal. Exit code 0 means all checks passed.

**Upgrade.** Quit DVSynq, open the new DMG and replace the app in Applications. Sessions and settings stay in `~/Library/Application Support/DVSynq`.

**Moving from Windows.** On the PC choose **File → Export configuration**, tick *Include saved passwords and API keys* and set a passphrase. On the Mac choose **File → Import sessions / restore configuration** and pick that file.

![First start from Applications.](images/1.1.23/brand.jpg)

*Figure 01 · First start from Applications.* [Full size](images/1.1.23/brand.jpg)

[Contents](#contents) · [Next](#your-first-five-minutes)

---

"""
PPK = """
### If a key is not accepted

| Message in the terminal | What to do |
|---|---|
| private key file not found | The session came from another computer. Import its key file on this Mac |
| wrong passphrase for the private key | Type it again. Return on an empty line skips the key when the method is *Auto* |
| … did not accept the key | Add the public key to `~/.ssh/authorized_keys` on the host |

To use one key for many sessions, import it once in **Tools → DVSynq Vault** and select that identity in each session.
Key files are not part of a configuration export. Import them again on a new computer.

![The passphrase is asked in the terminal. A wrong one is reported.](images/mac/ppk-login.png)

*Figure 10e · The passphrase is asked in the terminal. A wrong one is reported.* [Full size](images/mac/ppk-login.png)

---
"""
CONNECTION = """- **Connection** and **Data**: keepalive (empty uses the value in Settings, 0 turns it off; Telnet sends keepalives too), automatic reconnect, Nagle, the auto-login user name, terminal type and environment variables.
- **Terminal → Local echo**: *Auto* shows and edits the line on this Mac when a Telnet or Raw server does not echo. *On* and *Off* force it.
- **Serial**: speed, data bits, parity, stop bits and **Flow control** (None, XON/XOFF, RTS/CTS or DSR/DTR).
- **Tunnels**: a remote forward (`-R`) listens on the server's `localhost` unless you type another address. IPv6 addresses such as `[::1]` work for local and dynamic forwards.
- **X11**: needs an X server such as [XQuartz](https://www.xquartz.org). The remote host gets a one-time cookie. The real one stays on this Mac."""
s = SRC.read_text(encoding="utf-8")
s = section(s, "## 1. Install and upgrade", "### Your first five minutes", INSTALL % {"v": VER})
for a, b in [
    ("2. In a Windows PowerShell tab, run the example below. If you use another shell, start PowerShell first with `powershell.exe`.", "2. Run the example below in that tab. It uses your login shell."),
    ("```powershell\nhostname\n'service=api status=ready'\n'service=worker status=pending'\n'service=queue status=ready'\n```",
     "```bash\nhostname\necho 'service=api status=ready'\necho 'service=worker status=pending'\necho 'service=queue status=ready'\n```"),
    ("| File · Alt+F |", "| File |"), ("| Edit · Alt+E |", "| Edit |"), ("| View · Alt+V |", "| View |"), ("| Session · Alt+S |", "| Session |"),
    ("| Tools · Alt+T |", "| Tools |"), ("| AI · Alt+A |", "| AI |"), ("| Window · Alt+W |", "| Window |"), ("| Help · Alt+H |", "| Help |"),
    ("Use the arrow keys to move within menus, Enter to select and Esc to close.", "The most used commands are also in the macOS menu bar at the top of the screen. In an open menu, use the arrow keys, Return to select and Esc to close."),
    ("key / agent-Pageant)", "key / agent)"), ("protected with Windows DPAPI", "encrypted with a key kept in the macOS Keychain"), ("encrypted with Windows DPAPI", "encrypted, key in the macOS Keychain"), ("Open in PuTTY/WinSCP", "Open in Terminal / SFTP app"),
    ("`serial://COM3@115200`", "`serial:///dev/cu.usbserial-1410@115200`"), ("- PuTTY saved sessions (Windows registry) or a PuTTY `.reg` export", "- A PuTTY `.reg` export from the Windows PC"),
    ("### Restore on another PC", "### Restore on another Mac or PC"), ("Restore on another PC](#restore-on-another-pc)", "Restore on another Mac or PC](#restore-on-another-mac-or-pc)"), ("(#restore-on-another-pc)", "(#restore-on-another-mac-or-pc)"),
    ("D:\\backup\\dvsynq-config.json", "~/Backup/dvsynq-config.json"), ("DPAPI-encrypted", "encrypted"),
    ("Ctrl+C cancels, and Enter on a closed tab reconnects.", "⌃C cancels, and Return on a closed tab reconnects."),
    ("**Find in scrollback** (**Ctrl+F**), copy (**Ctrl+Shift+C**), paste (**Ctrl+Shift+V**)", "**Find in scrollback** (**Ctrl+F**), copy (**⌘C**), paste (**⌘V**)"),
    ("Select **Sans serif**, Segoe UI, Aptos, Calibri, Arial or a fixed-width font.", "Select **Sans serif**, Helvetica Neue, Avenir Next, Arial or a fixed-width font such as Menlo."),
    ("**Local** (this PC)", "**Local** (this Mac)"), ("| From Windows Explorer | Drop files", "| From Finder | Drop files"),
    ("| Out to Explorer / desktop | Drag a remote file out of the window. |", "| Out to Finder | Use **Download**, or drag the file to the Local pane. Dragging out of the window is not supported on macOS. |"),
    ("C:\\Temp\\fix.yaml", "~/Desktop/fix.yaml"), ("C:\\Temp\\messages", "~/Desktop/messages"), ("C:\\Temp\\fileserver6.log", "~/Desktop/fileserver6.log"),
    ("Sessions imported by older versions are completed once from the PuTTY saved session in the registry the first time they are needed.", "On a Mac, import the SuperPuTTY file and the PuTTY `.reg` export together so these settings come across."),
    (" and finally in your PuTTY saved sessions", ""),
    ("### Monitor from PowerShell", "### Monitor from Terminal"), ("[Monitor from PowerShell](#monitor-from-powershell)", "[Monitor from Terminal](#monitor-from-terminal)"), ("(#monitor-from-powershell)", "(#monitor-from-terminal)"),
    ("Press Ctrl+C in the console", "Press ⌃C in Terminal"), ("Stop watch mode with Ctrl+C.", "Stop watch mode with ⌃C."), ("Windows protects the local browser session with DPAPI.", "The local browser session is encrypted with a key in the macOS Keychain."),
    ("Run `dvsynq history kubectl --unique` in PowerShell.", "Run `dvsynq history kubectl --unique` in Terminal."),
    ("Secrets are encrypted, key in the macOS Keychain for your Windows user for saved credentials.", "Saved credentials are encrypted with AES-256. The key is in your login Keychain as **DVSynq AI vault key**."),
    ("Windows user protection ties stored secrets to the original account.", "The Keychain ties stored secrets to this Mac account."),
    ("| **Windows light** | Windows system colors and accent |", "| **Light** | White, system colors and accent |"), ("Follows Windows light/dark mode live", "Follows macOS light/dark mode live"), ("| Windows dark | Windows 11 dark |", "| Dark | Dark, system colors |"),
    ("**Windows High Contrast** mode always wins: the whole UI switches to your system colours and the CLI to a matching high-contrast scheme.", "For stronger contrast choose the **High contrast** theme."),
    ("PuTTY/WinSCP paths", "the apps used for SSH and SFTP links"),
    ("With the PATH option selected, the installer adds `dvsynq` to PATH (it is `dvsynq.cmd` next to `DVSynq.exe`).", "Choose **File → Install the dvsynq command** once. It is placed in `/usr/local/bin`; macOS may ask for an administrator password. Install it again if you move the app."),
    ("Open a fresh Windows console after installing.", "Open a new Terminal window after installing."), ('".\\lab-backup.json"', '"./lab-backup.json"'),
    ("or `DVSynq.exe --data-dir D:\\DVSynqData`", "or `dvsynq --data-dir ~/DVSynqData`"), ("encrypted with Windows DPAPI. |", "encrypted with a key kept in the macOS Keychain. |"),
    ("`kb\\`", "`kb/`"), ("`documents\\`", "`documents/`"), ("`logs\\`", "`logs/`"), ("`agent\\`", "`agent/`"),
    ("## 20. Windows keyboard shortcuts", "## 20. Mac keyboard shortcuts"), ("[Windows keyboard shortcuts](#20-windows-keyboard-shortcuts)", "[Mac keyboard shortcuts](#20-mac-keyboard-shortcuts)"), ("(#20-windows-keyboard-shortcuts)", "(#20-mac-keyboard-shortcuts)"),
    ("In the desktop app, select **Edit → Pass Ctrl keys to shell** to restore terminal control sequences for shell editors. Browsers may reserve shortcuts such as Ctrl+W and Ctrl+T.",
     "⌘ is for DVSynq. ⌃ (Control) always goes to the shell, so ⌃C, ⌃R, ⌃W and ⌃A work as in Terminal. Option works as Meta; to type symbols with Option, turn off **Edit → Option key is Meta** in the DVSynq window."),
    ("Ctrl+C without a terminal selection sends an interrupt.", "⌃C sends an interrupt."), ("| F3, Shift+F3 |", "| ⌘G or F3, ⇧F3 |"),
    ("| Ctrl+comma | Settings |", "| Ctrl+comma | Settings |\n| ⌘K | Clear scrollback |\n| ⌃⌘F, ⌘H, ⌘Q | Full screen, hide, quit |"),
    ("| Alt+F, E, V, S, T, A, W, H | Open the File, Edit, View, Session, Tools, AI, Window, Help menu |\n", ""), ("| F1 | User guide |", "| ⌘? | User guide |"),
    ("the searchable list of Windows shortcuts", "the searchable list of shortcuts"),
    ("Check **Edit → Pass Ctrl keys to shell** and turn it off for Windows-style editing. Try the desktop window when a browser intercepts a shortcut.", "Function keys need **fn** on most Mac keyboards. Try the app window when a browser intercepts a shortcut."),
    ('| "native window unavailable" | Install the Microsoft Edge WebView2 Runtime, or start with `DVSynq.exe --browser`. |',
     '| "DVSynq cannot be opened" | System Settings → Privacy & Security → **Open Anyway**. |\n| No route to host on your own network | System Settings → Privacy & Security → **Local Network** → allow DVSynq, then reconnect. |\n| Saved passwords are asked for again | Unlock the login Keychain and choose **Always Allow** when asked. |\n| No window appears | Run `dvsynq --browser`, and read `~/Library/Application Support/DVSynq/logs/startup.log`. |\n| `kubectl` not found in a local tab | Set PATH in `~/.zprofile`, then restart DVSynq. |\n| RDP does not open | Install **Windows App** from the App Store. |'),
    ("| `dvsynq` not found in cmd | Re-run the installer with *Add the dvsynq command to PATH*, then open a new terminal. |", "| `dvsynq` not found in Terminal | Choose **File → Install the dvsynq command**, then open a new Terminal window. |"),
    ("| Check the install | `DVSynq.exe --smoke` (exit code 0 = OK) or `DVSynq.exe --selftest`. |", "| Check the install | `dvsynq --smoke` (exit code 0 = OK) or `dvsynq --selftest`. |"),
    ("Saved in the Windows-protected vault", "Saved in the vault, encrypted with the Keychain key"), ("nothing leaves the PC", "nothing leaves the Mac"),
    ("key file (OpenSSH/PEM · convert `.ppk` with PuTTYgen)", "key file (OpenSSH, PEM or [PuTTY `.ppk`](#use-a-putty-ppk-key))"),
    ("- **Connection** and **Data**: keepalive, automatic reconnect, Nagle, the auto-login user name, terminal type and environment variables.", CONNECTION),
    ("\n## 4. ", PPK + "\n## 4. "),
    ("protected with Windows DPAPI", "encrypted with a key kept in the macOS Keychain"), ("encrypted with Windows DPAPI", "encrypted with a key kept in the macOS Keychain"), ("with DPAPI", "with a key in the macOS Keychain"), ("Windows-protected", "Keychain-protected"),
    ("locate the Windows downloads", "locate the Mac downloads"), ("Run `dvsynq version` in a new console. Confirm 1.1.29.", f"Run `dvsynq version` in Terminal. Confirm {VER}."),
    ("Run `DVSynq.exe --smoke` from the application directory. Expect exit code 0.", "Run `dvsynq --smoke`. Expect exit code 0."), ("`DVSynq AI 1.1.29`", f"`DVSynq AI {VER}`"),
    (" · [Windows launch checks](https://github.com/dheer629/DVSynq/actions/workflows/gui.yml)", ""), ("actions/workflows/ci.yml", "actions/workflows/mac.yml"),
    ("in the Windows guide lab", "in the guide lab"), ("[Windows release]", "[Mac release]"), ("# DVSynq AI · Windows user guide", "# DVSynq AI · Mac user guide"),
    ("the folder stays on this PC", "the folder stays on this Mac"),
]:
    if a not in s:
        print("note: not in the Windows guide any more:", a[:90])
    s = s.replace(a, b)
s = re.sub(r"%APPDATA%\\DVSynq([\\\w<>.\-]*)", lambda m: "~/Library/Application Support/DVSynq" + m.group(1).replace("\\", "/"), s)
s = re.sub(r"Opening the [A-Z]{3} session", "Opening the CHARLIE session", s)
s = s.replace("dheer629/DVSynq", "dheer629/DVSyncmac").replace("```powershell", "```bash")
s = re.sub(r"^\*\*Version [\d.]+\*\*", f"**Version {VER}**", s, flags=re.M)
s = re.sub(r"DVSynq-User-Guide-[\d.]+\.(pdf|zip)", rf"DVSynq-Mac-User-Guide-{VER}.\1", s)
s = re.sub(r"^Select a chapter or a section\..*$", "Select a chapter or a section. Screenshots come from the Mac test run and use lab data. The [feature gallery](GALLERY.md) shows every scenario.", s, flags=re.M)
for a, b in KEYS:
    s = re.sub(a, b, s)
s = re.sub(r"\bthis PC\b", "this Mac", s)
s = s.replace("Shift+F3", "⇧F3").replace("Shift+F4", "⇧F4")

used, missing = {}, []
for m in sorted(set(re.findall(r"images/([^)\s]+)\.(?:jpg|png)", s))):
    key = next((k for k in FIG if m == k or (k.endswith("/") and m.startswith(k))), None)
    if not key:
        missing.append(f"{m}: not mapped")
        continue
    folder, part = FIG[key]
    part = part or m.rsplit("/", 1)[1]
    d = REP / folder if folder == "guide" else REP / folder / "screenshots"
    hits = sorted((f for f in d.glob("*.png") if part in f.name), key=lambda f: ("evidence" in f.name, len(f.name)))
    if not hits:
        missing.append(f"{m}: no {folder}/*{part}*")
        continue
    name = m.replace("/", "-").replace("1.1.", "f1").lstrip("-")
    name = re.sub(r"^(f1\d+|handbook)(-guide)?-", "", name)
    out = ROOT / "docs" / "images" / VER / "guide" / f"{name}.jpg"
    if name in used and used[name] != m:
        name = m.replace("/", "-").replace(".", "")
        out = out.with_name(f"{name}.jpg")
    used[name] = m
    out.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(hits[0]).convert("RGB")
    if im.width > 1400:
        im = im.resize((1400, round(im.height * 1400 / im.width)), Image.LANCZOS)
    im.save(out, quality=82, progressive=True)
    s = re.sub(rf"images/{re.escape(m)}\.(jpg|png)", f"images/{VER}/guide/{name}.jpg", s)
    print(f"{m:34} <- {folder}/{hits[0].name}" + (f"  ({len(hits)} matches)" if len(hits) > 1 else ""))
for num, cap in CAPTIONS.items():
    s, n = re.subn(rf"!\[[^\]]*\](\(images/[^)]*\)\n\n\*Figure {num} · ).*?\*( \[Full size\])", lambda m: f"![{cap}]{m[1]}{cap}*{m[2]}", s)
    if n != 1:
        missing.append(f"caption {num}: {n} matches")
left = [ln for ln in s.splitlines() if re.search(r"Ctrl|Alt\+|\.exe\b|DPAPI|%APPDATA|PowerShell|powershell|WinSCP path|registry|Explorer|C:\\|D:\\|\bWindows\b", ln)
        and not re.search(r"Windows App|Moving from Windows|Windows PC|Edit → Option", ln)]
(ROOT / "docs" / "USER_GUIDE.md").write_text(s, encoding="utf-8")
print(f"GUIDE: {len(used)} figures, {len(missing)} missing, {len(left)} lines with Windows wording")
for x in missing + left:
    print("  -", x[:220])
sys.exit(bool(missing))
