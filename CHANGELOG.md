# Changelog

Todas as mudanças relevantes do `dev-harness` são documentadas neste arquivo seguindo [Semantic Versioning](https://semver.org/).

## [v1.1.0] - 2026-12-30

### Adicionado
- **Versão Claude Code (`claude/`):** `CLAUDE.md` global, 14 skills, 8 subagentes com roteamento de modelo, hooks `SessionStart`/`PreToolUse` (Bash e PowerShell), CLI multiplataforma `harness.py`, instalador não destrutivo e testes.
- `.gitattributes` mantendo scripts shell em LF.

## [v1.0.0] - 2026-12-13

### Adicionado
- **Núcleo do Harness (`AGENTS.md` + `rules/` + `models.config.json`):**
  - Fronteiras `SEMPRE / PERGUNTE ANTES / NUNCA`, gate inegociável de entrega (`testes` + `deslop` + `code-review` + `run_gate.sh`), regra de **orçamento e condição de parada** e **higiene proativa de sessão / handoff**.
  - 6 módulos de regras profundas (`arquitetura`, `qualidade-codigo`, `testes-e-qa`, `seguranca`, `git-e-versionamento`, `aprendizado`), incluindo inglês obrigatório em código/DB/comentários de projetos desenvolvidos e comentários objetivos em blocos complexos.
  - Roteamento abstrato de perfis de modelo (`models.config.json`, pronto para Gemini e Codex).
- **14 Skills globais em inglês (`skills/`):**
  - Pipeline de engenharia: `project-bootstrap` (com validação crítica de stack/arquitetura e opção minimalista), `orchestration`, `investigation`, `development`, `testing`, `bug-fixing`, `browser-testing`, `deslop`, `code-review` (5 revisores + sintetizador), `git-commit`, `learning`.
  - Produtividade e continuidade: `handoff` (`save`/`resume` em `.harness-state/HANDOFF.md`), `study-note` (notas idempotentes de estudo) e `find-offers` (busca ao vivo de ofertas com confiabilidade e memória).
- **Hooks determinísticos (`hooks/`):** `SessionStart` (`session_start.py`) e `PreToolUse` (`pre_tool_guard.py`) bloqueando commits sem gate carimbado, bloqueando `--no-verify`/`--force` e exigindo aprovação humana para `git push`.
- **Sensores e scripts (`scripts/`):** `run_gate.sh`, `mark_gate.sh`, `check_i18n.py`, `check_study_note.py`, `check_handoff.py`, `release_version.sh`, `worktree_manager.sh` e `install_global.sh` (com limpeza automática de symlinks obsoletos).
- **Templates e Vault Obsidian (`templates/` + `knowledge/`):** templates de `PROJECT_CONTEXT.md`, `BUSINESS_RULES.md`, `HANDOFF.md`, `harness.config.json`, pre-commit hook e base Obsidian (`bugs/`, `padroes/`, `validacoes/`, `projetos/`, `estudos/`).
