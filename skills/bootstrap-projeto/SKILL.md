---
name: bootstrap-projeto
description: >-
  Use this skill at the start of any new software project or when onboarding an
  existing repository into the dev-harness. Conducts a short alignment on
  business rules, stack, architecture, and i18n, then generates
  PROJECT_CONTEXT.md, harness.config.json, and docs/BUSINESS_RULES.md.
---

# Skill: Bootstrap de Projeto (Harness do Negócio)

Define o contrato técnico e as regras de negócio **antes** da primeira linha de código.

---

## Fluxo Obrigatório

1. **Entender o Projeto (Perguntas curtas se faltar informação):**
   - Qual problema o projeto resolve e o que está **fora de escopo** na v1?
   - Quais são as **regras de negócio principais** (`RN-01`, `RN-02`, ...)?
   - Qual a stack/linguagem desejada (ou já existente no repo)?
   - Tem interface Web/UI (ativa `testes-browser`)? Usa múltiplos idiomas (ativa `i18n`)?

2. **Escolher Arquitetura Inicial (Baseada em `rules/arquitetura.md`):**
   - Para projetos novos: propor **Vertical Slice Architecture + Functional Core / Imperative Shell** (fronteiras claras, fácil de testar e otimizado para agentes de IA).
   - Para projetos existentes: documentar a arquitetura atual sem forçar migração.

3. **Gerar os 3 Arquivos do Harness Local do Projeto:**
   - `PROJECT_CONTEXT.md` (a partir de `templates/PROJECT_CONTEXT.md`) — stack, arquitetura, comandos executáveis, i18n e regras locais.
   - `harness.config.json` (a partir de `templates/harness.config.json`) — comandos determinísticos de `lint`, `typecheck`, `test_unit`, `build` e `i18n`.
   - `docs/BUSINESS_RULES.md` (a partir de `templates/BUSINESS_RULES.md`) — regras de negócio numeradas e fluxos críticos para E2E.
   - `CHANGELOG.md` inicial (`v0.0.0 — Unreleased`) se for projeto novo com versionamento SemVer.

4. **Consultar Aprendizados Prévios:**
   - Busque em `knowledge/padroes/` e `knowledge/bugs/` se existem lições relevantes para a stack escolhida e cite-as no plano inicial.

5. **Confirmar com o Usuário antes de iniciar `orquestracao` / `desenvolvimento`.**
