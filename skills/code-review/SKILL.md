---
name: code-review
description: >-
  MANDATORY pre-commit multi-agent code review skill. Spawns 5 specialized
  parallel reviewer agents (architecture & shared blast radius, logic/bugs &
  business rules, security, tests/reliability/perf, i18n/contracts) plus a
  synthesizer/validator pass to eliminate false positives, and stamps the
  deterministic review gate on approval.
---

# Skill: Code Review Multi-Agente (Obrigatório Pré-Commit)

**Regra Principal:** nenhum commit/push pode ser liberado sem `deslop` + `code-review` aprovados no diff atual.

Esta skill divide a revisão em **5 revisores especializados em paralelo** (evitando diluição de contexto) seguidos por **1 Sintetizador/Validador** que elimina falsos positivos e ruído.

Consulte as rubricas completas em [reviewer-rubrics.md](./references/reviewer-rubrics.md) e o roteamento de modelos em `models.config.json`.

---

## 1. Pré-requisitos Obrigatórios
1. O diff já deve ter passado por **`deslop`** e pelos **sensores determinísticos** (linter, typecheck, testes). Revisores de IA **não** perdem tempo com formatação coberta por linter.
2. Obtenha o diff real (`git diff` + arquivos novos da tarefa) e carregue `PROJECT_CONTEXT.md` e `docs/BUSINESS_RULES.md` (se existirem).

---

## 2. Roteamento dos 5 Revisores Paralelos
Acione apenas os revisores relevantes ao diff usando os perfis de `models.config.json`:
1. **Arquitetura, Design & *Blast Radius* (`architecture_reasoning`):** estrutura, fronteiras, **impacto em locais compartilhados (`shared/`/`core/`/utils/tipos globais)** e violações de `rules/arquitetura.md`.
2. **Lógica, Bugs & Regras de Negócio (`architecture_reasoning`):** edge cases, nulos, concorrência, regressões e conformidade com `docs/BUSINESS_RULES.md` (`RN-XX`).
3. **Segurança (`architecture_reasoning`):** checklist OWASP de `rules/seguranca.md` (injeção, auth/authz, IDOR, segredos, validação de entrada).
4. **Testes, Confiabilidade & Performance (`research_fast`):** qualidade real dos testes (anti-trapaça, bordas, cobertura de UI/browser se aplicável), tratamento de erros, leaks e N+1.
5. **i18n & Contratos Públicos (`research_fast`):** strings hardcoded, paridade de traduções (se i18n ativo) e breaking changes de API/tipos/schema.

Dispare os revisores selecionados **em paralelo** (subagentes `research` em modo somente leitura), cada um recebendo **apenas a sua rubrica** de [reviewer-rubrics.md](./references/reviewer-rubrics.md), o diff relevante e a instrução rígida: *"Na dúvida, não comente. Só reporte achados verificáveis com arquivo e linha exatos."*

---

## 3. Sintetizador e Validador de Hipóteses (`architecture_reasoning`)
Ao receber os pareceres:
1. **Validar cada hipótese no código real:** confirme se o bug ou falha realmente existe (cheque linhas adjacentes e chamadores) e descarte falsos positivos.
2. **Deduplicar** achados repetidos entre revisores.
3. **Classificar severidade:**
   - `Crítico` — **BLOQUEIA commit** (bug real, vulnerabilidade, regressão em código compartilhado, quebra de regra de negócio ou teste fraudado).
   - `Alto` — **BLOQUEIA commit** (violação arquitetural séria, falta de teste em fluxo crítico, texto hardcoded com i18n ativo).
   - `Médio` — melhoria relevante (não bloqueia, mas recomenda-se corrigir ou registrar).

---

## 4. Aprovação e Carimbo do Gate Determinístico
- **Se houver qualquer `Crítico` ou `Alto`:** reporte com arquivo/linha/impacto/fix, corrija o código, re-rode testes + `deslop` e re-valide o `code-review`.
- **Se ZERO `Crítico` e ZERO `Alto`:** emita `APROVADO` e carimbe o gate:
  ```bash
  /home/erick/.gemini/antigravity/scratch/dev-harness/scripts/mark_gate.sh pass code-review .
  ```
- Só após `deslop` + `code-review` carimbados o `git-commit` será liberado pelo hook.
