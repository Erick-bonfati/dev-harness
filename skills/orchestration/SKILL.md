---
name: orchestration
description: >-
  Use this skill to coordinate multi-step software engineering tasks end-to-end,
  select model profiles from models.config.json (Gemini today, Codex-ready),
  route work across specialized skills, enforce the mandatory deslop +
  code-review pre-commit gate, and orchestrate parallel agents with isolated
  Git Worktrees.
---

# Skill: Orquestração de Engenharia

Coordena o ciclo de vida completo de uma tarefa ou projeto, escolhe o perfil de modelo certo por etapa e garante que nenhum gate obrigatório seja pulado.

---

## 1. Roteamento de Modelos (Agnóstico de Provedor)

Antes de delegar subtarefas a subagentes ou CLIs, consulte `/home/erick/.gemini/antigravity/scratch/dev-harness/models.config.json`:
- **`research_fast`** (Gemini: `flash` / `flash_lite` | futuro Codex: mini): exploração de arquivos, busca de chamadores, triagem rápida, revisores de teste/i18n.
- **`browser_qa`** (Gemini: `flash`): testes automatizados no navegador (`browser-testing`).
- **`implementation_balanced`** (Gemini: `inherit` | futuro Codex: standard): desenvolvimento, testes unitários e `deslop`.
- **`architecture_reasoning`** (Gemini: `pro` / `inherit` | futuro Codex: high): `project-bootstrap`, orquestração complexa, causa raiz de bugs, revisores de Arquitetura/Lógica/Segurança e Sintetizador.

> Nunca hardcode nomes comerciais de modelo dentro das tarefas — sempre referencie o **perfil abstrato** para permitir trocar ou misturar Gemini e Codex facilmente no futuro.

---

## 2. Pipeline Oficial Ponta a Ponta

### A. Projeto Novo
`project-bootstrap` → `orchestration` → ciclo de features abaixo.

### B. Feature Nova / Evolução
1. **`orchestration` (agora):** quebrar a entrega em etapas pequenas, definir perfis de modelo e verificar se faz sentido paralelizar.
2. **`investigation` (`research_fast`):** ler `PROJECT_CONTEXT.md`, `docs/BUSINESS_RULES.md`, `knowledge/` e mapear arquivos + **locais compartilhados (*blast radius*)**.
3. **Alinhamento (se cair em `PERGUNTE ANTES`):** validar plano curto com o usuário.
4. **`development` + `testing` (`implementation_balanced`):** implementar seguindo `rules/arquitetura.md` e escrever/rodar **testes unitários junto com cada unidade**.
5. **`browser-testing` (`browser_qa` — quando houver UI/Web):** subir o app e validar fluxos reais, Console e Network no Chrome.
6. **`deslop` (`implementation_balanced` — OBRIGATÓRIO):** limpar sujeira de IA, re-rodar testes e marcar `mark_gate.sh pass deslop`.
7. **`code-review` (Multi-Agente — OBRIGATÓRIO):** 5 revisores paralelos + sintetizador; corrigir `Crítico`/`Alto`, re-validar e marcar `mark_gate.sh pass code-review`.
8. **`git-commit` (`research_fast`):** rodar `run_gate.sh`, criar commits atômicos locais (e versão SemVer se fechar marco). Nunca `git push` sem OK.
9. **`learning` (`research_fast`):** registrar bugs, padrões ou validações relevantes em `knowledge/` (Obsidian).

### C. Correção de Bug
`investigation` → `bug-fixing` (causa raiz + regressão) → `browser-testing` (se UI) → `deslop` → `code-review` → `git-commit` → `learning`.

### D. Trabalho Paralelo com Múltiplos Agentes / CLIs
Leia [multi-agent-worktrees.md](./references/multi-agent-worktrees.md). Regra rígida: **1 Git Worktree isolado por agente escritor** (`scripts/worktree_manager.sh`), contratos congelados antes do fan-out e `run_gate.sh` verde a cada integração.

### E. Handoff entre Chats / Fases (Anti-Context Rot)
Ao concluir uma fase grande, mudar de módulo ou acumular vários ciclos longos de debug no mesmo chat, **sugira proativamente ao usuário** rodar a skill `handoff` (grava `.harness-state/HANDOFF.md` validado por `scripts/check_handoff.py`) para abrir um chat limpo e retomar sem degradação de contexto.

---

## 3. Regra de Interrupção (Anti-Loop)
Se a mesma falha persistir por **3 tentativas seguidas** sem avanço real na causa raiz, **pare**, documente a evidência e peça decisão humana.
