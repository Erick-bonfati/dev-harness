# Regras de Git, Commits e Versionamento (Fluxo Solo)

Otimizado para desenvolvimento individual de alta velocidade sem burocracia de PRs/branches desnecessários, mas mantendo histórico limpo, rastreável e seguro.

---

## 1. Regra Principal de Liberação (Gate Rígido)

Antes de executar **qualquer `git commit`** (e consequentemente qualquer `git push`):
1. `scripts/run_gate.sh` deve estar **APROVADO** (lint, typecheck, testes, build, i18n, anti-segredos).
2. `deslop` deve ter sido executado e marcado com `scripts/mark_gate.sh pass deslop`.
3. `code-review` (multi-agente) deve ter sido executado sem `Crítico`/`Alto` e marcado com `scripts/mark_gate.sh pass code-review`.

> **Proteção automática:** o hook `PreToolUse` valida `.harness-state/review_gate.json` contra o fingerprint atual do diff. Se qualquer arquivo for editado após o `deslop` ou `code-review`, o carimbo expira automaticamente e o commit é bloqueado até revalidar.

---

## 2. Estratégia Solo: Commits Atômicos + Versionamento SemVer

- **Branch principal (`main`):** no desenvolvimento solo sequencial, trabalhe direto na `main` usando **commits atômicos e sempre verdes** (cada commit compila e passa testes).
- **Quando criar branch / worktree:**
  - Quando rodar **2 ou mais agentes em paralelo** (obrigatório usar `scripts/worktree_manager.sh`).
  - Quando fizer um experimento arriscado ou refatoração grande que pode ser descartada.
- **Commits Atômicos (Conventional Commits):**
  - Tipos: `feat`, `fix`, `refactor`, `test`, `docs`, `perf`, `i18n`, `chore`, `ci`.
  - Nunca misture 3 tarefas não relacionadas num único commit gigante.
  - Nunca use `git add -A` cego; adicione explicitamente os arquivos do escopo.
- **Versionamento SemVer (`vMAJOR.MINOR.PATCH`) + `CHANGELOG.md`:**
  - `PATCH` (`v0.1.1`): correções de bug e ajustes internos sem novas funcionalidades.
  - `MINOR` (`v0.2.0`): novas funcionalidades compatíveis com a versão anterior.
  - `MAJOR` (`v1.0.0`): primeira versão estável ou mudança que quebra compatibilidade (*breaking change*).
  - Use `scripts/release_version.sh <patch|minor|major> [repo_path]` quando fechar um marco entregável.

---

## 3. Política de Push (Aprovação Humana)
- **NUNCA** execute `git push` ou `git push --tags` automaticamente sem aprovação explícita do usuário.
- **NUNCA** use `--force`, `--force-with-lease` na `main` ou `--no-verify`.
