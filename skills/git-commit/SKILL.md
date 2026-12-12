---
name: git-commit
description: >-
  Use this skill when preparing and creating local atomic Git commits after
  development, testing, and code review. Enforces passing quality gates,
  Conventional Commits format, secret scanning, and strictly forbids automatic
  git push without explicit human approval.
---

# Skill: Commit Automático Seguro (Local)

Garante histórico Git limpo, rastreável e sempre verde — **criando commits locais automaticamente somente após os gates passarem, e NUNCA executando `git push` sem aprovação explícita.**

---

## 1. Guardrails Rígidos
- **NUNCA** rode `git push`, `git push --force`, `git commit --no-verify` ou `git reset --hard` sem autorização explícita do usuário.
- **NUNCA** faça commit na branch `main`/`master` se o repositório adotar fluxo de feature branches (verifique a branch atual com `git branch --show-current`).
- **NUNCA** inclua arquivos `.env`, chaves privadas, credenciais, arquivos temporários ou builds gerados.

---

## 2. Fluxo Obrigatório Pré-Commit

1. **Inspecionar o estado do repositório:**
   - Rode `git status` e `git diff --stat`.
   - Verifique se há arquivos sensíveis ou lixo acidental fora do escopo.

2. **Rodar o Gate Determinístico (Obrigatório):**
   - Se existir `harness.config.json`, rode `scripts/run_gate.sh`.
   - Caso contrário, rode os comandos de lint, typecheck e testes documentados no `PROJECT_CONTEXT.md`.
   - **Se o gate falhar: ABORTE o commit** e corrija o problema primeiro.

3. **Fatiamento Atômico (Separar responsabilidades):**
   - Se houver mudanças logicamente independentes (ex.: uma refatoração + uma nova feature + atualização de traduções), agrupe em commits atômicos separados via `git add <arquivos>` — nunca dê `git add -A` cego.
   - Cada commit deve deixar o projeto em estado compilável e com testes passando.

4. **Formato de Mensagem (Conventional Commits):**
   ```text
   <tipo>(<escopo-opcional>): <descrição imperativa curta em até 72 chars>

   [corpo opcional explicando o PORQUÊ da mudança, não repetindo o diff]
   ```
   - Tipos aceitos: `feat`, `fix`, `refactor`, `test`, `docs`, `chore`, `perf`, `i18n`, `ci`.

5. **Executar Commit Local e Reportar:**
   - Crie o(s) commit(s) local(is) com `git commit`.
   - Confirme com `git log -n <N> --oneline` e `git status`.
   - Informe os hashes e mensagens criadas, e **pergunte ao usuário** se deseja fazer `git push`.
