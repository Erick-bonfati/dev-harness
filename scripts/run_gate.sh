#!/usr/bin/env bash
# Pipeline determinístico local genérico do Dev Harness.
# Lê harness.config.json do projeto alvo e executa:
#   1. Checagem rápida de segredos staged no Git (se for repo Git)
#   2. lint
#   3. typecheck
#   4. test_unit
#   5. test_integration
#   6. build (se configurado)
#   7. i18n (se i18n.enabled == true)
#
# Uso:
#   ./scripts/run_gate.sh [caminho_do_projeto]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(cd "${1:-.}" && pwd)"
CONFIG_FILE="$PROJECT_DIR/harness.config.json"

if [[ ! -f "$CONFIG_FILE" ]]; then
  echo "[ERRO] Arquivo harness.config.json não encontrado em: $PROJECT_DIR" >&2
  echo "Copie templates/harness.config.json para a raiz do projeto e preencha os comandos." >&2
  exit 1
fi

read_json() {
  python3 - "$CONFIG_FILE" "$1" <<'PY'
import json, sys
with open(sys.argv[1], "r", encoding="utf-8") as fh:
    data = json.load(fh)
cur = data
for part in sys.argv[2].split("."):
    if isinstance(cur, dict) and part in cur:
        cur = cur[part]
    else:
        cur = ""
        break
if isinstance(cur, bool):
    print("true" if cur else "false")
elif cur is None:
    print("")
else:
    print(str(cur))
PY
}

PROJECT_NAME="$(read_json project_name)"
CMD_LINT="$(read_json commands.lint)"
CMD_TYPECHECK="$(read_json commands.typecheck)"
CMD_TEST_UNIT="$(read_json commands.test_unit)"
CMD_TEST_INT="$(read_json commands.test_integration)"
CMD_BUILD="$(read_json commands.build)"
I18N_ENABLED="$(read_json i18n.enabled)"
I18N_DIR="$(read_json i18n.locales_dir)"
I18N_BASE="$(read_json i18n.base_locale)"
BLOCK_MISSING="$(read_json gate.block_on_missing_commands)"

FAILED=0

run_step() {
  local label="$1"
  local cmd="$2"
  local required="$3"

  if [[ -z "$cmd" ]]; then
    if [[ "$required" == "true" && "$BLOCK_MISSING" == "true" ]]; then
      echo "[FAIL] $label — comando não configurado em harness.config.json"
      FAILED=1
    else
      echo "[SKIP] $label — não configurado"
    fi
    return
  fi

  echo "---> Executando [$label]: $cmd"
  if (cd "$PROJECT_DIR" && bash -lc "$cmd"); then
    echo "[PASS] $label"
  else
    echo "[FAIL] $label"
    FAILED=1
  fi
}

echo "========================================"
echo " Dev Harness Gate — ${PROJECT_NAME:-$PROJECT_DIR}"
echo "========================================"

# 1. Proteção básica contra segredos staged no Git
if git -C "$PROJECT_DIR" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  STAGED_ENV="$(git -C "$PROJECT_DIR" diff --cached --name-only | grep -E '(^|/)\.env(\..+)?$|\.pem$|\.key$' || true)"
  if [[ -n "$STAGED_ENV" ]]; then
    echo "[FAIL] secrets — arquivos sensíveis encontrados na staging area:"
    echo "$STAGED_ENV"
    FAILED=1
  else
    echo "[PASS] secrets — nenhum arquivo .env/.pem/.key staged"
  fi
fi

# 2. Sensores determinísticos configurados no projeto
run_step "lint" "$CMD_LINT" "true"
run_step "typecheck" "$CMD_TYPECHECK" "false"
run_step "test_unit" "$CMD_TEST_UNIT" "true"
run_step "test_integration" "$CMD_TEST_INT" "false"
run_step "build" "$CMD_BUILD" "false"

# 3. Verificação condicional de i18n
if [[ "$I18N_ENABLED" == "true" ]]; then
  FULL_I18N_DIR="$PROJECT_DIR/$I18N_DIR"
  echo "---> Executando [i18n]: check_i18n.py $FULL_I18N_DIR"
  if [[ -n "$I18N_BASE" ]]; then
    if python3 "$SCRIPT_DIR/check_i18n.py" "$FULL_I18N_DIR" --base "$I18N_BASE"; then
      :
    else
      FAILED=1
    fi
  else
    if python3 "$SCRIPT_DIR/check_i18n.py" "$FULL_I18N_DIR"; then
      :
    else
      FAILED=1
    fi
  fi
else
  echo "[SKIP] i18n — desativado no projeto"
fi

echo "========================================"
if [[ "$FAILED" -ne 0 ]]; then
  echo " RESULTADO DO GATE: BLOQUEADO (corrija as falhas acima antes do commit)"
  exit 1
else
  echo " RESULTADO DO GATE: APROVADO"
  exit 0
fi
