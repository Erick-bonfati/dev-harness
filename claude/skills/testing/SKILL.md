---
name: testing
description: Use alongside development or during test audits to design, write and run deterministic unit and integration tests - AAA structure, edge-case and business-rule coverage, real execution evidence, strict anti-cheating guardrails.
---

# Testes Unitários e de Integração (Camada 1)

Detalhes em `{{HARNESS_HOME}}/rules/testes-e-qa.md`.

## Anti-trapaça (inegociável)
- Nunca apague, comente, marque `skip` ou relaxe assertions para ficar verde.
- Nunca mocke a unidade sob teste nem escreva teste tautológico.
- Sempre execute o comando real e leia a saída.

## Matriz mínima por unidade / `RN-XX` (AAA)
1. **Caminho feliz.**
2. **Bordas:** vazio, nulo, zero, negativos, limites, duplicados, datas/fusos, listas com 0/1/N.
3. **Erros:** erro exato e estado não corrompido.
4. **Compartilhado:** contratos usados pelos chamadores.

## Execução e evidência
Teste o Functional Core sem mocks e injete dependências nas fronteiras. Rode o comando de `harness.config.json` e reporte comando, passados/falhos e cenários cobertos. Em web/UI, siga para `browser-testing`.
