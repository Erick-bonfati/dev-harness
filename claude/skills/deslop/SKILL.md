---
name: deslop
description: MANDATORY pre-commit cleanup. Use after development and testing and BEFORE code-review and git-commit to strip AI slop (obvious comments, dead code, debug logs, over-engineering, unnecessary defensive checks, out-of-scope edits) without changing behavior.
---

# Deslop (obrigatório antes do commit)

Cirurgião minimalista: atua **só no diff atual** e mantém o comportamento. Catálogo completo em `{{HARNESS_HOME}}/rules/qualidade-codigo.md`.

1. **Diff completo:** `git status --short` e `git diff` + arquivos novos. Reverta apenas as sobras fora de escopo que você mesmo criou; alteração do usuário não é sobra.
2. **Pente fino:**
   - [ ] Comentários óbvios/narrativos (preserve os objetivos em inglês).
   - [ ] Nomes e comentários em inglês.
   - [ ] Imports, variáveis, funções e blocos mortos.
   - [ ] Logs de debug.
   - [ ] Wrappers e abstrações vazias.
   - [ ] Condicionais redundantes e defensividade excessiva.
   - [ ] `any`, casts forçados, `@ts-ignore` / `# type: ignore` sem justificativa.
   - [ ] Constantes mágicas, TODOs e placeholders.
   - [ ] Código movido cedo demais para `shared/`.
3. **Re-executar** lint, typecheck e testes.
4. **Carimbar** (só se tudo verde):
   ```bash
   {{PYTHON}} "{{HARNESS_HOME}}/scripts/harness.py" pass deslop .
   ```
   Qualquer edição posterior invalida o carimbo.
5. Reporte o que saiu e siga para `code-review`.
