#!/bin/bash
# Every end-to-end suite on this Mac.   bash tests/mac/run_suites.sh OUT [suite ...]
set -uo pipefail
cd "$(dirname "$0")/../.."
OUT="$1"; shift; mkdir -p "$OUT"; BAD=0
[ $# -gt 0 ] || set -- ui:ui_sweep features:features_130_sweep ai:ai_helpers_sweep tunnels:tunnel_import_sweep rag:rag_sweep npp_ocr:npp_ocr_sweep putty:putty_settings_sweep tools:tools_sweep matrix:tunnel_matrix_sweep dvsynq:dvsynq_sweep guide:docs_captures
for s in "$@"; do
  name=${s%%:*}; py=${s##*:}
  python - "$OUT" "$name" "$py" <<'P' || BAD=1
import subprocess, sys
out, name, py = sys.argv[1:]
with open(f"{out}/{name}.log", "w") as log:
    try:
        rc = subprocess.run([sys.executable, f"tests/e2e/{py}.py", "--out", f"{out}/{name}"], stdout=log, stderr=subprocess.STDOUT, timeout=2400).returncode
    except subprocess.TimeoutExpired:
        rc = 124
print(f"== {name} rc={rc}", flush=True)
sys.exit(rc != 0)
P
  grep -E "'PASS'|CAPTURES|^[A-Za-z]*Error" "$OUT/$name.log" | tail -3
done
python tests/mac/failures.py "$OUT"
exit $BAD
