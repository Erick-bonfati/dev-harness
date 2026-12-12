---
name: testes
description: >-
  Use this skill alongside development (or during test audits) to design, write,
  and run deterministic unit and integration tests. Enforces AAA structure,
  edge-case and business-rule coverage, real execution evidence, and strict
  anti-cheating guardrails.
---

# Skill: Testes Unitários e de Integração (Camada 1)

Executa **junto com o `desenvolvimento`** para provar cada unidade de regra de negócio rapidamente, antes de subir a aplicação para `testes-browser` (Camada 2).

Consulte `rules/testes-e-qa.md`.

---

## 1. Regras Inegociáveis (Anti-Trapaça)
- **NUNCA** apague, comente, marque `skip`/`xit`/`pytest.mark.skip` ou relaxe assertions para ficar verde.
- **NUNCA** mocke a própria unidade sob teste nem escreva testes tautológicos.
- **SEMPRE** execute o comando real de teste e verifique a saída verde (nunca presuma que passou).

---

## 2. Matriz Mínima de Cobertura (Padrão AAA)
Para cada unidade de domínio / regra `RN-XX` de `docs/BUSINESS_RULES.md`:
1. **Caminho Feliz (Nominal):** entradas válidas produzem exatamente a saída/efeito esperado.
2. **Casos de Borda (*Edge Cases*):** vazio, nulo/undefined, zero, negativos, limites mínimos/máximos, duplicados, datas/fusos, listas com 0/1/N elementos.
3. **Caminhos de Erro:** entradas inválidas, permissão negada, falha de dependência externa — validar o erro exato e garantir que nenhum estado foi corrompido.
4. **Regressão em Código Compartilhado:** se editou `shared/`/`core/`, inclua testes cobrindo os contratos usados pelos chamadores.

---

## 3. Execução e Evidência
1. Prefira testar funções puras do **Functional Core** sem mocks; injete dependências (repositórios, clock, HTTP) nas fronteiras.
2. Rode o comando real definido em `harness.config.json` / `PROJECT_CONTEXT.md`.
3. Reporte: comando exato, total de testes passados/falhos e cenários cobertos.
4. Em projetos web/UI, após finalizar os unitários/integração, encadeie com **`testes-browser`**.
