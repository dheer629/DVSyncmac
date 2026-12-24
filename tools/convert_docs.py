"""The Mac documentation from the guides of the Windows edition: Mac keys, folders, programs, and the parts that differ.

    python tools/convert_docs.py WINDOWS_CHECKOUT

Writes docs/*.md and CONTRIBUTING.md. A changed sentence in the Windows guides that no longer fits stops the script, so that
nothing about Windows slips through. Pictures come from tools/make_screenshots.py on a Mac."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(Path(__file__).resolve().parent)]
from mac_text import DATA, macify  # noqa: E402
from dvsynq import __version__ as VER  # noqa: E402

REL = "https://github.com/dheer629/DVSyncmac/releases/latest"
INSTALL = f"""## Install

You need macOS 14 or later. Download the file for your Mac from the [latest release]({REL}), together with `SHA256SUMS.txt`. **Apple menu → About This Mac** shows which chip you have.

| Your Mac | File |
|---|---|
| Apple silicon (M1 and later) | `DVSynq-{VER}-AppleSilicon.dmg` |
| Intel | `DVSynq-{VER}-Intel.dmg` |

1. Compare the hash of your download with its line in `SHA256SUMS.txt`:

   ```bash
   shasum -a 256 ~/Downloads/DVSynq-{VER}-AppleSilicon.dmg
   ```

2. Open the DMG and drag **DVSynq** to **Applications**.
3. Open DVSynq. macOS blocks it, because the build is not notarised by Apple. Go to **System Settings → Privacy & Security**, choose **Open Anyway** and confirm. This is asked once per version.

macOS can ask three more questions:

| Question | Why | Answer |
|---|---|---|
| Find devices on local networks | SSH to machines on your own network | Allow |
| Use the Keychain item "DVSynq AI" | Reads the key that protects saved passwords, usually after an update | Always Allow |
| Access Desktop, Documents or Downloads | Transfer reads or saves files there | Allow, if you use those folders |

**Check the installation:** run `/Applications/DVSynq.app/Contents/MacOS/DVSynq --smoke` in Terminal. Exit code 0 means that all checks passed.

### Upgrade

Quit DVSynq, open the new DMG and replace the app in Applications. Sessions, credentials and settings are kept.

### Move from Windows

On the Windows computer choose **File → Export configuration**, include passwords if you want them, and set a passphrase. On the Mac choose **File → Import sessions** and select that file."""

DEPLOY_SIGN = """## Sign and notarise a build

You need a Mac with the Xcode command-line tools, an Apple Developer ID certificate in your keychain, and an app-specific password.

```bash
CODESIGN_IDENTITY="Developer ID Application: Example Ltd (TEAMID1234)" \\
NOTARY_APPLE_ID="builds@example.com" NOTARY_TEAM_ID="TEAMID1234" NOTARY_PASSWORD="app-specific-password" \\
PYTHON=.venv/bin/python bash tools/build_mac.sh
```

The script builds the app for this Mac's chip, signs and notarises it, and writes the DMG with its checksum to `dist/`. Build on an Apple silicon Mac and on an Intel Mac to serve both. Never commit a certificate or password to the repository.

Install the signed DMG on a clean Mac and as an upgrade before you distribute it, and keep the previous one for a rollback."""

# file -> [(text or regex of the Windows guide, Mac text)]; every entry must match
EDITS = {
    "getting-started.md": [
        (r"(?s)## Install\n.*?\n## Open your first terminal", INSTALL.replace("\\", r"\\") + "\n\n## Open your first terminal"),
        (r"Every feature\. Press \*\*Alt\*\*.*?for Session\.", "Every feature. The menu bar at the top of the screen has the most used ones."),
    ],
    "command-line.md": [
        (r"Setup can add `dvsynq` to your PATH\. Open a new console after installing\.", "Choose **File → Install the dvsynq command** once. macOS may ask for an administrator password. Then use it in Terminal."),
        (r"D:\\backup\\", "~/backup/"),
    ],
    "files-and-settings.md": [
        (r"--data-dir D:\\DVSynqData", "--data-dir ~/DVSynqData"),
        (r"`(\w+)\\`", r"`\1/`"),
        (r"DPAPI ties secrets to your Windows account\. Copying", "The key that protects secrets is in the login Keychain of this Mac. Copying"),
        (r"an Edge or Chrome window", "a Chrome or Safari window"),
    ],
    "keyboard-shortcuts.md": [
        (r"\| ⌘W, ⌘F4 \|", "| ⌘W |"), (r"\(also ⌘PgDn, ⌘PgUp\)", "(also ⇧⌘], ⇧⌘[)"),
        (r"\| ⌘1 to ⌘8, ⌘9 \| Tab by number, last tab \|\n\| ⌘1 to ⌘9 \| Tab by number \|", "| ⌘1 to ⌘8, ⌘9 | Tab by number, last tab |"),
        (r"\| F3, ⇧F3 \| Next, previous match \|", "| ⌘G, ⇧F3 | Next, previous match |"),
        (r"\| ⌘C \| Copy the selection, or interrupt when nothing is selected \|\n\| ⌘V \| Paste \|\n\| ⌘C, ⌘V \| Copy, paste \|", "| ⌘C, ⌘V | Copy, paste |\n| ⌃C | Interrupts the running command, as in Terminal |\n| ⌘K | Clear scrollback |"),
        (r"\| ⌥F, E, V, S, T, A, W, H \| Open a menu \|\n", ""), (r"⌘plus, ⌘minus", "⌘+, ⌘−"), (r"⌘comma", "⌘,"),
        (r"\| F1 \| Help\..*?\|\n", "| ⇧⌘/ | Help |\n| ⌃⌘F, ⌘H, ⌘Q | Full screen, hide, quit |\n"),
        (r"If a terminal program needs a Ctrl key.*", "**⌃ always goes to the shell**, so ⌃R, ⌃W and ⌃A work as in Terminal. **Edit → Option key is Meta** decides whether ⌥ moves by word or types special characters."),
    ],
    "deployment.md": [
        (r"- Setup installs for one user and needs no administrator rights\.\n- DVSynq needs the Microsoft Edge WebView2 Runtime\.",
         "- Release builds are not notarised by Apple either, so macOS asks the user to confirm the first start.\n- DVSynq needs macOS 14 or later. It uses the web view that is part of macOS."),
        (r"Use a separate Windows account", "Use a separate macOS account"),
        (r"\.\\\.venv\\Scripts\\Activate\.ps1", "source .venv/bin/activate"),
        (r"python -m venv", "python3.12 -m venv"),
        (r"New-Item -ItemType Directory -Path C:\\DVSynq-validation\n\$env:DVSYNQ_HOME = 'C:\\DVSynq-validation\\profile'", "mkdir -p ~/DVSynq-validation\nexport DVSYNQ_HOME=~/DVSynq-validation/profile"),
        (r"C:\\DVSynq-validation\\", "~/DVSynq-validation/"),
        (r"(?s)## Sign a build\n.*", DEPLOY_SIGN.replace("\\", r"\\") + "\n"),
    ],
    "personalize.md": [(r"mode of Windows", "mode of macOS"), (r"in the Windows light theme", "in the light theme"),
                       (r"If Windows uses a high-contrast mode, DVSynq follows it\.", "The high-contrast theme uses black and white with strong borders.")],
    "sessions.md": [
        (r"`serial://COM3@115200`", "`serial:///dev/cu.usbserial-1420@115200`"),
        (r"Saved sessions from this Mac or a `\.reg` file", "A `.reg` file exported on the Windows computer"),
        (r"\| Page \| Settings \|\n\|---\|---\|\n", "| Page | Settings |\n|---|---|\n"),
        (r"\| \*\*Connection, Data\*\* \| Keepalive, automatic reconnect,", "| **Connection, Data** | Keepalive (empty uses the value in Settings, 0 turns it off), automatic reconnect,"),
        (r"\*\*⌃C\*\* cancels|\*\*⌘C\*\* cancels", "**⌃C** cancels"),
    ],
    "file-transfer.md": [(r"\| Use Finder \| Drop files from Finder on either side, or drag a remote file out \|", "| Use Finder | Drop files from Finder on either side |"),
                         (r"Press \*\*⇧⌘S\*\* to open Transfer\. Your Mac", "Press **⇧⌘S** to open Transfer. Your Mac")],
    "testing.md": [
        (r"Unit tests run on Windows and Linux:", "Unit tests run on macOS and Linux:"),
        (r"\| `run_e2e` \|", "| `putty_settings_sweep` | Every PuTTY setting, against real servers, proxies and a serial line |\n| `tools_sweep` | Text and network tools compared with the system's own tools, and global settings |\n"
         "| `tests/mac/native_e2e.py` | The real app window, with real key presses, the Keychain, Finder and the pasteboard |\n| `tests/mac/app_e2e.sh` | The installed app from the DMG |\n| `run_e2e` |"),
        (r"(?s)The scenario suites need a Linux machine.*?```\n", "The scenario suites create accounts and start SSH servers. Run them only on a Mac you can erase. GitHub Actions does this on Apple silicon and on Intel:\n\n```bash\n"
         "sudo CI=1 bash tests/mac/setup_host.sh                 # test accounts and SSH servers\nbash tests/mac/run_suites.sh /tmp/results               # everything\nbash tests/mac/run_suites.sh /tmp/results chat_sweep    # one suite\n```\n"),
        (r"GitHub Actions runs all suites for every push, with a real Kubernetes cluster, and attaches the results to the release\.",
         "GitHub Actions runs all suites for every push on both kinds of Mac, on Intel with a real Kubernetes cluster. A release is published only when all of them pass."),
    ],
    "troubleshooting.md": [
        (r"\| Nothing appears \|.*?\|\n", f"| macOS says it cannot check the app | Open **System Settings → Privacy & Security** and choose **Open Anyway** |\n| Nothing appears | Run `/Applications/DVSynq.app/Contents/MacOS/DVSynq` in Terminal. It shows every message. The log is `{DATA}/logs/startup.log`. |\n"),
        (r"\| \"Native window unavailable\" \|.*?\|\n", "| \"Native window unavailable\" | Run `dvsynq --browser` to use a browser window |\n"),
        (r"\| `dvsynq` is not found \|.*?\|\n", "| `dvsynq` is not found | Choose **File → Install the dvsynq command** |\n| macOS asks about the Keychain | Choose **Always Allow**. DVSynq keeps the key for saved passwords there. |\n"),
        (r"\| Timeout \|", "| \"No route to host\" on your own network | Allow DVSynq in **System Settings → Privacy & Security → Local Network** |\n| Timeout |"),
        (r"\| Ctrl keys do not reach vim or nano \|.*?\|\n", "| `kubectl` or `helm` is not found in a local tab | Set PATH in `~/.zprofile` and restart DVSynq |\n"),
        (r"Start an X server such as VcXsrv, and turn on X11 in the session", "Install and start [XQuartz](https://www.xquartz.org), and turn on X11 in the session"),
    ],
    "README.md": [(r"\| \[Deployment\]\(deployment\.md\) \| Qualifying, signing and rolling out a build \|", "| [Deployment](deployment.md) | Qualifying, signing, notarising and rolling out a build |")],
    "knowledge-and-documents.md": [(r"as text for Notepad\+\+, PDF", "as plain text, PDF"), (r"or as a `\.sh` or `\.ps1` script", "or as a `.sh` or `.ps1` script")],
    "terminal.md": [
        (r"\*\*⌘C\*\* copies a selection, or interrupts the running command when nothing is selected\. \*\*Edit → Pass Ctrl keys to shell\*\*.*",
         "**⌘C** copies and **⌘V** pastes. **⌃C** interrupts the running command: ⌃ keys always go to the shell."),
        (r"\*\*⌘plus\*\*, \*\*⌘minus\*\* or \*\*⌘mouse wheel\*\*", "**⌘+**, **⌘−** or **⌘** with the mouse wheel"),
    ],
    "brain.md": [(r"Press \*\*⌘C\*\* there", "Press **⌃C** there")],
    "kubernetes-and-monitoring.md": [(r"or \*\*⌘C\*\* to discard it", "or **⌃C** to discard it")],
}
ALLOWED = re.compile(r"Windows computer|Move from Windows|Windows-1252|SuperPuTTY|PuTTY|WinSCP|`\.ps1`|MobaXterm")
BAD = re.compile(r"Ctrl|\bAlt\+|Windows|\bPC\b|powershell|\.exe\b|%[A-Z]{4,}%|[CD]:\\|DPAPI|WebView2|Notepad|Pageant|VcXsrv|DVSynq/releases|Start menu|\bSetup\b")


def convert(name: str, s: str) -> str:
    s = macify(s).replace("github.com/dheer629/DVSynq/", "github.com/dheer629/DVSyncmac/").replace("releases/DVSynq-User-Guide-", "releases/DVSynq-Mac-User-Guide-")
    s = re.sub(r"DVSynq-Mac-User-Guide-[\d.]+\.pdf", f"DVSynq-Mac-User-Guide-{VER}.pdf", s)
    for a, b in EDITS.get(name, []):
        s, n = re.subn(a, b, s)
        if not n:
            raise SystemExit(f"{name}: the Windows guide changed, nothing matches {a[:80]!r}")
    return s


def main() -> int:
    src, left = Path(sys.argv[1]) / "docs", []
    for f in sorted(src.glob("*.md")):
        t = convert(f.name, f.read_text("utf-8"))
        (ROOT / "docs" / f.name).write_text(t, "utf-8")
        left += [f"{f.name}:{i}: {ln[:200]}" for i, ln in enumerate(t.splitlines(), 1) if BAD.search(ALLOWED.sub("", ln))]
    print("\n".join(left) or "no Windows wording left")
    return bool(left)


if __name__ == "__main__":
    raise SystemExit(main())
