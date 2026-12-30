---
name: git-commit
description: Use to create local atomic git commits and SemVer releases after development. Enforces the pre-commit gate (deterministic pipeline + deslop + code-review stamps), Conventional Commits, and never pushes without explicit human approval.
---

# Commit Seguro e Versionamento (fluxo solo)

Detalhes em `{{HARNESS_HOME}}/rules/git-e-versionamento.md`. O hook bloqueia commit sem carimbos, `--no-verify` e push forçado; push normal sempre pede confirmação.

1. **Gates:** `{{PYTHON}} "{{HARNESS_HOME}}/scripts/harness.py" verify .` — ausente ou expirado: execute a etapa que falta.
2. **Pipeline** (se houver `harness.config.json`): `... harness.py gate .` — falhou, não commite.
3. **Fatie:** `git status --short`, depois `git add <arquivos>` explícito (nunca `-A` cego, nunca segredos). Faça o `git add` em uma chamada separada do `git commit`. Cada commit precisa compilar e passar nos testes. Commits sucessivos do mesmo conjunto revisado não expiram o carimbo.
4. **Mensagem:** `<tipo>(<escopo>): <descrição imperativa, até 72 chars>` + corpo com o porquê. Tipos: `feat`, `fix`, `refactor`, `test`, `docs`, `perf`, `i18n`, `chore`, `ci`.
5. **Versão** (marco fechado, com confirmação): `... harness.py release <patch|minor|major> .`
6. **Entrega:** mostre `git log --oneline -n <N>` e `git status --short`, pergunte se deve fazer `git push` (e `--tags`) e lembre do `learning`.
