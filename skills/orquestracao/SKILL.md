---
name: orquestracao
description: >-
  Use this skill to coordinate multi-step software engineering tasks end-to-end,
  route work across specialized skills (investigacao, desenvolvimento, testes,
  resolucao-bugs, code-review, git-commit), enforce quality gates, or orchestrate
  parallel agents/CLIs using isolated Git Worktrees.
---

# Skill: Orquestração de Engenharia

Coordena o ciclo completo de uma tarefa garantindo que **nenhuma etapa crítica seja pulada** e que múltiplos agentes nunca colidam no mesmo workspace.

---

## 1. Fluxos Padrão por Tipo de Demanda

### A. Feature Nova / Refatoração
1. `investigacao` → mapear arquitetura, impacto e contrato (sem editar nada).
2. **Alinhamento (se houver ambiguidade ou fronteira `PERGUNTE ANTES`)** → validar plano curto com o usuário.
3. `desenvolvimento` → implementar de forma incremental.
4. `testes` → escrever/rodar testes unitários e de integração (evidência verde obrigatória).
5. `code-review` → revisão multi-agente do `git diff` + corrigir achados `Crítico` e `Alto`.
6. `git-commit` → rodar gate determinístico (`run_gate.sh`) e criar commits atômicos locais (sem `git push`).

### B. Correção de Bug
1. `investigacao` (rápida) → localizar área afetada.
2. `resolucao-bugs` → reproduzir → teste de regressão falhando → causa raiz → fix → teste verde.
3. `code-review` → focado em regressão, lógica e segurança.
4. `git-commit` → gate verde + commit atômico (`fix(...)`).

### C. Tarefa Paralela / Múltiplos Agentes (ou Divisão em Branches)
Antes de disparar agentes em paralelo, leia [multi-agent-worktrees.md](./references/multi-agent-worktrees.md) e siga o contrato rigoroso:
- **Nunca** coloque 2 agentes editando o mesmo diretório de trabalho simultaneamente.
- Crie um **Git Worktree** isolado por agente/branch usando `scripts/worktree_manager.sh`.
- Defina **contratos de fronteira** antes de começar (quais arquivos/módulos pertencem a qual agente; interfaces compartilhadas congeladas primeiro).
- Integre na ordem de dependência, rodando `scripts/run_gate.sh` após cada merge.

---

## 2. Gates Obrigatórios (Critério de Pronto)

A orquestração **não pode encerrar a tarefa** enquanto qualquer um destes falhar:
- [ ] `PROJECT_CONTEXT.md` / `harness.config.json` foram consultados (se existirem).
- [ ] Todos os testes relevantes foram executados e passaram (saída real verificada).
- [ ] Se o projeto usa i18n, verificação de tradução passou sem chaves faltantes ou textos hardcoded.
- [ ] `code-review` multi-agente rodou e nenhum achado `Crítico` ficou aberto.
- [ ] `scripts/run_gate.sh` (quando configurado) finalizou com exit code `0`.

---

## 3. Regra de Interrupção (Escalonamento)
Se uma mesma etapa falhar **3 vezes seguidas** sem progresso real na causa raiz, **pare o loop**, resuma o bloqueio técnico exato e peça decisão humana em vez de insistir em tentativas cegas.
