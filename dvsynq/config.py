"""Persistent state: settings, session tree, layouts, snippets, secrets.

Everything lives in one data directory:
  Windows : %APPDATA%\\DVSynq
  macOS   : ~/Library/Application Support/DVSynq
  other   : ~/.config/dvsynq
Override with env DVSYNQ_HOME. A DheerTerm data folder (%APPDATA%\\DheerTerm, ~/.config/dheerterm,
DHEERTERM_HOME) is copied over on first start, so sessions, vault, KB and history carry across.
Settings live in dvsynq.yaml (human-editable); command history in dvsynq.db (SQLite).
"""
from __future__ import annotations

import base64
import copy
import json
import os
import sys
import threading
import time
import uuid
from pathlib import Path
from typing import Any

IS_WINDOWS = sys.platform.startswith("win")

from .mac import IS_MAC  # noqa: E402
from . import mac  # noqa: E402


def _legacy_dir() -> Path | None:
    env = os.environ.get("DHEERTERM_HOME")
    if env:
        return Path(env)
    if IS_WINDOWS:
        return Path(os.environ.get("APPDATA", str(Path.home()))) / "DheerTerm"
    if IS_MAC:
        return next((d for d in mac.legacy_dirs() if d.is_dir()), None)
    return Path.home() / ".config" / "dheerterm"


def migrate_legacy(new: Path, old: Path | None) -> bool:
    """First start of DVSynq: copy the DheerTerm data folder (sessions, vault, KB, logs, conversations)."""
    if not old or old == new or not old.is_dir() or (new.exists() and any(new.iterdir())):
        return False
    import shutil
    shutil.copytree(old, new, dirs_exist_ok=True)
    (new / "MIGRATED_FROM.txt").write_text(f"Copied from {old} on {time.strftime('%Y-%m-%d %H:%M:%S')}\n", encoding="utf-8")
    return True


def data_dir() -> Path:
    env = os.environ.get("DVSYNQ_HOME")
    if env:
        p = Path(env)
    elif IS_WINDOWS:
        p = Path(os.environ.get("APPDATA", str(Path.home()))) / "DVSynq"
    elif IS_MAC:
        p = mac.data_dir()
    else:
        p = Path.home() / ".config" / "dvsynq"
    if not env:
        try:
            migrate_legacy(p, _legacy_dir())
        except Exception:
            pass
    p.mkdir(parents=True, exist_ok=True)
    for sub in ("logs", "downloads", "agent"):
        (p / sub).mkdir(exist_ok=True)
    return p


DEFAULT_SETTINGS: dict[str, Any] = {
    "theme": "dvsynq",        # dvsynq (brand: midnight black, electric cyan, neon violet) | system | windows-light | windows-dark | light | midnight | solarized-* | dracula | nord | high-contrast | matrix
    "term_theme": "auto",     # auto (match app) | white | one-half-light | campbell | putty | ...
    "font_family": mac.DEFAULT_FONT if IS_MAC else "Cascadia Mono, Consolas, 'DejaVu Sans Mono', monospace",
    "font_size": 14,
    "scrollback": 100000,     # lines kept per tab (Max button: 1,000,000)
    "cursor_blink": True,
    "copy_on_select": True,
    "right_click_paste": True,
    "default_protocol": "ssh",
    "default_username": "",
    "log_all_sessions": False,
    "keepalive_seconds": 30,
    "restore_last_layout": True,
    "confirm_close_tab": True,
    "putty_path": "",
    "winscp_path": "",
    "sftp_auto_open": False,          # plain terminal on connect - no file-transfer session in the background
    "show_latency": False,
    "start_minimal": True,            # every start: menus + quick connect + sessions + terminals only
    "settings_rev": 3,
    "tree_hosts": False,      # session tree shows host/IP on hover only (View -> Always show host/IP)
    "show_cmdbar": True,      # bottom command bar (View -> Command bar); Ctrl+Shift+B shows it for multi-tab
    "highlight_enabled": True,
    "log_timestamps": True,
    "multiexec": False,
    "tab_colors": "distinct",  # distinct (every tab its own colour) | folder (one colour per site folder) | off
    "highlight_rules": [
        {"pattern": r"\b(error|errors|fail(ed|ure)?|fatal|exception|panic|denied|refused|crashloopbackoff|oomkilled|evicted|imagepullbackoff|errimagepull|unhealthy|traceback)\b", "color": "1;31", "ignore_case": True, "enabled": True},
        {"pattern": r"\b(warn(ing)?|deprecated|timeout|timed out|retry(ing)?|backoff|pending|terminating|notready)\b", "color": "1;33", "ignore_case": True, "enabled": True},
        {"pattern": r"\b(success(ful)?|succeeded|ok|running|ready|completed|healthy|active)\b", "color": "32", "ignore_case": True, "enabled": True},
        {"pattern": r"\b(?:\d{1,3}\.){3}\d{1,3}(?::\d+)?\b", "color": "36", "ignore_case": False, "enabled": True},
    ],
    "ai": {
        "provider": "openrouter",
        "base_url": "",
        "model": "auto",          # auto = best live tool-capable model from the provider's catalogue (resolved on first use)
        "temperature": 0.2,
        "max_steps": 25,
        "mode": "ask",  # readonly | ask | auto
        "max_output_chars": 16000,
        "extra_dangerous_patterns": [],
        "extra_safe_prefixes": [],
    },
}

PROVIDER_DEFAULT_URLS = {
    "openrouter": "https://openrouter.ai/api/v1",
    "openai": "https://api.openai.com/v1",
    "groq": "https://api.groq.com/openai/v1",
    "deepseek": "https://api.deepseek.com/v1",
    "mistral": "https://api.mistral.ai/v1",
    "gemini": "https://generativelanguage.googleapis.com/v1beta/openai",
    "xai": "https://api.x.ai/v1",
    "together": "https://api.together.xyz/v1",
    "perplexity": "https://api.perplexity.ai",
    "fireworks": "https://api.fireworks.ai/inference/v1",
    "cerebras": "https://api.cerebras.ai/v1",
    "azure": "",  # https://<resource>.openai.azure.com/openai/v1  (api-key header)
    "ollama": "http://127.0.0.1:11434/v1",
    "lmstudio": "http://127.0.0.1:1234/v1",
    "anthropic": "https://api.anthropic.com/v1",
    "custom": "",
}

PROVIDERS = PROVIDER_DEFAULT_URLS

PROVIDER_ENV_KEYS = {
    "openrouter": "OPENROUTER_API_KEY",
    "openai": "OPENAI_API_KEY",
    "groq": "GROQ_API_KEY",
    "deepseek": "DEEPSEEK_API_KEY",
    "mistral": "MISTRAL_API_KEY",
    "gemini": "GEMINI_API_KEY",
    "anthropic": "ANTHROPIC_API_KEY",
    "xai": "XAI_API_KEY",
    "together": "TOGETHER_API_KEY",
    "perplexity": "PERPLEXITY_API_KEY",
    "fireworks": "FIREWORKS_API_KEY",
    "cerebras": "CEREBRAS_API_KEY",
    "azure": "AZURE_OPENAI_API_KEY",
}

# fast, capable, cheap tool-calling defaults per provider (same picks as video-ai); any model can be chosen
FAST_MODEL = {"openrouter": "auto", "openai": "gpt-4.1-mini", "anthropic": "claude-haiku-4-5",
              "gemini": "gemini-2.5-flash", "groq": "llama-3.3-70b-versatile", "cerebras": "llama-3.3-70b",
              "mistral": "mistral-small-latest", "deepseek": "deepseek-chat", "xai": "grok-3-mini",
              "together": "meta-llama/Llama-3.3-70B-Instruct-Turbo", "fireworks": "accounts/fireworks/models/llama-v3p3-70b-instruct",
              "perplexity": "sonar", "ollama": "qwen2.5:7b", "lmstudio": "local-model"}

SESSION_FIELDS: dict[str, Any] = {
    "id": "",
    "name": "",
    "folder": "",          # "Prod/ALPHA" style path, "" = root
    "protocol": "ssh",     # ssh | telnet | raw | serial | local | rdp | vnc
    "host": "",
    "port": 22,
    "username": "",
    "auth": "auto",        # auto | password | key | agent
    "key_file": "",
    "save_password": False,
    "jump_session": "",    # id or name of another ssh session used as bastion
    "jump": {},            # PuTTY "SSH proxy" naming a host: {"host", "port", "username"}
    "proxy": {},           # {"type": socks5|socks4|http|telnet|cmd, "host", "port", "username", "password", "command", "exclude", "localhost", "remote_dns"}
    "putty_rev": 0,        # 2 = gaps of older PuTTY imports (e.g. D1080) filled from the registry once
    "connect_first": "",   # id of the session that must be connected first (provides this one's proxy / tunnel)
    "putty_session": "",   # SuperPuTTY: name of the PuTTY saved session it loads (tunnels/key inherited on import)
    "identity": "",        # credential-vault identity id (overrides username/auth/key/password)
    "x11": False,
    "x11_display": "localhost:0",
    "agent_forward": False,
    "auto_reconnect": False,
    "highlight": True,
    "logon_actions": [],   # [{"expect": regex, "send": text, "timeout": 15}]  (SecureCRT style)
    "tunnels": [],         # [{"type": "L|R|D", "listen_host", "listen_port", "dest_host", "dest_port"}]
    "startup_commands": "",  # newline separated, sent after login
    "term_type": "xterm-256color",
    "encoding": "utf-8",
    "keepalive": 30,
    "log_session": False,
    "color": "",
    "notes": "",
    "env": {},
    # PuTTY-style per-session window / terminal settings ("" / 0 = use the global setting)
    "font_family": "",
    "font_size": 0,
    "cols": 0,             # fixed terminal size (PuTTY Window -> Columns/Rows); 0 = fit the pane
    "rows": 0,
    "scrollback": 0,
    "cursor_style": "",    # block | underline | bar
    "cursor_blink": "",    # "" global | "on" | "off"
    "term_theme": "",      # terminal colour scheme for this session
    "bell": "",            # "" global | none | visual | sound
    "backspace": "",       # "" = Control-? (DEL, PuTTY default) | "ctrl-h"
    "close_on_exit": "",   # "" = only on clean exit (PuTTY default) | always | never
    "window_title": "",    # tab title shown instead of the session name
    "compression": False,
    "tcp_nodelay": True,   # PuTTY Connection: disable Nagle's algorithm
    "convert_eol": False,  # PuTTY Terminal: implicit CR in every LF
    "no_bracketed_paste": False,   # PuTTY Features: disable bracketed paste mode
    "remote_title": False,         # PuTTY Features: let the server set the tab title (escape sequence)
    "confirm_close": "",   # PuTTY Behaviour: warn before closing ("" global | on | off)
    "right_click": "",     # PuTTY Selection: "" global | paste | menu
    "copy_on_select": "",  # "" global | on | off
    "local_echo": "",      # PuTTY Terminal: "" auto | on | off (telnet / raw)
    "local_accept_all": False,   # PuTTY Tunnels: local ports accept connections from other hosts
    "remote_accept_all": False,
    # serial
    "serial_port": "COM1",
    "baud": 115200,
    "data_bits": 8,
    "parity": "N",
    "stop_bits": 1,
    # local
    "shell": "",
}


CONFIG_NAME = "dvsynq.yaml"
DB_NAME = "dvsynq.db"


def _atomic_write(path: Path, data: Any) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, path)


def _deep_merge(base: dict, over: dict) -> dict:
    out = copy.deepcopy(base)
    for k, v in (over or {}).items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _deep_merge(out[k], v)
        else:
            out[k] = v
    return out


def default_snippets() -> list[dict]:
    out = [
        {"name": "Disk usage", "command": "df -h", "folder": "Linux", "pinned": True},
        {"name": "Top CPU procs", "command": "ps aux --sort=-%cpu | head -15", "folder": "Linux"},
        {"name": "Memory", "command": "free -h", "folder": "Linux"},
        {"name": "Listening ports", "command": "ss -ltnp", "folder": "Linux"},
        {"name": "Last errors in messages", "command": "grep -Ei 'error|fail' /var/log/messages | tail -50", "folder": "Linux"},
        {"name": "Journal for unit", "command": "journalctl -u {{unit:kubelet|rke2-server|rke2-agent|sshd|containerd}} --since '30 min ago' --no-pager | tail -100", "folder": "Linux"},
        {"name": "Unhealthy pods (all ns)", "command": "kubectl get pods -A | grep -vE 'Running|Completed'", "folder": "Kubernetes", "pinned": True},
        {"name": "Warning events (all ns)", "command": "kubectl get events -A --field-selector type=Warning --sort-by=.lastTimestamp | tail -40", "folder": "Kubernetes"},
        {"name": "Pod logs (builder)", "command": "kubectl --context {{context:alpha9-11-k8s2-oidc|alpha9-11-k8s1-oidc|charlie9-11-k8s1-oidc}} -n {{namespace:alpha9-prod-app-1152|alpha9-prod-app-1131|charlie9-prod-app-1131}} logs {{pod}} --all-containers --since={{since:15m|1h|6h|24h}} --timestamps | tail -300", "folder": "Kubernetes"},
        {"name": "Describe pod (builder)", "command": "kubectl --context {{context:alpha9-11-k8s2-oidc|alpha9-11-k8s1-oidc|charlie9-11-k8s1-oidc}} -n {{namespace:alpha9-prod-app-1152|alpha9-prod-app-1131|charlie9-prod-app-1131}} describe pod {{pod}}", "folder": "Kubernetes"},
        {"name": "Flux not ready", "command": "flux get all -A --status-selector ready=false", "folder": "Kubernetes"},
        {"name": "Helm failed releases", "command": "helm list -A --failed --pending", "folder": "Kubernetes"},
    ]
    for ctx, ns, site in (("alpha9-11-k8s2-oidc", "alpha9-prod-app-1152", "ALPHA k8s2"),
                          ("alpha9-11-k8s1-oidc", "alpha9-prod-app-1131", "ALPHA k8s1"),
                          ("charlie9-11-k8s1-oidc", "charlie9-prod-app-1131", "CHARLIE k8s1")):
        f = f"PROD/{site}"
        k = f"kubectl --context {ctx} -n {ns}"
        out += [
            {"name": f"{site} pods not running", "command": f"{k} get pods -o wide | grep -vE 'Running|Completed'", "folder": f},
            {"name": f"{site} top pods", "command": f"{k} top pods --containers | sort -k3 -h -r | head -30", "folder": f},
            {"name": f"{site} warning events", "command": f"{k} get events --field-selector type=Warning --sort-by=.lastTimestamp | tail -40", "folder": f},
            {"name": f"{site} restarts > 3", "command": f"{k} get pods --no-headers | awk '$4+0>3'", "folder": f},
            {"name": f"{site} fileserver6 usage", "command": f"{k} top pods --containers | grep -E '^app-fm-fileserver6-'", "folder": f},
            {"name": f"{site} genericdb pods", "command": f"{k} get pods | grep app-genericdb-genericdb", "folder": f},
            {"name": f"{site} sec-access-mgmt logins", "command": f"{k} logs -l app.kubernetes.io/name=app-sec-access-mgmt --all-containers --since=30m --timestamps | grep -Ei 'LOGIN|ERROR' | tail -100", "folder": f},
        ]
    for i, sn in enumerate(out):
        sn["id"] = f"s{i:03d}"
    return out


# ---------------------------------------------------------------- secrets
class SecretStore:
    """Passwords / API keys. DPAPI (current Windows user) on Windows, AES-256-GCM with a key held in the
    login Keychain on macOS, base64 elsewhere."""

    def __init__(self, path: Path):
        self.path = path
        self._lock = threading.Lock()
        self._data: dict[str, str] = {}
        if path.exists():
            try:
                self._data = json.loads(path.read_text(encoding="utf-8"))
            except Exception:
                self._data = {}
        if IS_MAC and any(str(v).startswith("b64:") for v in self._data.values()):
            try:                                        # secrets from a pre-Mac-edition data folder: encrypt them now
                self._data = {k: mac.protect_text(base64.b64decode(v[4:])) if str(v).startswith("b64:") else v
                              for k, v in self._data.items()}
                _atomic_write(self.path, self._data)
                os.chmod(self.path, 0o600)
            except Exception:
                pass

    @staticmethod
    def _protect(raw: bytes) -> str:
        if IS_MAC:
            return mac.protect_text(raw)                # no silent fallback to unencrypted storage
        if IS_WINDOWS:
            try:
                return "dpapi:" + base64.b64encode(_dpapi(raw, True)).decode()
            except Exception:
                pass
        return "b64:" + base64.b64encode(raw).decode()

    @staticmethod
    def _unprotect(s: str) -> bytes:
        kind, _, val = s.partition(":")
        blob = base64.b64decode(val)
        if kind == "dpapi":
            return _dpapi(blob, False)
        if kind == "keychain":
            return mac.unprotect(blob)
        return blob

    def get(self, key: str) -> str | None:
        with self._lock:
            v = self._data.get(key)
        if not v:
            return None
        try:
            return self._unprotect(v).decode("utf-8")
        except Exception:
            return None

    def set(self, key: str, value: str | None) -> None:
        with self._lock:
            if value:
                self._data[key] = self._protect(value.encode("utf-8"))
            else:
                self._data.pop(key, None)
            _atomic_write(self.path, self._data)
            if not IS_WINDOWS:
                try:
                    os.chmod(self.path, 0o600)
                except OSError:
                    pass

    def has(self, key: str) -> bool:
        with self._lock:
            return key in self._data


def _dpapi(data: bytes, encrypt: bool) -> bytes:
    import ctypes
    from ctypes import wintypes

    class BLOB(ctypes.Structure):
        _fields_ = [("cbData", wintypes.DWORD), ("pbData", ctypes.POINTER(ctypes.c_char))]

    buf = ctypes.create_string_buffer(data, len(data))
    blob_in = BLOB(len(data), ctypes.cast(buf, ctypes.POINTER(ctypes.c_char)))
    blob_out = BLOB()
    crypt32 = ctypes.windll.crypt32  # type: ignore[attr-defined]
    fn = crypt32.CryptProtectData if encrypt else crypt32.CryptUnprotectData
    ok = fn(ctypes.byref(blob_in), None, None, None, None, 0x01, ctypes.byref(blob_out))
    if not ok:
        raise OSError("DPAPI call failed")
    try:
        return ctypes.string_at(blob_out.pbData, blob_out.cbData)
    finally:
        ctypes.windll.kernel32.LocalFree(blob_out.pbData)  # type: ignore[attr-defined]


def normalize_ai_settings(ai: dict) -> None:
    """Retire unavailable profiles without switching to another hosted service."""
    profiles = ai.get("profiles")
    if isinstance(profiles, dict):
        ai["profiles"] = {p: v for p, v in profiles.items() if p in PROVIDERS}
    for key in list(ai):
        if key.endswith("_tools") and key not in DEFAULT_SETTINGS["ai"]:
            ai.pop(key)
    if "provider" in ai and ai["provider"] not in PROVIDERS:
        # An empty custom endpoint requires explicit configuration before chat.
        ai.update(provider="custom", model="auto", base_url="")


# ---------------------------------------------------------------- main store
class Store:
    def __init__(self, root: Path | None = None):
        self.root = Path(root) if root else data_dir()
        for sub in ("", "logs", "downloads", "agent", "documents", "scripts", "kb"):
            (self.root / sub).mkdir(parents=True, exist_ok=True)
        self._lock = threading.RLock()
        self.config_error = ""
        self.secrets = SecretStore(self.root / "secrets.json")
        self.settings = _deep_merge(DEFAULT_SETTINGS, self._load_settings())
        # Older dialogs carried OpenRouter slugs into a direct OpenAI connection.
        ai = self.settings["ai"]
        previous_ai = ai.copy()
        normalize_ai_settings(ai)
        if ai["provider"] == "openai" and (ai.get("base_url") or "").rstrip("/") == PROVIDER_DEFAULT_URLS["openrouter"]:
            ai["base_url"] = ""
        if (ai["provider"] == "openai" and not ai.get("base_url") and "/" in (ai.get("model") or "")
                and not ai["model"].startswith("ft:")):
            ai["model"] = FAST_MODEL["openai"]
        if not self.settings.get("brand") and self.settings.get("theme") == "midnight":
            self.settings["theme"] = "dvsynq"          # DheerTerm's default theme -> the DVSynq brand theme (once)
        if self.settings.get("brand") != "dvsynq" or previous_ai != ai:
            self.settings["brand"] = "dvsynq"
            self.save_settings()
        db = self._load("sessions.json", {"folders": [], "sessions": []})
        self.folders: list[str] = db.get("folders", [])
        self.sessions: list[dict] = [self._norm(s) for s in db.get("sessions", [])]
        self.layouts: dict[str, dict] = self._load("layouts.json", {})
        self.identities: list[dict] = self._load("identities.json", [])
        self.tunnels: list[dict] = self._load("tunnels.json", [])
        self.macros: dict[str, dict] = self._load("macros.json", {})
        self.snippets: list[dict] = self._load("snippets.json", default_snippets())

    # ------------- io
    def _load(self, name: str, default: Any) -> Any:
        p = self.root / name
        if p.exists():
            try:
                return json.loads(p.read_text(encoding="utf-8"))
            except Exception:
                bak = p.with_suffix(".corrupt-%d" % int(time.time()))
                p.replace(bak)
        return copy.deepcopy(default)

    def _load_settings(self) -> dict:
        """dvsynq.yaml (canonical, editable); a DheerTerm settings.json is read once and converted."""
        y = self.root / CONFIG_NAME
        if y.exists():
            try:
                import yaml
                d = yaml.safe_load(y.read_text(encoding="utf-8")) or {}
                if isinstance(d, dict):
                    if int(d.get("settings_rev") or 0) < 2:   # 1.1.6: plain connect - no auto SFTP, no latency pings
                        d["sftp_auto_open"] = False
                        d["show_latency"] = False
                        d["settings_rev"] = 2
                    if int(d.get("settings_rev") or 0) < 3:   # 1.1.17: scrollback at the maximum by default
                        if int(d.get("scrollback") or 0) <= 20000:
                            d["scrollback"] = 100000
                        d["settings_rev"] = 3
                    return d
                raise ValueError("top level must be a mapping")
            except Exception as e:
                y.replace(y.with_suffix(".yaml.corrupt-%d" % int(time.time())))
                self.config_error = f"{CONFIG_NAME} could not be read ({e}); it was set aside and defaults/backup used"
        return self._load("settings.json", {})

    def save_settings(self) -> None:
        with self._lock:
            import yaml
            body = yaml.safe_dump(self.settings, sort_keys=False, allow_unicode=True, width=200)
            head = ("# DVSynq AI configuration - edit while DVSynq is closed, or use Settings in the app.\n"
                    "# API keys and passwords are NOT stored here (they live encrypted in secrets.json).\n")
            tmp = self.root / (CONFIG_NAME + ".tmp")
            tmp.write_text(head + body, encoding="utf-8")
            os.replace(tmp, self.root / CONFIG_NAME)

    def save_sessions(self) -> None:
        with self._lock:
            _atomic_write(self.root / "sessions.json", {"folders": self.folders, "sessions": self.sessions})

    def save_layouts(self) -> None:
        with self._lock:
            _atomic_write(self.root / "layouts.json", self.layouts)

    def save_identities(self) -> None:
        with self._lock:
            _atomic_write(self.root / "identities.json", self.identities)

    def save_tunnels(self) -> None:
        with self._lock:
            _atomic_write(self.root / "tunnels.json", self.tunnels)

    def save_macros(self) -> None:
        with self._lock:
            _atomic_write(self.root / "macros.json", self.macros)

    # ------------- credential vault
    def find_identity(self, key: str) -> dict | None:
        for i in self.identities:
            if i["id"] == key or i["name"].lower() == (key or "").lower():
                return i
        return None

    def upsert_identity(self, data: dict, password: str | None = None) -> dict:
        with self._lock:
            ident = {"id": data.get("id") or uuid.uuid4().hex[:10], "name": data.get("name") or data.get("username", "identity"),
                     "username": data.get("username", ""), "auth": data.get("auth", "auto"),
                     "key_file": data.get("key_file", ""), "notes": data.get("notes", "")}
            self.identities = [i for i in self.identities if i["id"] != ident["id"]] + [ident]
            self.save_identities()
            if password is not None:
                self.secrets.set("idpw:" + ident["id"], password or None)
            return ident

    def delete_identity(self, iid: str) -> None:
        with self._lock:
            self.identities = [i for i in self.identities if i["id"] != iid]
            self.secrets.set("idpw:" + iid, None)
            self.save_identities()

    def public_identities(self) -> list[dict]:
        return [dict(i, has_password=self.secrets.has("idpw:" + i["id"])) for i in self.identities]

    def resolve_credentials(self, session: dict) -> dict:
        """Return a copy of the session with identity fields applied."""
        s = dict(session)
        ident = self.find_identity(s.get("identity") or "") if s.get("identity") else None
        if ident:
            s["username"] = ident["username"] or s.get("username", "")
            s["auth"] = ident["auth"] or s.get("auth", "auto")
            s["key_file"] = ident["key_file"] or s.get("key_file", "")
            s["_identity_pw"] = self.secrets.get("idpw:" + ident["id"])
        return s

    def save_snippets(self) -> None:
        with self._lock:
            _atomic_write(self.root / "snippets.json", self.snippets)

    # ------------- settings
    def update_settings(self, patch: dict) -> dict:
        with self._lock:
            patch = dict(patch or {})
            ai_key = None
            if isinstance(patch.get("ai"), dict):
                patch["ai"] = dict(patch["ai"])
                ai_key = patch["ai"].pop("api_key", None)
            old = self.settings["ai"]
            change = patch.get("ai") or {}
            prov = change.get("provider", old["provider"])
            if prov not in PROVIDERS:
                raise ValueError("Unknown AI provider")
            normalize_ai_settings(change)
            if prov != old["provider"]:
                profile = self.ai_profile(prov)
                change.setdefault("model", profile["model"])
                change.setdefault("base_url", profile["base_url"])
            self.settings = _deep_merge(self.settings, patch)
            ai = self.settings["ai"]
            ai["model"] = (ai.get("model") or "").strip() or "auto"
            ai["base_url"] = (ai.get("base_url") or "").strip().rstrip("/")
            profiles = ai.setdefault("profiles", {})
            for item in (old, ai):
                profiles[item["provider"]] = {field: item.get(field, "") for field in ("model", "base_url")}
            self.save_settings()
            if ai_key is not None:
                self.secrets.set("ai_key:" + self.settings["ai"]["provider"], ai_key.strip() or None)
            return self.public_settings()

    def ai_profile(self, prov: str) -> dict:
        ai = self.settings["ai"]
        saved = ai if prov == ai["provider"] else ai.get("profiles", {}).get(prov, {})
        default = "auto" if prov in ("ollama", "lmstudio") else FAST_MODEL.get(prov, "auto")
        env = PROVIDER_ENV_KEYS.get(prov, "")
        from .ai.browser_auth import status
        return {**status(self, prov), "model": saved.get("model") or default, "base_url": saved.get("base_url", ""),
                "key_source": "saved" if self.secrets.has("ai_key:" + prov) else
                ("env" if env and os.getenv(env) else "none"), "env": env}

    def public_settings(self) -> dict:
        s = copy.deepcopy(self.settings)
        prov = s["ai"]["provider"]
        s["ai"]["has_key"] = bool(self.ai_api_key())
        s["ai"]["profiles"] = {p: self.ai_profile(p) for p in PROVIDERS}
        profile = s["ai"]["profiles"][prov]
        s["ai"]["key_source"] = "browser" if profile.get("signed_in") else profile["key_source"]
        s["ai"]["has_key"] |= bool(profile.get("signed_in"))
        s["ai"]["effective_base_url"] = self.ai_base_url()
        return s

    def ai_api_key(self, prov: str = "") -> str | None:
        prov = prov or self.settings["ai"]["provider"]
        return self.secrets.get("ai_key:" + prov) or os.environ.get(PROVIDER_ENV_KEYS.get(prov, "-")) or None

    def ai_base_url(self) -> str:
        ai = self.settings["ai"]
        return (ai.get("base_url") or PROVIDER_DEFAULT_URLS.get(ai["provider"], "")).rstrip("/")

    # ------------- sessions
    @staticmethod
    def _norm(s: dict) -> dict:
        out = copy.deepcopy(SESSION_FIELDS)
        out.update({k: v for k, v in (s or {}).items() if k in SESSION_FIELDS})
        if not out["id"]:
            out["id"] = uuid.uuid4().hex[:12]
        h = str(out.get("host") or "").strip()
        if "@" in h and out["protocol"] in ("ssh", "telnet", "raw") and not h.startswith("["):
            u, h = h.rsplit("@", 1)                       # SuperPuTTY / PuTTY "user@host" in the host field
            if not out["username"]:
                out["username"] = u
        out["host"] = h
        if not out["name"]:
            out["name"] = (out["username"] + "@" if out["username"] else "") + (out["host"] or out["protocol"])
        try:
            out["port"] = int(out["port"] or 0)
        except (TypeError, ValueError):
            out["port"] = 22
        if not out["port"]:
            out["port"] = {"ssh": 22, "telnet": 23, "raw": 23}.get(out["protocol"], 0)
        out["folder"] = "/".join(p for p in str(out["folder"]).replace("\\", "/").split("/") if p)
        return out

    def find_session(self, key: str) -> dict | None:
        if not key:
            return None
        with self._lock:
            for s in self.sessions:
                if s["id"] == key:
                    return s
            low = key.lower()
            for s in self.sessions:
                if s["name"].lower() == low:
                    return s
            for s in self.sessions:
                full = (s["folder"] + "/" + s["name"]).lower() if s["folder"] else s["name"].lower()
                if full == low:
                    return s
        return None

    def upsert_session(self, data: dict, password: str | None = None) -> dict:
        with self._lock:
            s = self._norm(data)
            for i, cur in enumerate(self.sessions):
                if cur["id"] == s["id"]:
                    self.sessions[i] = s
                    break
            else:
                self.sessions.append(s)
            if s["folder"]:
                self.ensure_folder(s["folder"], save=False)
            self.save_sessions()
            if password is not None:
                self.secrets.set("pw:" + s["id"], password if s["save_password"] else None)
            if not s["save_password"]:
                self.secrets.set("pw:" + s["id"], None)
            return s

    def delete_session(self, sid: str) -> bool:
        with self._lock:
            n = len(self.sessions)
            self.sessions = [s for s in self.sessions if s["id"] != sid]
            self.secrets.set("pw:" + sid, None)
            self.save_sessions()
            return len(self.sessions) != n

    def ensure_folder(self, path: str, save: bool = True) -> None:
        parts = [p for p in path.replace("\\", "/").split("/") if p]
        with self._lock:
            for i in range(1, len(parts) + 1):
                f = "/".join(parts[:i])
                if f not in self.folders:
                    self.folders.append(f)
            self.folders.sort(key=str.lower)
            if save:
                self.save_sessions()

    def rename_folder(self, old: str, new: str) -> None:
        new = "/".join(p for p in new.replace("\\", "/").split("/") if p)
        with self._lock:
            def mv(f: str) -> str:
                if f == old or f.startswith(old + "/"):
                    return new + f[len(old):]
                return f
            self.folders = sorted({mv(f) for f in self.folders}, key=str.lower)
            for s in self.sessions:
                s["folder"] = mv(s["folder"])
            self.ensure_folder(new, save=False)
            self.save_sessions()

    def delete_folder(self, path: str, delete_sessions: bool = False) -> None:
        with self._lock:
            inside = lambda f: f == path or f.startswith(path + "/")  # noqa: E731
            self.folders = [f for f in self.folders if not inside(f)]
            parent = path.rsplit("/", 1)[0] if "/" in path else ""
            keep = []
            for s in self.sessions:
                if inside(s["folder"]):
                    if delete_sessions:
                        self.secrets.set("pw:" + s["id"], None)
                        continue
                    s["folder"] = parent
                keep.append(s)
            self.sessions = keep
            self.save_sessions()

    def session_password(self, sid: str) -> str | None:
        return self.secrets.get("pw:" + sid)

    def public_sessions(self) -> dict:
        with self._lock:
            out = []
            for s in self.sessions:
                d = copy.deepcopy(s)
                d["has_password"] = self.secrets.has("pw:" + s["id"])
                out.append(d)
            return {"folders": list(self.folders), "sessions": out}
