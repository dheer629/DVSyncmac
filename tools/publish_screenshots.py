"""Copy the screenshots and results of a Mac test run into docs/.

    python tools/publish_screenshots.py <AppleSilicon report folder> [<Intel report folder>]

A report folder holds native/, app/ and one folder per suite (ui, features, ai, tunnels, rag, npp_ocr, putty, tools, matrix, dvsynq, real_model).
"""
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IMG = ROOT / "docs" / "images" / "mac"
SHOTS = [  # (file in the report, name in docs, caption)
    ("app/screenshots/app-01-dmg.png", "dmg", "The DMG: drag DVSynq to Applications"),
    ("app/screenshots/app-02-first-start.png", "first-start", "First start from Finder, with the macOS menu bar and Dock"),
    ("app/screenshots/app-03-ssh-session.png", "installed-ssh", "SSH session in the installed app"),
    ("app/screenshots/app-05-quit-confirm.png", "quit", "Command+Q asks before closing sessions"),
    ("native/screenshots/M02-import-superputty-sessions.png", "import", "Sessions and folders imported from SuperPuTTY"),
    ("native/screenshots/M03-ssh-login-typed-on-the-keyboard.png", "ssh-login", "Password typed in the terminal, then commands on the host"),
    ("native/screenshots/M04-copy-paste-and-control-keys.png", "copy-paste", "Command+C and Command+V with Unicode, Control+C to the shell"),
    ("native/screenshots/M05-find-in-a-real-macos-log.png", "find", "Find in a macOS install log"),
    ("native/screenshots/M06-shortcuts.png", "shortcuts", "Shortcut list with Mac keys"),
    ("native/screenshots/M07-local-shell-on-this-mac.png", "local-shell", "Local shell with Homebrew on PATH"),
    ("native/screenshots/M08-four-sites-grid.png", "four-sites-grid", "Four sites in a grid, logged in with saved passwords"),
    ("native/screenshots/M09-multi-run-on-four-hosts.png", "multi-run", "One command on four hosts; the different result is marked"),
    ("native/screenshots/M10-transfer.png", "transfer", "Transfer: this Mac above, the remote host below"),
    ("native/screenshots/save-output.png", "save-output", "Saved output, with Show in Finder"),
    ("native/screenshots/M12-tunnels.png", "tunnels", "Local and SOCKS tunnels carrying traffic"),
    ("native/screenshots/M13-pulse.png", "pulse", "Pulse reading load, memory, disk and uptime from Mac hosts"),
    ("native/screenshots/ai-approval.png", "ai-approval", "The AI's command waits for approval (local test model)"),
    ("native/screenshots/M19-ai-brain.png", "ai-answer", "After approval the command runs in the terminal and the answer uses it"),
    ("native/screenshots/theme-light.png", "theme-light", "Light theme"),
    ("native/screenshots/theme-dark.png", "theme-dark", "Dark theme"),
    ("native/screenshots/native-prompt.png", "native-prompt", "Text prompts are native dialogs"),
    ("native/screenshots/dialog-settings.png", "settings", "Settings"),
    ("native/screenshots/dialog-vault.png", "vault", "Credential vault"),
    ("native/screenshots/dialog-network-tools.png", "network-tools", "Network tools"),
    ("native/screenshots/dialog-about.png", "about", "About"),
]


SUITES = [("ui", "Workspace, sessions and terminals"), ("features", "Formatting, Page view, spelling, safe commands"),
          ("ai", "DVSynq Brain (local test model)"), ("tunnels", "PuTTY import and tunnels"), ("rag", "Local document search, MOPs and cheat sheets"),
          ("npp_ocr", "Notepad++ files and OCR"), ("putty", "Every PuTTY setting, against real servers"),
          ("tools", "Settings, text and network tools, every menu entry"), ("matrix", "Port forwarding matrix"), ("dvsynq", "Connect, Transfer, Kube, Pulse, Memory, Vault, command line")]


def suite(folder: Path, key: str) -> dict | None:
    f = folder / key / "ui_results.json"
    return json.loads(f.read_text()) if f.exists() else None


def score(d: dict | None) -> str:
    if not d:
        return "not run"
    ok = sum(s["status"] == "PASS" for s in d["steps"])
    return f"{ok}/{len(d['steps'])} scenarios, {sum(len(s['checks']) for s in d['steps'])} checks"


def report(folder: Path) -> tuple[dict, list[str]]:
    return (json.loads((folder / "native" / "results.json").read_text()),
            [x for x in (folder / "app" / "results.txt").read_text().splitlines() if x[:4] in ("ok  ", "FAIL")])


def main(folders: list[Path]) -> None:
    runs = [report(f) for f in folders]
    v = runs[0][0]["version"]
    IMG.mkdir(parents=True, exist_ok=True)
    md = ["# Screenshots", "", f"The real app on macOS 15 (Apple silicon), taken by the [automated test run](validation/{v}/README.md) with lab accounts. "
          "The [feature gallery](GALLERY.md) shows every scenario.", ""]
    for src, name, cap in SHOTS:
        shutil.copyfile(folders[0] / src, IMG / f"{name}.png")
        md += [f"## {cap}", "", f"![{cap}](images/mac/{name}.png)", ""]
    (ROOT / "docs" / "SCREENSHOTS.md").write_text("\n".join(md), encoding="utf-8")

    names = {"arm64": "Apple silicon", "x86_64": "Intel"}
    kube = [bool(suite(f, "dvsynq")) and "stand-in" not in str(suite(f, "dvsynq").get("kube", "stand-in")) for f in folders]
    live = [next(iter((f / "real_model").glob("*results.json")), None) for f in folders]
    out = [f"# Mac test report: DVSynq AI {v}", "",
           "Run on GitHub's macOS machines by [mac.yml](../../../.github/workflows/mac.yml), against real macOS OpenSSH servers. In the native window key "
           "presses go through macOS, and results are checked outside the app: files on the host, the pasteboard, the Keychain and HTTP answers through a "
           "tunnel. The ten suites drive the same app in WebKit, the Mac web engine, with Mac keys. Pictures are in the [feature gallery](../../GALLERY.md).", "",
           "| | " + " | ".join(names[r["arch"]] for r, _ in runs) + " |", "|---|" + "---|" * len(runs),
           "| macOS | " + " | ".join(r["macos"] for r, _ in runs) + " |",
           "| Native window | " + " | ".join(f"{sum(s['status'] == 'PASS' for s in r['steps'])}/{len(r['steps'])} steps, {r['checks']} checks" for r, _ in runs) + " |",
           "| Installed app from the DMG | " + " | ".join(f"{sum(x.startswith('ok') for x in a)}/{len(a)} checks" for _, a in runs) + " |"]
    out += [f"| {t} | " + " | ".join(score(suite(f, k)) for f in folders) + " |" for k, t in SUITES]
    out += ["| Kubernetes used by the Kube scenarios | " + " | ".join("real kind cluster" if k else "stand-in `kubectl`" for k in kube) + " |", "", "## Not covered", ""]
    if not any(kube):
        out.append("- A real Kubernetes cluster on a Mac. The test Macs could not start one.")
    if not any(live):
        out.append("- A live cloud AI model on the Mac. The AI scenarios use a local server that speaks the same protocol.")
    out += ["- RDP and VNC, a physical serial port (a virtual serial line was used), and Macs running macOS 14.", "", "## Native window", "", "| Step | Checks |", "|---|---|"]

    def rows(steps):
        return [f"| {s['id']} {s['title'].replace('|', '/')} | " + "<br>".join(("✓ " if c["ok"] else "✗ ") + c["name"].replace("|", "/") for c in s["checks"]) + " |" for s in steps]
    out += rows(runs[0][0]["steps"]) + ["", "## Installed app", ""] + [f"- {'✓' if x.startswith('ok') else '✗'} {x[6:]}" for x in runs[0][1]]
    for k, t in SUITES:
        d = suite(folders[0], k)
        if d:
            out += ["", f"## {t}", "", "| Scenario | Checks |", "|---|---|"] + rows(d["steps"])
    d = ROOT / "docs" / "validation" / v
    d.mkdir(parents=True, exist_ok=True)
    (d / "README.md").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main([Path(x) for x in sys.argv[1:]])
