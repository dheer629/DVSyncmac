"""Command risk classification for the AI agent.

safe      -> read-only, auto-run in 'ask' and 'readonly' modes
normal    -> needs approval in 'ask', auto in 'auto', denied in 'readonly'
dangerous -> always needs explicit approval (never auto), denied in 'readonly'
"""
from __future__ import annotations

import re

DANGEROUS = [
    r"\brm\s+(-[a-zA-Z]*[rRf][a-zA-Z]*\s+)", r"\brm\s+.*\*", r"\bmkfs\b", r"\bdd\s+.*\bof=", r"\bshred\b",
    r"\b(shutdown|reboot|poweroff|halt)\b", r"\binit\s+[06]\b", r"\bkill(all)?\s+-9\b", r"\bpkill\b",
    r"\bsystemctl\s+(stop|restart|disable|mask|kill|isolate|poweroff|reboot)\b",
    r"\bservice\s+\S+\s+(stop|restart|force-reload)\b",          # SysV form: same risk as systemctl restart/stop
    r"(^|[;&|]\s*)(sudo\s+(-\S+\s+)*)?(/etc/init\.d/|initctl\s+(stop|restart)\s)\S*",
    r"\b(kubectl|oc)\b[^|;&]*?\s(delete|drain|cordon|uncordon|scale|edit|apply|patch|replace|taint|set|annotate|label|create|expose|autoscale|rollout\s+(restart|undo))\b",
    r"\bhelm\b[^|;&]*?\s(uninstall|delete|rollback|upgrade|install)\b", r"\bflux\b[^|;&]*?\s(suspend|delete|uninstall)\b",
    r"\b(docker|podman|nerdctl|crictl)\s+(rm|rmi|kill|stop|system\s+prune|volume\s+rm|network\s+rm)\b",
    r"\btruncate\b", r"\bchmod\s+-R\b", r"\bchown\s+-R\b", r"\biptables\s+-(F|X|D)\b", r"\bfirewall-cmd\b.*--(remove|reload)",
    r"\b(userdel|groupdel|passwd|chpasswd|usermod)\b", r"\bcrontab\s+-r\b", r":\(\)\s*\{", r"\bwipefs\b",
    r"\b(drop|truncate)\s+(table|database|schema)\b", r"\bdelete\s+from\b", r"\bgit\s+push\b.*(-f|--force)",
    r"\bvirsh\s+(destroy|undefine)\b", r"\bfdisk\b|\bparted\b|\blvremove\b|\bvgremove\b|\bpvremove\b",
    r">\s*/(etc|boot|usr|bin|sbin|lib)\b", r"\bmv\s+.*\s+/dev/null\b", r"\bsed\s+-i\b.*\s/etc/",
    r"\bRemove-Item\b.*-Recurse", r"\bFormat-Volume\b", r"\bStop-Computer\b|\bRestart-Computer\b",
    r"\bdel\s+/[sq]\b", r"\brd\s+/s\b", r"\bnetsh\s+.*\b(delete|reset)\b", r"\breg\s+delete\b",
]
DANGER_RX = [re.compile(p, re.I) for p in DANGEROUS]

SAFE_PREFIXES = [
    "ls", "ll", "cat", "head", "tail", "grep", "egrep", "fgrep", "zgrep", "zcat", "xzcat", "bzcat", "awk", "wc", "sort",
    "uniq", "cut", "tr", "column", "jq", "yq", "df", "du", "free", "uptime", "uname", "hostname", "whoami", "id",
    "date", "ps", "top -b", "pidof", "pgrep", "ss", "netstat", "ip a", "ip addr", "ip r", "ip route", "ip link",
    "ip -", "ifconfig", "ping -c", "nslookup", "dig", "host ", "journalctl", "systemctl status", "systemctl is-",
    "systemctl list-", "systemctl show", "systemctl cat", "kubectl get", "kubectl describe", "kubectl logs",
    "kubectl top", "kubectl version", "kubectl explain", "kubectl api-resources", "kubectl api-versions",
    "kubectl config get", "kubectl config current-context", "kubectl config view", "kubectl cluster-info",
    "kubectl auth can-i", "kubectl events", "helm list", "helm ls", "helm status", "helm get", "helm history",
    "helm version", "helm show", "flux get", "flux logs", "flux check", "flux version", "flux tree", "flux stats",
    "crictl ps", "crictl pods", "crictl logs", "crictl images", "crictl inspect", "crictl stats",
    "docker ps", "docker logs", "docker inspect", "docker images", "docker stats --no-stream", "podman ps",
    "podman logs", "lsblk", "blkid", "findmnt", "mount", "env", "printenv", "echo", "printf", "which", "type ",
    "stat", "file ", "md5sum", "sha1sum", "sha256sum", "openssl x509", "openssl s_client", "timedatectl",
    "rpm -q", "dnf list", "yum list", "dpkg -l", "apt list", "nc -z", "test ", "[ ", "pwd", "history", "last",
    "w", "who", "dmesg", "sestatus", "getenforce", "sshd -T", "lscpu", "lsmem", "nproc", "vmstat", "iostat",
    "mpstat", "sar", "free -", "cat /proc", "readlink", "realpath", "basename", "dirname", "sed -n", "less",
    "more", "strings", "base64 -d", "xxd", "od ", "diff", "cmp", "comm", "nl", "tac", "rev", "seq", "true",
    "false", "sleep", "timeout", "time ", "chronyc", "ntpq", "getent", "groups", "ulimit -a", "sysctl -a",
    "sysctl -n", "lsof", "fuser", "traceroute", "tracepath", "mtr -r", "curl -s", "curl -I", "curl -k", "curl -v",
    "curl --head", "wget -qO-", "wget -O-", "etcdctl get", "etcdctl endpoint", "etcdctl member list", "rke2 -v",
    "Get-", "Test-NetConnection", "Resolve-DnsName", "ipconfig", "tasklist", "systeminfo", "dir", "type ",
    "find ", "locate", "tree", "watch -n", "cd ",
]

UNSAFE_IN_SAFE = re.compile(r"(-delete\b|-exec\b|-execdir\b|\s-X\s*(POST|PUT|DELETE|PATCH)|\s(-d|--data\S*)\s|"
                            r"\s-o\s|\s--output\s|-T\s|--upload-file)", re.I)
REDIRECT = re.compile(r"(?<![0-9&])>{1,2}\s*(?!/dev/null|&1|&2)\S")


_BOOL_FLAGS = {"-A", "--all-namespaces", "--insecure-skip-tls-verify", "-w", "--watch", "--debug", "-v"}
_GLOBAL_CLI = {"kubectl", "oc", "helm", "flux", "crictl", "etcdctl"}


def _strip_global_flags(seg: str) -> str:
    """'kubectl --context X -n Y get pods' -> 'kubectl get pods' so prefix matching works."""
    parts = seg.split()
    if not parts or parts[0] not in _GLOBAL_CLI:
        return seg
    i = 1
    while i < len(parts) and parts[i].startswith("-"):
        f = parts[i]
        i += 1 if ("=" in f or f in _BOOL_FLAGS or re.fullmatch(r"-v=?\d+", f)) else 2
    return " ".join([parts[0]] + parts[i:])


def classify(cmd: str, extra_danger: list[str] | None = None, extra_safe: list[str] | None = None) -> str:
    c = (cmd or "").strip()
    if not c:
        return "safe"
    for rx in DANGER_RX:
        if rx.search(c):
            return "dangerous"
    for p in extra_danger or []:
        try:
            if re.search(p, c, re.I):
                return "dangerous"
        except re.error:
            pass
    if REDIRECT.search(c) or "tee " in c:
        return "normal"
    if re.search(r"\bsudo\b|\bsu\s", c):
        return "normal"
    # expand $(...) and `...` contents as additional segments
    subs = re.findall(r"\$\(([^)]*)\)|`([^`]*)`", c)
    # quote-aware: |, ;, && inside '...' or "..." (grep -E 'error|fail', awk '{print $1; ...}') are data, not shell operators
    masked = re.sub(r"'[^']*'", "'Q'", re.sub(r'"(?:[^"\\$`]|\\.)*"', '"Q"', c))
    segments = re.split(r"\|\||&&|;|\||\n", re.sub(r"\$\([^)]*\)|`[^`]*`", "X", masked))
    segments += [a or b for a, b in subs]
    prefixes = SAFE_PREFIXES + list(extra_safe or [])
    for seg in segments:
        s = seg.strip().lstrip("(").strip()
        s = re.sub(r"^(\w+=\S+\s+)+", "", s)  # VAR=x cmd
        s = _strip_global_flags(s)
        if not s or s in (")", "X"):
            continue
        if UNSAFE_IN_SAFE.search(" " + s + " "):
            return "normal"
        if not any(s == p.strip() or s.startswith(p if p.endswith((" ", "-")) else p + " ") or s == p for p in prefixes):
            return "normal"
    return "safe"


def decide(mode: str, risk: str) -> str:
    """-> 'allow' | 'ask' | 'deny'"""
    if risk == "dangerous":
        return "deny" if mode == "readonly" else "ask"
    if risk in ("safe", "read"):
        return "allow"
    if mode == "readonly":
        return "deny"
    if mode == "auto":
        return "allow"
    return "ask"


IMPACT_RULES = [
    (r"\bsystemctl\s+(restart|stop)\s+\S*sshd?\b|\bservice\s+sshd?\s+restart", "Restarts SSH daemon: may drop the current SSH connection and lock out new logins if the config is broken."),
    (r"\bsystemctl\s+reload\s+\S*sshd?\b", "Reloads SSH daemon config: existing sessions stay up; a broken sshd_config could block NEW logins (validate with 'sshd -t' first)."),
    (r"\bsystemctl\s+(restart|stop|disable|mask)\b|\bservice\s+\S+\s+(stop|restart|force-reload)\b",
     "Stops/restarts a system service: dependent traffic will be interrupted."),
    (r"\bkubectl\b.*\bdelete\b", "Deletes Kubernetes objects: pods restart / data may be lost; controllers may recreate them."),
    (r"\bkubectl\b.*\b(drain|cordon)\b", "Evicts/blocks workloads on a node: capacity drops, pods get rescheduled."),
    (r"\bkubectl\b.*\b(apply|patch|edit|replace|scale|set|rollout)\b", "Changes live Kubernetes state: rolling restarts possible; GitOps (Flux) may revert or conflict."),
    (r"\bhelm\s+(upgrade|install|rollback|uninstall|delete)\b", "Changes a Helm release: pods will roll; uninstall removes resources."),
    (r"\bflux\s+(suspend|resume|reconcile|delete)\b", "Changes Flux reconciliation: drift may be applied or left unmanaged."),
    (r"\bsed\s+-i\b|\btee\b|(?<![0-9&])>{1,2}\s*(?!/dev/null|&1|&2)\S", "Modifies files on the target: keep a backup (the agent should create *.bak first)."),
    (r"/etc/ssh/sshd_config", "Edits SSH server configuration."),
    (r"\biptables\b|\bfirewall-cmd\b|\bnetsh\s+advfirewall\b|\bNew-NetFirewallRule\b|\bufw\b", "Changes firewall rules: may open/close network access."),
    (r"\bkill(all)?\b|\bpkill\b|\bStop-Process\b|\btaskkill\b", "Terminates processes: the program holding the resource will stop."),
    (r"\bsudo\b|\bsu\s|-Verb\s+RunAs", "Runs with elevated privileges."),
    (r"\brm\b|\bRemove-Item\b|\bdel\b", "Deletes files."),
    (r"\breboot\b|\bshutdown\b|\bRestart-Computer\b", "Reboots / powers off the host: ALL sessions and services on it go down."),
    (r"\b(crontab|at)\b", "Changes scheduled jobs."),
    (r"\b(useradd|usermod|userdel|passwd|chpasswd)\b", "Changes user accounts / credentials."),
]
IMPACT_RX = [(re.compile(p, re.I), w) for p, w in IMPACT_RULES]


def impact(cmd: str) -> list[str]:
    seen, out = set(), []
    for rx, w in IMPACT_RX:
        if rx.search(cmd or "") and w not in seen:
            seen.add(w)
            out.append(w)
    return out
