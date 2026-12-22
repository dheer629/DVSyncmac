#!/bin/bash
# Install the DMG as a user would, start DVSynq.app from Finder's `open`, use it, quit it, start it again.
#   bash tests/mac/app_e2e.sh dist/DVSynq-*.dmg out/app
set -uo pipefail
DMG="$1"; OUT="$2"; mkdir -p "$OUT/screenshots"; FAIL=0; N=0
DATA="$HOME/Library/Application Support/DVSynq"; APP=/Applications/DVSynq.app; BIN="$APP/Contents/MacOS/DVSynq"
: > "$OUT/results.txt"
ok() { N=$((N+1)); echo "ok    $1" | tee -a "$OUT/results.txt"; }
bad() { N=$((N+1)); FAIL=$((FAIL+1)); echo "FAIL  $1" | tee -a "$OUT/results.txt"; }
limit() { "$@" & local p=$!; ( sleep 150; kill -9 $p 2>/dev/null ) & local w=$!; wait $p; local r=$?; kill $w 2>/dev/null; return $r; }
check() { local n="$1"; shift; if limit "$@" >/tmp/chk.out 2>&1; then ok "$n"; else bad "$n: $(tail -c 300 /tmp/chk.out)"; fi; }
shot() { screencapture -x "$OUT/screenshots/$1.png"; }
key() { osascript -e "tell application \"System Events\" to $1"; }
api() { python3 - "$DATA" "$1" "${2:-}" <<'P'
import json, sys, urllib.request, pathlib
d = json.loads(next(p for p in pathlib.Path(sys.argv[1]).glob("*runtime*")).read_text())
r = urllib.request.Request(f"http://127.0.0.1:{d['port']}{sys.argv[2]}", headers={"X-DT-Token": d["token"], "Content-Type": "application/json"},
                           data=sys.argv[3].encode() if sys.argv[3] else None)
print(urllib.request.urlopen(r, timeout=40).read().decode())
P
}
waitfor() { for _ in $(seq 1 "$1"); do eval "$2" >/dev/null 2>&1 && return 0; sleep 1; done; return 1; }

security delete-generic-password -s "DVSynq AI" -a vault-key >/dev/null 2>&1   # a key made by another program would raise a prompt
( while sleep 3; do osascript -e 'tell application "System Events" to tell process "UserNotificationCenter" to if exists window 1 then click button "Allow" of window 1' >/dev/null 2>&1; done ) & PROMPTS=$!
MNT=$(hdiutil attach -nobrowse "$DMG" | awk -F'\t' '/Volumes/{print $NF}')
check "DMG mounts with the app and an Applications shortcut" test -d "$MNT/DVSynq.app" -a -L "$MNT/Applications"
open "$MNT"; sleep 3; shot app-01-dmg
rm -rf "$APP"; cp -R "$MNT/DVSynq.app" /Applications/ && hdiutil detach "$MNT" -quiet
check "code signature is intact" codesign --verify --deep --strict "$APP"
check "version command" sh -c "'$BIN' version | grep -q 'DVSynq AI'"
check "installation checks (--smoke)" "$BIN" --smoke
check "self-test: SSH, SFTP, tunnel, agent (--selftest)" "$BIN" --selftest

T0=$(date +%s); open "$APP"
if waitfor 60 "api /api/focus '{}' | grep -q '\"window\": *true'"; then ok "window opened from Finder in $(( $(date +%s) - T0 )) s"; else bad "window did not open"; fi
sleep 2; shot app-02-first-start
check "data folder is in ~/Library/Application Support/DVSynq" test -f "$DATA/dvsynq.yaml"
api /api/tabs/open '{"session":{"protocol":"local","name":"This Mac","host":""}}' > /dev/null; sleep 2
LT=$(api /api/state | python3 -c 'import json,sys; t=json.load(sys.stdin)["tabs"][-1]; print(json.dumps({"command":"command -v brew; ulimit -n","tabs":[t["id"]],"connections":{t["id"]:t["connection_id"]},"confirmed":True}))')
api /api/multirun "$LT" > "$OUT/env.json"
check "commands find Homebrew tools although Finder starts apps with a bare PATH" grep -q '/bin/brew' "$OUT/env.json"

api /api/sessions '{"name":"mac-host","host":"127.0.0.1","port":2222,"protocol":"ssh","username":"opsuser","auth":"password","password":"E2e-Passw0rd!","save_password":true}' > "$OUT/session.json"
check "dvsynq connect opens the session in the running window" sh -c "'$BIN' connect mac-host | grep -q 'running DVSynq window'"
sleep 4
osascript -e 'tell application "DVSynq" to activate' 2>/dev/null || open "$APP"; sleep 1
key 'keystroke "uname -sm; whoami"'; key 'key code 36'; sleep 2
TID=$(api /api/state | python3 -c 'import json,sys; t=json.load(sys.stdin)["tabs"]; print(t[-1]["id"])')
check "SSH session in the installed app runs typed commands" sh -c "echo '$(api "/api/tabs/$TID/scrollback" | base64)' | base64 -d | grep -q '^opsuser'"
shot app-03-ssh-session
key 'keystroke "," using command down'; sleep 1; shot app-04-settings; key 'key code 53'; sleep 1
P1=$(pgrep -f "DVSynq.app/Contents/MacOS/DVSynq" | wc -l); open "$APP"; sleep 3
check "opening it again keeps one copy" test "$(pgrep -f 'DVSynq.app/Contents/MacOS/DVSynq' | wc -l)" -eq "$P1"
grep -q 'keychain:' "$DATA/secrets.json" && ! grep -q 'b64:' "$DATA/secrets.json" && ok "password saved encrypted, key in the Keychain" || bad "secrets.json not protected: $(cut -c1-200 "$DATA/secrets.json" 2>&1)"

osascript -e 'tell application "DVSynq" to activate' 2>/dev/null; key 'keystroke "q" using command down'; sleep 2; shot app-05-quit-confirm; key 'key code 36'
if waitfor 15 "! pgrep -f DVSynq.app/Contents/MacOS/DVSynq"; then ok "Command+Q asks, then quits"; else bad "still running after Command+Q"; fi
T0=$(date +%s); open "$APP"
if waitfor 60 "api /api/focus '{\"session\":\"mac-host\"}' | grep -q window"; then ok "second start in $(( $(date +%s) - T0 )) s"; else bad "second start failed"; fi
sleep 5; api /api/state > "$OUT/state.json"
check "saved password still works after a restart (Keychain read)" python3 -c "import json;t=json.load(open('$OUT/state.json'))['tabs'];assert any(x['status']=='connected' for x in t), t"
shot app-06-second-start
pkill -f DVSynq.app/Contents/MacOS/DVSynq; tail -n 30 "$DATA/logs/startup.log" > "$OUT/startup.log" 2>/dev/null
echo "APP E2E: $((N-FAIL))/$N checks passed on macOS $(sw_vers -productVersion) $(uname -m)" | tee -a "$OUT/results.txt"
kill $PROMPTS 2>/dev/null
exit $((FAIL > 0))
