---
name: git-commit
description: >-
  Use this skill to create local atomic Git commits and SemVer releases after
  development. Enforces the mandatory pre-commit gate (run_gate.sh + deslop +
  code-review stamped for the current diff), Conventional Commits format, and
  strictly forbids automatic git push without explicit human approval.
---

# Skill: Commit Automático Seguro e Versionamento (Fluxo Solo)

Cria commits locais atômicos (e tags SemVer quando fechar marcos) **somente após todos os gates obrigatórios passarem**.

Consulte `rules/git-e-versionamento.md`.

---

## 1. Guardrails Rígidos (Reforçados por Hook `PreToolUse`)
- **NUNCA** execute `git commit` se `deslop` ou `code-review` não estiverem aprovados e carimbados para o diff atual (`scripts/mark_gate.sh verify .`).
- **NUNCA** execute `git push`, `git push --tags`, `git push --force` ou `git commit --no-verify` sem aprovação explícita do usuário.
- **NUNCA** dê `git add -A` cego nem inclua `.env`, chaves privadas ou lixo temporário.

---

## 2. Fluxo Obrigatório Pré-Commit

1. **Verificar Status dos Gates Obrigatórios:**
   - Rode:
     ```bash
     /home/erick/.gemini/antigravity/scratch/dev-harness/scripts/mark_gate.sh verify .
     ```
   - Se `deslop` ou `code-review` estiver ausente ou expirado (porque houve edição depois), **PARE** e execute a etapa faltante antes de tentar commitar.

2. **Rodar o Pipeline Determinístico Local:**
   - Se o projeto tiver `harness.config.json`:
     ```bash
     /home/erick/.gemini/antigravity/scratch/dev-harness/scripts/run_gate.sh .
     ```
   - Se qualquer etapa falhar (`lint`, `typecheck`, `tests`, `build`, `i18n`, `secrets`): **ABORTE** o commit e corrija primeiro.

3. **Fatiamento Atômico (Fluxo Solo por Commit):**
   - Inspecione `git status --short` e `git diff --stat`.
   - Agrupe arquivos por responsabilidade lógica com `git add <arquivos>` (ex.: commit 1 `feat(...)`, commit 2 `test(...)` se separado, ou feature + seu teste no mesmo commit atômico compilável).
   - **Nota:** se dividir em múltiplos commits, garanta que cada commit intermediário compila e passa testes.

4. **Mensagem (Conventional Commits):**
   ```text
   <tipo>(<escopo-opcional>): <descrição imperativa curta em até 72 chars>

   [corpo opcional explicando o PORQUÊ da mudança]
   ```
   Tipos: `feat`, `fix`, `refactor`, `test`, `docs`, `perf`, `i18n`, `chore`, `ci`.

5. **Versionamento SemVer (Opcional — Quando Fechar um Marco/Release):**
   - Se o usuário pediu para fechar versão (ou marco relevante foi entregue), sugira o nível (`patch`, `minor`, `major`) e, com confirmação, rode:
     ```bash
     /home/erick/.gemini/antigravity/scratch/dev-harness/scripts/release_version.sh <patch|minor|major> .
     ```

6. **Relatório e Pedido de Aprovação para Push:**
   - Mostre `git log -n <N> --oneline` e `git status --short`.
   - **Pergunte explicitamente** ao usuário se deseja fazer `git push` (e `git push --tags`, se houve release).
   - Lembre de executar **`aprendizado`** se a tarefa trouxe lições duráveis.
