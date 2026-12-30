# Dev Harness v1.0.0 — Ecossistema Agnóstico de Desenvolvimento com IA

> **Versão:** `v1.0.0` (primeira versão estável pronta para uso em projetos reais). Documentação e regras do ecossistema ficam em **português**; todo código, banco de dados e comentários dos **projetos desenvolvidos** seguem padrão estrito em **inglês** (`rules/qualidade-codigo.md`).

Repositório-mestre do seu **ecossistema pessoal de engenharia assistida por IA** — agnóstico de stack, pronto para **Gemini hoje e Codex no futuro**, com regras modulares profundas, hooks determinísticos, gate rígido de **`deslop` + `code-review` multi-agente**, testes unitários + testes reais no Chrome, versionamento SemVer para fluxo solo e base de aprendizado compatível com **Obsidian**.

**Usa Claude Code?** A versão nativa está em [`claude/`](claude/README.md): `python claude/install.py`.

---

## Fluxo Oficial de Ponta a Ponta

1. **`project-bootstrap`** — Define regras de negócio (`docs/BUSINESS_RULES.md`), stack (`PROJECT_CONTEXT.md`) e sensores (`harness.config.json`).
2. **`orchestration`** — Planeja entregas, escolhe perfis de modelo em `models.config.json` e divide tarefas/agentes.
3. **`investigation`** — Mapeia código, aprendizados prévios (`knowledge/`) e *blast radius* (locais compartilhados).
4. **`development` + `testing`** — Implementa (Vertical Slice + Functional Core / Imperative Shell) escrevendo e rodando testes unitários junto.
5. **`browser-testing`** — Valida a aplicação web rodando no Chrome (Chrome DevTools MCP ou subagente `browser`: fluxos, Console, Network e visual).
6. **`deslop` *(Obrigatório)*** — Remove excessos e sujeira de IA no diff, re-roda testes e carimba o gate (`mark_gate.sh pass deslop`).
7. **`code-review` *(Obrigatório)*** — 5 revisores especializados em paralelo + sintetizador/validador; carimba o gate (`mark_gate.sh pass code-review`).
8. **`git-commit`** — Valida `mark_gate.sh verify` + `run_gate.sh`, cria commits atômicos locais (e tag SemVer com `release_version.sh` quando fechar marco). `git push` exige confirmação humana via hook.
9. **`learning`** — Salva bugs, padrões e validações em `knowledge/` (Obsidian) e promove lições recorrentes para o harness.

---

## Estrutura do Repositório

```text
dev-harness/
├── AGENTS.md                   # Regras globais enxutas (carregadas sempre)
├── models.config.json          # Perfis abstratos de modelo (Gemini hoje, Codex-ready)
├── rules/                      # 6 módulos de regras profundas (arquitetura, qualidade, testes, segurança, git, aprendizado)
├── skills/                     # 14 skills especializadas (11 de engenharia + handoff + find-offers + study-note)
├── hooks/                      # Hooks determinísticos Antigravity (SessionStart + PreToolUse gate de commit/push)
├── scripts/                    # run_gate.sh, mark_gate.sh, check_i18n.py, check_study_note.py, check_handoff.py, release_version.sh, worktree_manager.sh, install_global.sh
├── templates/                  # PROJECT_CONTEXT.md, BUSINESS_RULES.md, HANDOFF.md, harness.config.json, git-hooks/pre-commit
├── knowledge/                  # Vault compatível com Obsidian (bugs/, padroes/, validacoes/, projetos/, estudos/)
└── docs/                       # COMO-CRIAR-REGRAS.md
```

---

## Comandos Principais

```bash
# Instalar/sincronizar globalmente em ~/.gemini/config/ (via symlink)
./scripts/install_global.sh --symlink

# Rodar pipeline determinístico num projeto
./scripts/run_gate.sh /caminho/do/projeto

# Carimbar e verificar gate obrigatório (deslop + code-review)
./scripts/mark_gate.sh pass deslop /caminho/do/projeto
./scripts/mark_gate.sh pass code-review /caminho/do/projeto
./scripts/mark_gate.sh verify /caminho/do/projeto

# Criar versão SemVer local (patch | minor | major)
./scripts/release_version.sh minor /caminho/do/projeto

# Gerenciar Git Worktrees para agentes paralelos
./scripts/worktree_manager.sh create /caminho/do/projeto feat/minha-feature
```
