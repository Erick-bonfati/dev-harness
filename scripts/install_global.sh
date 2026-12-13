#!/usr/bin/env bash
# Instala ou sincroniza o Dev Harness (AGENTS.md + rules/ + models.config.json +
# skills/ + hooks/ + hooks.json) para o escopo global em ~/.gemini/config/.
#
# Uso:
#   ./scripts/install_global.sh [--dry-run] [--symlink] [--no-hooks]

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
HARNESS_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
TARGET_ROOT="${GEMINI_CONFIG_DIR:-$HOME/.gemini/config}"

DRY_RUN=false
USE_SYMLINK=false
INSTALL_HOOKS=true

for arg in "$@"; do
  case "$arg" in
    --dry-run) DRY_RUN=true ;;
    --symlink) USE_SYMLINK=true ;;
    --no-hooks) INSTALL_HOOKS=false ;;
    -h|--help)
      echo "Uso: $0 [--dry-run] [--symlink] [--no-hooks]"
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
echo "Modo:    $(if $USE_SYMLINK; then echo 'symlink'; else echo 'cópia'; fi) | hooks=$(if $INSTALL_HOOKS; then echo 'on'; else echo 'off'; fi) $(if $DRY_RUN; then echo '(DRY-RUN)'; fi)"
echo ""

do_action() {
  if $DRY_RUN; then
    echo "[DRY-RUN] $*"
  else
    "$@"
  fi
}

backup_if_regular() {
  local target="$1"
  if [[ -f "$target" && ! -L "$target" ]]; then
    local backup="${target}.bak.$(date +%Y%m%d%H%M%S)"
    echo "[BACKUP] $target -> $backup"
    do_action cp "$target" "$backup"
  fi
}

sync_file() {
  local src="$1"
  local dst="$2"
  backup_if_regular "$dst"
  if $USE_SYMLINK; then
    do_action ln -sfn "$src" "$dst"
  else
    do_action cp "$src" "$dst"
  fi
}

sync_dir() {
  local src="$1"
  local dst="$2"
  if $USE_SYMLINK; then
    if [[ -d "$dst" && ! -L "$dst" ]]; then
      do_action rm -rf "$dst"
    fi
    do_action ln -sfn "$src" "$dst"
  else
    do_action rm -rf "$dst"
    do_action cp -R "$src" "$dst"
  fi
}

do_action mkdir -p "$TARGET_ROOT/skills"

# 1. Regras globais, módulos de regras e roteamento de modelos
sync_file "$HARNESS_ROOT/AGENTS.md" "$TARGET_ROOT/AGENTS.md"
sync_dir "$HARNESS_ROOT/rules" "$TARGET_ROOT/rules"
sync_file "$HARNESS_ROOT/models.config.json" "$TARGET_ROOT/models.config.json"
echo "[CORE] AGENTS.md, rules/ e models.config.json sincronizados"

# 2. Remover symlinks órfãos de skills antigas/renomeadas deste harness e sincronizar as atuais
if $USE_SYMLINK; then
  for existing in "$TARGET_ROOT/skills"/*; do
    [[ -L "$existing" ]] || continue
    link_target="$(readlink "$existing" || true)"
    if [[ "$link_target" == "$HARNESS_ROOT/skills/"* && ! -e "$existing" ]]; then
      echo "[PRUNE] Removendo symlink obsoleto: $existing -> $link_target"
      do_action rm -f "$existing"
    fi
  done
fi

for skill_dir in "$HARNESS_ROOT/skills"/*; do
  [[ -d "$skill_dir" ]] || continue
  skill_name="$(basename "$skill_dir")"
  target_skill="$TARGET_ROOT/skills/$skill_name"
  sync_dir "$skill_dir" "$target_skill"
  echo "[SKILL] $skill_name -> $target_skill"
done

# 3. Hooks determinísticos do Antigravity
if $INSTALL_HOOKS; then
  sync_dir "$HARNESS_ROOT/hooks" "$TARGET_ROOT/hooks"
  sync_file "$HARNESS_ROOT/hooks/hooks.json" "$TARGET_ROOT/hooks.json"
  echo "[HOOKS] hooks/ e hooks.json sincronizados"
fi

echo ""
if $DRY_RUN; then
  echo "Dry-run concluído. Nenhum arquivo foi alterado."
else
  echo "Instalação global do Dev Harness concluída com sucesso em $TARGET_ROOT."
fi
