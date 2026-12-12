#!/usr/bin/env bash
# Versionamento SemVer para fluxo solo (vMAJOR.MINOR.PATCH + CHANGELOG.md + tag anotada).
# NUNCA executa git push automaticamente.
#
# Uso:
#   ./scripts/release_version.sh <patch|minor|major> [repo_path] [--dry-run]

set -euo pipefail

usage() {
  echo "Uso: $0 <patch|minor|major> [repo_path] [--dry-run]" >&2
  exit 1
}

[[ $# -lt 1 ]] && usage

BUMP="$1"
REPO_INPUT="${2:-.}"
DRY_RUN=false
[[ "${3:-}" == "--dry-run" || "${2:-}" == "--dry-run" ]] && DRY_RUN=true
[[ "${2:-}" == "--dry-run" ]] && REPO_INPUT="."

if [[ "$BUMP" != "patch" && "$BUMP" != "minor" && "$BUMP" != "major" ]]; then
  usage
fi

REPO_DIR="$(git -C "$REPO_INPUT" rev-parse --show-toplevel)"

if [[ -n "$(git -C "$REPO_DIR" status --porcelain)" ]]; then
  echo "[ERRO] Working tree não está limpo. Finalize/commite as alterações antes de criar versão." >&2
  exit 1
fi

LAST_TAG="$(git -C "$REPO_DIR" tag -l 'v[0-9]*.[0-9]*.[0-9]*' --sort=-v:refname | head -n 1 || true)"
CURRENT="${LAST_TAG:-v0.0.0}"
CLEAN="${CURRENT#v}"
IFS='.' read -r MAJOR MINOR PATCH <<< "$CLEAN"

case "$BUMP" in
  major) MAJOR=$((MAJOR + 1)); MINOR=0; PATCH=0 ;;
  minor) MINOR=$((MINOR + 1)); PATCH=0 ;;
  patch) PATCH=$((PATCH + 1)) ;;
esac

NEXT_TAG="v${MAJOR}.${MINOR}.${PATCH}"
TODAY="$(date +%Y-%m-%d)"

if [[ -n "$LAST_TAG" ]]; then
  COMMITS="$(git -C "$REPO_DIR" log "${LAST_TAG}..HEAD" --pretty=format:'- %s (%h)')"
else
  COMMITS="$(git -C "$REPO_DIR" log --pretty=format:'- %s (%h)')"
fi

if [[ -z "$COMMITS" ]]; then
  echo "[ERRO] Nenhum commit novo desde $CURRENT." >&2
  exit 1
fi

echo "Versão atual:  $CURRENT"
echo "Próxima versão: $NEXT_TAG ($TODAY)"
echo ""
echo "Commits incluídos:"
echo "$COMMITS"

if $DRY_RUN; then
  echo ""
  echo "[DRY-RUN] Nenhuma tag ou arquivo foi alterado."
  exit 0
fi

CHANGELOG="$REPO_DIR/CHANGELOG.md"
python3 - "$CHANGELOG" "$NEXT_TAG" "$TODAY" "$COMMITS" <<'PY'
import sys
from pathlib import Path

changelog = Path(sys.argv[1])
tag, today, commits = sys.argv[2], sys.argv[3], sys.argv[4]

entry = f"## {tag} ({today})\n\n{commits}\n\n"
if changelog.exists():
    content = changelog.read_text(encoding="utf-8")
    if content.startswith("# "):
        first_nl = content.find("\n")
        header = content[: first_nl + 1]
        rest = content[first_nl + 1 :].lstrip("\n")
        changelog.write_text(f"{header}\n{entry}{rest}", encoding="utf-8")
    else:
        changelog.write_text(f"# Changelog\n\n{entry}{content}", encoding="utf-8")
else:
    changelog.write_text(f"# Changelog\n\n{entry}", encoding="utf-8")
PY

git -C "$REPO_DIR" add CHANGELOG.md
git -C "$REPO_DIR" commit -m "chore(release): $NEXT_TAG"
git -C "$REPO_DIR" tag -a "$NEXT_TAG" -m "Release $NEXT_TAG"

echo ""
echo "[OK] Versão $NEXT_TAG criada localmente com CHANGELOG.md atualizado."
echo "Para publicar (somente após sua aprovação): git push && git push --tags"
