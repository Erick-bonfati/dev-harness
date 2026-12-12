#!/usr/bin/env bash
# Registra e verifica o carimbo determinístico das etapas obrigatórias pré-commit
# (deslop + code-review), vinculado ao fingerprint SHA-256 do estado atual do Git.
# Se qualquer arquivo mudar após o carimbo, o gate expira automaticamente.
#
# Uso:
#   ./scripts/mark_gate.sh pass <deslop|code-review> [repo_dir]
#   ./scripts/mark_gate.sh verify [repo_dir]
#   ./scripts/mark_gate.sh reset  [repo_dir]

set -euo pipefail

usage() {
  cat <<EOF
Uso:
  $0 pass <deslop|code-review> [repo_dir]
  $0 verify [repo_dir]
  $0 reset  [repo_dir]
EOF
  exit 1
}

[[ $# -lt 1 ]] && usage

ACTION="$1"
STAGE=""
REPO_INPUT="."

case "$ACTION" in
  pass)
    [[ $# -lt 2 ]] && usage
    STAGE="$2"
    REPO_INPUT="${3:-.}"
    if [[ "$STAGE" != "deslop" && "$STAGE" != "code-review" ]]; then
      echo "[ERRO] Etapa inválida: '$STAGE'. Use 'deslop' ou 'code-review'." >&2
      exit 1
    fi
    ;;
  verify|reset)
    REPO_INPUT="${2:-.}"
    ;;
  *)
    usage
    ;;
esac

REPO_DIR="$(git -C "$REPO_INPUT" rev-parse --show-toplevel 2>/dev/null || true)"
if [[ -z "$REPO_DIR" ]]; then
  echo "[ERRO] Diretório não é um repositório Git: $REPO_INPUT" >&2
  exit 1
fi

STATE_DIR="$REPO_DIR/.harness-state"
STATE_FILE="$STATE_DIR/review_gate.json"

compute_fingerprint() {
  python3 - "$REPO_DIR" <<'PY'
import hashlib
import subprocess
import sys
from pathlib import Path

repo = Path(sys.argv[1])

def run_git(*args: str) -> bytes:
    proc = subprocess.run(
        ["git", "-C", str(repo), *args],
        capture_output=True,
        check=False,
    )
    return proc.stdout

h = hashlib.sha256()
h.update(b"HEAD:")
h.update(run_git("rev-parse", "HEAD"))
h.update(b"\nSTAGED:")
h.update(run_git("diff", "--cached", "--", ".", ":(exclude).harness-state"))
h.update(b"\nUNSTAGED:")
h.update(run_git("diff", "--", ".", ":(exclude).harness-state"))

untracked = run_git(
    "ls-files", "--others", "--exclude-standard", "--", ".", ":(exclude).harness-state"
).decode("utf-8", errors="replace").splitlines()

for rel in sorted(untracked):
    p = repo / rel
    if p.is_file():
        h.update(f"\nUNTRACKED:{rel}\n".encode("utf-8"))
        h.update(p.read_bytes())

print(h.hexdigest())
PY
}

if [[ "$ACTION" == "reset" ]]; then
  rm -f "$STATE_FILE"
  echo "[OK] Carimbo de gate limpo em $STATE_FILE"
  exit 0
fi

FP="$(compute_fingerprint)"

if [[ "$ACTION" == "pass" ]]; then
  mkdir -p "$STATE_DIR"
  python3 - "$STATE_FILE" "$STAGE" "$FP" <<'PY'
import datetime
import json
import sys
from pathlib import Path

state_file = Path(sys.argv[1])
stage = sys.argv[2]
fp = sys.argv[3]

data = {"stages": {}}
if state_file.exists():
    try:
        data = json.loads(state_file.read_text(encoding="utf-8"))
        if not isinstance(data.get("stages"), dict):
            data["stages"] = {}
    except Exception:
        data = {"stages": {}}

data["stages"][stage] = {
    "status": "passed",
    "fingerprint": fp,
    "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
}

state_file.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
PY
  echo "[OK] Gate carimbado: $STAGE = passed (fingerprint ${FP:0:12})"
  exit 0
fi

if [[ "$ACTION" == "verify" ]]; then
  python3 - "$STATE_FILE" "$FP" <<'PY'
import json
import sys
from pathlib import Path

state_file = Path(sys.argv[1])
current_fp = sys.argv[2]
required = ["deslop", "code-review"]

if not state_file.exists():
    print("[BLOQUEADO] Nenhum carimbo de gate encontrado (.harness-state/review_gate.json).")
    print("  Execute 'deslop' e 'code-review' e carimbe ambos com scripts/mark_gate.sh.")
    sys.exit(1)

try:
    data = json.loads(state_file.read_text(encoding="utf-8"))
except Exception as exc:
    print(f"[BLOQUEADO] Arquivo de gate corrompido: {exc}")
    sys.exit(1)

stages = data.get("stages", {})
missing_or_stale = []

for stage in required:
    info = stages.get(stage)
    if not info or info.get("status") != "passed":
        missing_or_stale.append(f"{stage} (não executado)")
    elif info.get("fingerprint") != current_fp:
        missing_or_stale.append(f"{stage} (expirado: código foi alterado após a aprovação)")

if missing_or_stale:
    print("[BLOQUEADO] Gate pré-commit incompleto para o diff atual:")
    for item in missing_or_stale:
        print(f"  - {item}")
    sys.exit(1)

print(f"[PASS] Gate verificado: deslop + code-review aprovados para o diff atual ({current_fp[:12]}).")
sys.exit(0)
PY
fi
