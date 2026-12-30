---
name: code-review
description: MANDATORY pre-commit multi-agent code review of the dev-harness. Runs specialized parallel reviewer subagents (architecture and blast radius, logic and business rules, security, tests/reliability/performance, i18n/contracts) plus a synthesizer that removes false positives, then stamps the review gate. Also use when the user asks for a code review.
---

# Code Review Multi-Agente (obrigatório)

## 1. Pré-requisitos
1. `deslop` feito e sensores verdes (`harness.py gate` quando houver `harness.config.json`).
2. Gere o diff para os revisores (inclui arquivos novos):
   ```bash
   {{PYTHON}} "{{HARNESS_HOME}}/scripts/harness.py" diff .
   ```

## 2. Revisores em paralelo
Dispare **numa única mensagem** apenas os relevantes ao diff:

| Subagente | Quando |
|---|---|
| `harness-reviewer-architecture` | mudança estrutural ou em código compartilhado |
| `harness-reviewer-logic` | qualquer mudança de comportamento |
| `harness-reviewer-security` | entrada externa, auth, dados, I/O, dependências |
| `harness-reviewer-tests` | código de produção ou testes |
| `harness-reviewer-contracts` | i18n ativo, API, tipos exportados, schema |

Cada prompt leva o caminho absoluto de `.harness-state/review.diff`, a raiz do repositório, o objetivo da tarefa e as `RN-XX` aplicáveis. Não passe a sua própria opinião sobre o código: o revisor precisa olhar sem o seu viés. Se o diff não tiver código executável (só documentação), um único `harness-reviewer-logic` basta.

## 3. Síntese
Envie os pareceres ao `harness-review-synthesizer`, que confere cada achado no código real, deduplica e classifica:
- `Crítico` (**bloqueia**): bug real, vulnerabilidade, regressão em compartilhado, regra de negócio quebrada, teste fraudado.
- `Alto` (**bloqueia**): violação arquitetural séria, fluxo crítico sem teste, texto hardcoded com i18n ativo.
- `Médio`: recomenda-se corrigir ou registrar.

## 4. Carimbo
- Há `Crítico`/`Alto`: reporte arquivo/linha/fix, corrija, re-teste, refaça `deslop` e o review.
- Zero `Crítico` e `Alto`: declare `APROVADO` e carimbe **os dois** (se você editou algo após o `deslop`, rode-o de novo antes):
  ```bash
  {{PYTHON}} "{{HARNESS_HOME}}/scripts/harness.py" pass code-review .
  ```
