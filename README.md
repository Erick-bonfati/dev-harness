# Dev Harness — Ecossistema Agnóstico de Desenvolvimento com IA

Repositório-mestre do seu **ecossistema pessoal de engenharia assistida por IA**, desenhado para funcionar em **qualquer stack/linguagem**, com separação clara de responsabilidades por skill, verificação determinística local, code review multi-agente e suporte a execução paralela com Git Worktrees.

---

## Arquitetura em 2 Camadas

1. **Camada Global (este repositório → instalável em `~/.gemini/config/`):**
   - `AGENTS.md`: regras-base universais (`SEMPRE` / `PERGUNTE ANTES` / `NUNCA`), princípios de arquitetura, testes e segurança.
   - `skills/`: **7 skills modulares** carregadas sob demanda (*progressive disclosure*):
     - `orquestracao` — planeja, coordena skills, controla gates e gerencia agentes paralelos via Git Worktrees.
     - `investigacao` — leitura e mapeamento de impacto antes de qualquer alteração.
     - `desenvolvimento` — implementação limpa, incremental e aderente à arquitetura.
     - `testes` — criação e execução rigorosa de testes automatizados (com trava anti-trapaça).
     - `resolucao-bugs` — debug científico por causa raiz + teste de regressão obrigatório.
     - `code-review` — revisão **multi-agente** (5 revisores especializados em paralelo + 1 sintetizador/validador anti-ruído).
     - `git-commit` — gate determinístico obrigatório + commits atômicos locais (nunca `git push` automático).
   - `scripts/`: ferramentas determinísticas (`run_gate.sh`, `check_i18n.py`, `worktree_manager.sh`, `install_global.sh`).

2. **Camada por Projeto (adaptador leve em cada repositório):**
   - Copie `templates/PROJECT_CONTEXT.md` e `templates/harness.config.json` para a raiz do projeto e preencha os comandos reais (`lint`, `typecheck`, `test_unit`, `build`, `i18n`).

---

## Como começar em 3 passos

1. **Revisar as regras e aprender a criar novas:** leia `AGENTS.md` e `docs/COMO-CRIAR-REGRAS.md`.
2. **Testar a instalação global (sem modificar nada antes):**
   ```bash
   ./scripts/install_global.sh --dry-run
   ```
   Quando aprovar, rode `./scripts/install_global.sh` para disponibilizar `AGENTS.md` e as 7 skills globalmente em `~/.gemini/config/`.
3. **Conectar a qualquer projeto:** copie `templates/PROJECT_CONTEXT.md` e `templates/harness.config.json` para o repo alvo e rode o pipeline local:
   ```bash
   /caminho/para/dev-harness/scripts/run_gate.sh /caminho/do/seu/projeto
   ```
