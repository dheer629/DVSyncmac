"""Mac wording for text written for the Windows edition: keys, folders, programs. Used by tools/convert_docs.py and the built-in help."""
from __future__ import annotations

import re

DATA = "~/Library/Application Support/DVSynq"
RULES = [
    # keys: Command for the app, Control stays with the shell
    (r"\b(send|Send|types?|press) Ctrl\+C\b", r"\1 ⌃C"), (r"`Ctrl\+C`", "`⌃C`"),
    (r"Ctrl\+Shift\+Tab", "⌃⇧Tab"), (r"Ctrl\+Tab", "⌃Tab"), (r"Ctrl\+F1\b", "⌥⌘T"), (r"Ctrl\+Shift\+([CV])\b", r"⌘\1"),
    (r"Ctrl\+H\b", "⌥⌘F"), (r"Ctrl\+G\b", "⌘L"), (r"Alt\+1\.\.Alt\+9", "⌘1..⌘9"), (r"Alt\+(\d)", r"⌘\1"), (r"Alt\+([A-Z])\b", r"⌥\1"),
    (r"(?<!⇧)\bShift\+F3\b", "⇧F3"), (r"\bShift\+(F\d+)", r"⇧\1"), (r"Ctrl\+Shift\+", "⇧⌘"), (r"Ctrl\+", "⌘"), (r"Ctrl/Shift", "⌘/⇧"), (r"\bShift\+(?=Enter|click)", "⇧"),
    # folders
    (r"%APPDATA%\\DVSynq\\([\w.\\]+)", lambda m: f"{DATA}/" + m[1].replace("\\", "/")), (r"%APPDATA%\\DVSynq", DATA),
    (r"%APPDATA%\\VanDyke\\Config\\Sessions", "~/Library/Application Support/VanDyke/SecureCRT/Config/Sessions"),
    (r"C:\\Temp\\", "~/Downloads/"),
    # programs and the system
    (r"Encrypted with Windows DPAPI for your Windows account", "Encrypted (AES-256) with a key in your macOS login Keychain"),
    (r"encrypted with Windows DPAPI for your Windows (account|user)", "encrypted (AES-256) with a key in your macOS login Keychain"),
    (r"encrypted with Windows DPAPI", "encrypted with a key in your macOS login Keychain"),
    (r"agent/Pageant", "agent"), (r"Windows Explorer|\bExplorer\b", "Finder"),
    (r"open it in PuTTY or WinSCP", "open it in Terminal or an SFTP app"), (r"Open in PuTTY/WinSCP", "Open in Terminal / SFTP app"),
    (r"[Ww]indows Downloads folder", "Downloads folder"), (r"\bterminal for Windows\b", "terminal for macOS"),
    (r"\bDVSynq\.exe\b", "dvsynq"), (r"```powershell", "```bash"),
    (r"\ba test PC\b", "a test Mac"), (r"\b[Aa]nother PC\b", lambda m: m[0][:-2] + "Mac"), (r"\bthe other PC\b", "the other Mac"),
    (r"-(own|another)-pc\b", r"-\1-mac"), (r"\bPC's\b", "Mac's"), (r"\b(THIS|This|this|own|Your|your|same|the|a clean) PC\b", r"\1 Mac"),
]


def macify(s: str) -> str:
    for a, b in RULES:
        s = re.sub(a, b, s)
    return s
