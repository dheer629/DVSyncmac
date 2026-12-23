"""Build docs/GALLERY.md from end-to-end results: every scenario's screenshots with its title and what was checked.

    python tools/make_gallery.py RESULTS_DIR VERSION [--docs-captures DIR]

RESULTS_DIR holds one folder per suite (ui, features, ai, tunnels, rag, npp_ocr, dvsynq), each with ui_results.json and
screenshots/. Images are written as JPEG to docs/images/<VERSION>/<suite>/.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SUITES = [
    ("native", "Native Mac window", "The app's own window, used through real key presses. Results are checked outside the app: files on the host, "
     "the pasteboard, the Keychain and HTTP answers through a tunnel."),
    ("ui", "Workspace, sessions and terminals",
     "Sessions and import, terminal views, MultiExec, command bar, snippets, search, logging, SFTP, tunnels, network tools, "
     "scripts, layouts, knowledge base, MOP, AI attachments, settings, themes and accessibility."),
    ("features", "Formatting, Page view, spelling and safe commands",
     "Format bar, Page view, Brain spelling, terminal switcher, Find and Replace, recipients, MultiExec groups, "
     "AI command review, connection pinning, Safe diagnosis, keyboard guide and AI settings."),
    ("tunnels", "PuTTY / SuperPuTTY import and tunnels",
     "Importing PuTTY and SuperPuTTY sessions, -L / -D / -R forwards carrying real traffic, PuTTY-style Change Settings, "
     "Check tunnels and Tunnel Doctor."),
    ("putty", "Every PuTTY setting", "Terminal, Window, Selection, Connection, SSH, Telnet, Raw and Serial settings, each checked on a real server, a "
     "real proxy or a serial line, and the import of all of them from PuTTY."),
    ("tools", "Settings, text tools, network tools and menus", "Global settings, all text operations compared with the system's own tools, filter, compare, "
     "regular expressions, network tools, history, scripts, and every entry of every menu."),
    ("ai", "DVSynq Brain (AI helpers)",
     "16 providers, helpers in the terminal, filter and compare panels, approval modes, attachments, privacy masking, "
     "and the agent driving the window. Answers come from a local protocol server; no cloud model was used on the Mac."),
    ("dvsynq", "DVSynq modules: Connect, Transfer, Kube, Pulse, Memory, Flow, Insight, Vault and the command line",
     "Captured on the Intel Mac, where the Kube pictures show a real Kubernetes 1.37 cluster (kind)."),
    ("rag", "Local document search", "PDF, Word, Excel, PowerPoint, Markdown and logs, with citations."),
    ("npp_ocr", "Notepad++-style tools and text from images", "Files, filters, regular expressions and OCR."),
]


def gh_anchor(title: str) -> str:
    """GitHub's heading anchor: lower case, drop punctuation except - and _, each space becomes -."""
    import re
    return re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")


NATIVE_EXTRA = {"M01": ["desktop-menu-bar"], "M11": ["save-output"], "M15": ["theme-light", "theme-dark", "theme-brand"], "M16": ["native-prompt"],
                "M17": ["dialog-settings", "dialog-vault", "dialog-network-tools", "dialog-about"], "M19": ["ai-approval"]}


def jpeg(src: Path, dst: Path, width: int = 1280) -> None:
    im = Image.open(src).convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    dst.parent.mkdir(parents=True, exist_ok=True)
    im.save(dst, quality=78, optimize=True, progressive=True)


def build(results: Path, version: str, extras: Path | None) -> None:
    img_root = ROOT / "docs" / "images" / version
    lines = [f"# DVSynq AI {version} · feature gallery", "",
             "[User guide](USER_GUIDE.md) · [Project overview](../README.md) · [Guide figure index](SCREENSHOTS.md) · "
             f"[Test results](validation/{version}/README.md)", "",
             "Every picture was captured on a Mac (Apple silicon, macOS 15) during an end-to-end run against real macOS OpenSSH "
             "servers. The first two sections show the native window and the installed app. The other suites run the same app in "
             "WebKit with Mac keys. Click a picture for full size.", ""]
    toc, total_steps, total_checks, total_imgs = [], 0, 0, 0
    body: list[str] = []
    if extras and (extras / "captures.json").exists():
        caps = json.loads((extras / "captures.json").read_text(encoding="utf-8"))["shots"]
        toc.append("- [Session tree, Change Settings and views](#" + gh_anchor("Session tree, Change Settings and views") + ")")
        body += ["## Session tree, Change Settings and views", ""]
        for c in caps:
            rel = f"images/{version}/guide/{Path(c['file']).stem}.jpg"
            jpeg(extras / c["file"], ROOT / "docs" / rel)
            total_imgs += 1
            body += [f"**{c['caption']}**", "", f"[![{c['caption']}]({rel})]({rel})", ""]
    app = results / "app" / "screenshots"
    if app.is_dir():
        toc.append("- [Installed app](#installed-app)")
        body += ["## Installed app", "", "DVSynq.app installed from the DMG and started from Finder.", ""]
        for f in sorted(app.glob("*.png")):
            rel, alt = f"images/{version}/app/{f.stem}.jpg", f.stem[7:].replace("-", " ").capitalize().replace("Dmg", "The DMG").replace("Ssh", "SSH")
            jpeg(f, ROOT / "docs" / rel)
            total_imgs += 1
            body += [f"**{alt}**", "", f"[![{alt}]({rel})]({rel})", ""]
    for key, title, about in SUITES:
        res_file = next((f for f in (results / key / "ui_results.json", results / key / "results.json") if f.exists()), results / key / "none")
        if not res_file.exists():
            continue
        data = json.loads(res_file.read_text(encoding="utf-8"))
        steps = data["steps"]
        n_checks = sum(len(s["checks"]) for s in steps)
        passed = all(s["status"] == "PASS" for s in steps)
        total_steps += len(steps)
        total_checks += n_checks
        anchor = gh_anchor(title)
        toc.append(f"- [{title}](#{anchor}) · {len(steps)} scenarios, {n_checks} checks")
        body += [f"## {title}", ""]
        if about:
            body += [about, ""]
        body += [f"{len(steps)} scenarios · {n_checks} checks · {'all passed' if passed else 'see the test results'}", ""]
        shots = results / key / "screenshots"
        for s in steps:
            files = []
            if s.get("shot") and (shots / s["shot"]).exists():
                files.append(shots / s["shot"])
            files += sorted(f for f in shots.glob(f"{s['id']}[a-z]_*.png"))
            if key == "native":
                files += [shots / f"{n}.png" for n in NATIVE_EXTRA.get(s["id"], ()) if (shots / f"{n}.png").exists()]
            body += [f"### {s['id']} · {s['title']}", ""]
            names = [c["name"] for c in s["checks"]]
            if names:
                body.append(f"Checked ({len(names)}): " + "; ".join(names[:6]) + ("; …" if len(names) > 6 else "") + ".")
                body.append("")
            for f in files:
                rel = f"images/{version}/{key}/{f.stem[:60]}.jpg"
                jpeg(f, ROOT / "docs" / rel)
                total_imgs += 1
                alt = s["title"].replace("[", "(").replace("]", ")")
                body += [f"[![{alt}]({rel})]({rel})", ""]
    lines += [f"**{total_steps} scenarios, {total_checks} checks and {total_imgs} screenshots.**", "", "## Contents", "", *toc, "", *body]
    (ROOT / "docs" / "GALLERY.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    print(f"GALLERY: {total_steps} scenarios, {total_checks} checks, {total_imgs} images -> docs/GALLERY.md, {img_root}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("results")
    ap.add_argument("version")
    ap.add_argument("--docs-captures")
    a = ap.parse_args()
    build(Path(a.results), a.version, Path(a.docs_captures) if a.docs_captures else None)
