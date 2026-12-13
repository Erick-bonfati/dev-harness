---
name: project-bootstrap
description: >-
  Use this skill at the start of any new software project or when onboarding an
  existing repository into the dev-harness. Conducts a short alignment on
  business rules, challenges and validates stack/architecture choices with
  concrete trade-offs (always including a minimalist option), checks i18n, and
  generates PROJECT_CONTEXT.md, harness.config.json, and docs/BUSINESS_RULES.md.
---

# Skill: Bootstrap de Projeto (Harness do Negócio e Arquitetura)

Define o contrato técnico, valida criticamente a stack/arquitetura e congela as regras de negócio **antes** da primeira linha de código.

---

## Fluxo Obrigatório

1. **Entender o Problema e Restrições Reais (Perguntas curtas se faltar informação):**
   - Qual problema o projeto resolve e o que está **fora de escopo** na v1?
   - Quais são as **regras de negócio principais** (`RN-01`, `RN-02`, ...)?
   - Quais são as **restrições práticas** do cenário (hardware/GPU local, custo, manutenção solo, prazo, stacks que o usuário já domina ou quer aprender)?
   - Tem interface Web/UI (ativa `browser-testing`)? Usa múltiplos idiomas (ativa `i18n`)?

2. **Validação Crítica de Stack, Arquitetura e Padrões (Obrigatório antes de codar):**
   - **Nunca aceite a primeira stack no automático** nem empurre frameworks pesados "da moda" sem justificativa real.
   - Apresente **2 a 3 opções concretas** com prós, contras, custo de manutenção e aderência às restrições — **incluindo sempre 1 opção minimalista/pragmática** (ex.: biblioteca padrão / menos camadas).
   - **Projetos novos:** avalie e proponha a arquitetura mais adequada ao tipo de projeto, usando como base padrão **Vertical Slice Architecture + Functional Core / Imperative Shell** (`rules/arquitetura.md`), explicando por que faz sentido (ou quando adaptar, ex.: scripts/CLIs simples, pipelines de dados, LLM local).
   - **Projetos existentes:** documente a arquitetura atual sem forçar migração.
   - **Padrão de código do projeto:** confirme que código, nomes de arquivos, funções, classes, variáveis, migrations, tabelas/colunas de banco e comentários serão sempre em **inglês** (com comentários objetivos em inglês em blocos complexos).
   - **Discordância honesta:** se a ideia inicial de stack ou arquitetura do usuário trouxer complexidade desnecessária ou risco técnico, aponte claramente e deixe a decisão final com o usuário.

3. **Consultar Aprendizados Prévios:**
   - Busque em `knowledge/padroes/`, `knowledge/bugs/` e `knowledge/estudos/` se existem lições relevantes para o tipo de projeto ou stack escolhida e cite-as na recomendação.

4. **Gerar os Arquivos do Harness Local do Projeto (após aprovação da stack e regras):**
   - `PROJECT_CONTEXT.md` (a partir de `templates/PROJECT_CONTEXT.md`) — stack aprovada, arquitetura, mapa de pastas, comandos executáveis, i18n, padrão inglês e regras locais.
   - `harness.config.json` (a partir de `templates/harness.config.json`) — comandos determinísticos de `lint`, `typecheck`, `test_unit`, `build` e `i18n`.
   - `docs/BUSINESS_RULES.md` (a partir de `templates/BUSINESS_RULES.md`) — regras de negócio numeradas (`RN-XX`) e fluxos críticos para E2E.
   - `CHANGELOG.md` inicial (`v0.0.0 — Unreleased`) se for projeto novo com versionamento SemVer.

5. **Confirmar com o Usuário antes de iniciar `orchestration` / `development`.**
