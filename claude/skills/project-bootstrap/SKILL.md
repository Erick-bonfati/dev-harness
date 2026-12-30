---
name: project-bootstrap
description: Use at the start of any new software project or when onboarding an existing repository into the dev-harness. Aligns business rules, challenges stack/architecture choices with concrete trade-offs (always including a minimalist option), checks i18n, and generates CLAUDE.md, PROJECT_CONTEXT.md, harness.config.json and docs/BUSINESS_RULES.md.
---

# Bootstrap de Projeto

Define o contrato técnico e congela as regras de negócio **antes** da primeira linha de código.

1. **Entender o problema** (perguntas curtas só para o que faltar, via `AskUserQuestion` quando houver opções): o que resolve e o que está fora de escopo na v1; regras de negócio (`RN-01`...); restrições reais (hardware, custo, manutenção solo, prazo, stacks dominadas ou a aprender); tem UI web (ativa `browser-testing`)? Vários idiomas (ativa i18n)?
2. **Validar a stack criticamente** (obrigatório):
   - Nunca aceite a primeira stack no automático nem empurre framework pesado sem justificativa.
   - Apresente 2–3 opções com prós, contras, custo de manutenção e aderência às restrições, **sempre incluindo 1 minimalista**.
   - Projeto novo: base padrão Vertical Slice + Functional Core / Imperative Shell (`{{HARNESS_HOME}}/rules/arquitetura.md`), explicando quando adaptar. Projeto existente: documente a arquitetura atual sem forçar migração.
   - Confirme o padrão inglês para código, banco e comentários.
   - Se a ideia do usuário trouxer complexidade ou risco desnecessário, diga claramente e deixe a decisão com ele.
   - Plan mode é uma boa opção aqui para aprovar stack e regras antes de escrever.
3. **Consultar** `{{REPO}}/knowledge/` (`padroes/`, `bugs/`, `estudos/`) e citar o que for relevante.
4. **Gerar os arquivos do projeto** (após aprovação), a partir de `{{HARNESS_HOME}}/templates/`:
   - `CLAUDE.md` — ponteiro curto que importa o `PROJECT_CONTEXT.md` (se já existir, só acrescente o import).
   - `PROJECT_CONTEXT.md` — stack, arquitetura, mapa de pastas, comandos, i18n, regras locais.
   - `harness.config.json` — comandos de `lint`, `typecheck`, `test_unit`, `build` e i18n.
   - `docs/BUSINESS_RULES.md` — regras `RN-XX` e fluxos críticos E2E.
   - `CHANGELOG.md` inicial se for projeto novo.
   - Opcional: `.git/hooks/pre-commit` a partir de `templates/git-hooks/pre-commit`, para o gate valer também fora do Claude.
5. **Confirmar com o usuário** antes de `orchestration` / `development`.
