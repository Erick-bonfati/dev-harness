---
name: orchestration
description: Use to coordinate multi-step engineering tasks end-to-end - break work into stages, route them to skills and model-tiered subagents, enforce the mandatory deslop + code-review gate, and run parallel agents in isolated git worktrees.
---

# Orquestração de Engenharia

## 1. Modelos por responsabilidade
O modelo mora no frontmatter de cada subagente (`~/.claude/agents/harness-*.md`):

| Perfil | Modelo | Onde |
|---|---|---|
| Pesquisa rápida | `haiku` | `harness-explorer`, revisores de testes/perf e i18n/contratos |
| QA no navegador | `sonnet` | `harness-browser-qa` |
| Implementação | modelo da sessão | a própria sessão principal |
| Raciocínio arquitetural | `opus` | revisores de arquitetura, lógica, segurança e sintetizador |

Para bootstrap complexo ou causa raiz difícil, sugira ao usuário trocar a sessão para `opus` (`/model`). Delegue só quando o subagente poupar contexto ou der um olhar independente; o resto faça na sessão principal.

## 2. Pipelines
- **Projeto novo:** `project-bootstrap` → ciclo de feature.
- **Feature:** `investigation` → alinhamento se cair em PERGUNTE ANTES → `development` + `testing` → `browser-testing` (se UI) → `deslop` → `code-review` → `git-commit` → `learning`.
- **Bug:** `investigation` → `bug-fixing` → `browser-testing` (se UI) → `deslop` → `code-review` → `git-commit` → `learning`.

Use a lista de tarefas para tornar as etapas visíveis; nenhuma etapa obrigatória pode ser marcada como feita sem evidência.

## 3. Trabalho paralelo
Regra rígida: **1 git worktree por agente que escreve**, contratos congelados antes do fan-out e `harness.py gate` verde a cada integração. No Claude Code, prefira o isolamento nativo (`isolation: "worktree"` no subagente); para terminais separados, use `claude --worktree <nome>`. Topologias e checklist de brief: [multi-agent-worktrees.md](references/multi-agent-worktrees.md).

## 4. Contexto e parada
- Fase grande concluída, troca de módulo ou muitos ciclos de debug: sugira `handoff`.
- Mesma falha 3 vezes sem avanço na causa raiz: pare, documente a evidência e peça decisão.
