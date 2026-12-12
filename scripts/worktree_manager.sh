#!/usr/bin/env bash
# Gerenciador simples de Git Worktrees para agentes/CLIs trabalhando em paralelo.
# Evita conflitos de arquivo dando a cada agente seu próprio diretório e branch.
#
# Uso:
#   ./scripts/worktree_manager.sh create <repo_path> <branch_name> [base_branch]
#   ./scripts/worktree_manager.sh list   <repo_path>
#   ./scripts/worktree_manager.sh remove <repo_path> <branch_name>

set -euo pipefail

usage() {
  cat <<EOF
Uso:
  $0 create <repo_path> <branch_name> [base_branch]
  $0 list   <repo_path>
  $0 remove <repo_path> <branch_name>
EOF
  exit 1
}

[[ $# -lt 2 ]] && usage

ACTION="$1"
REPO_PATH="$(cd "$2" && pwd)"

if ! git -C "$REPO_PATH" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "[ERRO] Não é um repositório Git: $REPO_PATH" >&2
  exit 1
fi

REPO_NAME="$(basename "$REPO_PATH")"
PARENT_DIR="$(dirname "$REPO_PATH")"

sanitize_branch() {
  echo "$1" | tr '/ ' '--' | tr -cd 'a-zA-Z0-9._-'
}

case "$ACTION" in
  create)
    [[ $# -lt 3 ]] && usage
    BRANCH="$3"
    BASE="${4:-HEAD}"
    SAFE_NAME="$(sanitize_branch "$BRANCH")"
    WT_DIR="$PARENT_DIR/${REPO_NAME}-wt-${SAFE_NAME}"

    if [[ -e "$WT_DIR" ]]; then
      echo "[ERRO] Diretório de worktree já existe: $WT_DIR" >&2
      exit 1
    fi

    if git -C "$REPO_PATH" show-ref --verify --quiet "refs/heads/$BRANCH"; then
      git -C "$REPO_PATH" worktree add "$WT_DIR" "$BRANCH"
    else
      git -C "$REPO_PATH" worktree add -b "$BRANCH" "$WT_DIR" "$BASE"
    fi

    echo "[OK] Worktree isolado pronto:"
    echo "  Diretório: $WT_DIR"
    echo "  Branch:    $BRANCH"
    ;;

  list)
    git -C "$REPO_PATH" worktree list
    ;;

  remove)
    [[ $# -lt 3 ]] && usage
    BRANCH="$3"
    SAFE_NAME="$(sanitize_branch "$BRANCH")"
    WT_DIR="$PARENT_DIR/${REPO_NAME}-wt-${SAFE_NAME}"

    if [[ ! -d "$WT_DIR" ]]; then
      echo "[ERRO] Worktree não encontrado em: $WT_DIR" >&2
      exit 1
    fi

    git -C "$REPO_PATH" worktree remove "$WT_DIR"
    echo "[OK] Worktree removido: $WT_DIR (a branch '$BRANCH' foi preservada no repo)."
    ;;

  *)
    usage
    ;;
esac
