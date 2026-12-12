#!/usr/bin/env bash
# Instala ou sincroniza o Dev Harness (AGENTS.md + skills/) para o escopo global
# em ~/.gemini/config/ com segurança (suporta --dry-run e --symlink).
#
# Uso:
#   ./scripts/install_global.sh [--dry-run] [--symlink]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
HARNESS_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
TARGET_ROOT="${GEMINI_CONFIG_DIR:-$HOME/.gemini/config}"

DRY_RUN=false
USE_SYMLINK=false

for arg in "$@"; do
  case "$arg" in
    --dry-run) DRY_RUN=true ;;
    --symlink) USE_SYMLINK=true ;;
    -h|--help)
      echo "Uso: $0 [--dry-run] [--symlink]"
      exit 0
      ;;
    *)
      echo "[ERRO] Flag desconhecida: $arg" >&2
      exit 1
      ;;
  esac
done

echo "Origem:  $HARNESS_ROOT"
echo "Destino: $TARGET_ROOT"
echo "Modo:    $(if $USE_SYMLINK; then echo 'symlink'; else echo 'cópia'; fi) $(if $DRY_RUN; then echo '(DRY-RUN)'; fi)"
echo ""

do_action() {
  if $DRY_RUN; then
    echo "[DRY-RUN] $*"
  else
    "$@"
  fi
}

do_action mkdir -p "$TARGET_ROOT/skills"

# Backup de AGENTS.md existente (se for arquivo regular diferente de symlink)
if [[ -f "$TARGET_ROOT/AGENTS.md" && ! -L "$TARGET_ROOT/AGENTS.md" ]]; then
  BACKUP_NAME="$TARGET_ROOT/AGENTS.md.bak.$(date +%Y%m%d%H%M%S)"
  echo "[BACKUP] Preservando AGENTS.md atual em: $BACKUP_NAME"
  do_action cp "$TARGET_ROOT/AGENTS.md" "$BACKUP_NAME"
fi

if $USE_SYMLINK; then
  do_action ln -sfn "$HARNESS_ROOT/AGENTS.md" "$TARGET_ROOT/AGENTS.md"
else
  do_action cp "$HARNESS_ROOT/AGENTS.md" "$TARGET_ROOT/AGENTS.md"
fi

for skill_dir in "$HARNESS_ROOT/skills"/*; do
  [[ -d "$skill_dir" ]] || continue
  skill_name="$(basename "$skill_dir")"
  target_skill="$TARGET_ROOT/skills/$skill_name"

  if $USE_SYMLINK; then
    if [[ -d "$target_skill" && ! -L "$target_skill" ]]; then
      echo "[AVISO] Removendo cópia antiga da skill '$skill_name' para criar symlink"
      do_action rm -rf "$target_skill"
    fi
    do_action ln -sfn "$skill_dir" "$target_skill"
  else
    do_action rm -rf "$target_skill"
    do_action cp -R "$skill_dir" "$target_skill"
  fi
  echo "[SKILL] $skill_name -> $target_skill"
done

echo ""
if $DRY_RUN; then
  echo "Dry-run concluído. Nenhum arquivo foi alterado."
else
  echo "Instalação global concluída com sucesso em $TARGET_ROOT."
fi
