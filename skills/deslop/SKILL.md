---
name: deslop
description: >-
  MANDATORY pre-commit code cleanup skill. Use this skill after development and
  testing, and BEFORE code-review and git-commit, to strip AI slop (obvious
  comments, dead code, debug logs, over-engineering, unnecessary defensive
  checks, out-of-scope edits) without altering intended behavior.
---

# Skill: Deslop (Limpeza Obrigatória Pré-Commit)

**Regra Principal:** nenhum commit/push pode ser liberado sem executar `deslop` + `code-review`.

Esta skill atua como um cirurgião minimalista: analisa **exclusivamente o `git diff` atual** (e arquivos novos não rastreados da tarefa) para remover qualquer excesso típico de código gerado por IA, mantendo 100% do comportamento intacto.

Consulte o catálogo completo de 10 defeitos em `rules/qualidade-codigo.md`.

---

## Fluxo Obrigatório (5 Passos)

1. **Inspecionar o Diff Completo:**
   - Rode `git status --short` e `git diff` para ver exatamente tudo que foi tocado na tarefa.
   - Confirme se há edições fora do escopo (*drive-by edits*) em arquivos que não precisavam mudar — se houver, reverta apenas essas sobras.

2. **Passar o Pente Fino Anti-Slop (Catálogo de `rules/qualidade-codigo.md`):**
   - [ ] Remover comentários óbvios/narrativos (`// set variable`, `// changed as requested`), **preservando comentários objetivos em inglês** em conjuntos complexos de funções e decisões não óbvias para futuros agentes.
   - [ ] Em projetos desenvolvidos, confirmar que nomes de funções, classes, arquivos, variáveis, migrations, tabelas/colunas de banco e comentários estão todos em **inglês**.
   - [ ] Remover imports não usados, variáveis mortas, funções órfãs e blocos comentados.
   - [ ] Remover logs de debug (`console.log`, `print("DEBUG")`, `debugger`).
   - [ ] Eliminar wrappers/abstrações vazias que apenas repassam chamadas sem valor.
   - [ ] Simplificar condicionais redundantes e checagens defensivas excessivas em tipos já garantidos internamente.
   - [ ] Eliminar `any`, casts forçados, `@ts-ignore` / `# type: ignore` sem justificativa.
   - [ ] Extrair constantes mágicas soltas e eliminar TODOs/placeholders inacabados.
   - [ ] Verificar se algum código foi movido prematuramente para `shared/` (Regra da Terceira Ocorrência).

3. **Re-executar Testes e Lint (Prova de Não-Regressão):**
   - **Obrigatório:** após limpar o código, rode novamente lint, typecheck e testes unitários. Limpeza que quebra teste não é limpeza.

4. **Carimbar o Gate Determinístico:**
   - Se a limpeza foi concluída e os testes passaram verde, registre o carimbo no projeto:
     ```bash
     /home/erick/.gemini/antigravity/scratch/dev-harness/scripts/mark_gate.sh pass deslop .
     ```
   - *(Lembrete: qualquer edição posterior no código invalida este carimbo automaticamente.)*

5. **Encaminhar para `code-review`:**
   - Reporte de forma concisa o que foi removido/simplificado e passe imediatamente para o `code-review` multi-agente.
