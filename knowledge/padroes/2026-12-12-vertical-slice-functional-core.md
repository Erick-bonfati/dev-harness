---
date: 2026-12-12
type: padrao
project: dev-harness
tags: [harness, arquitetura, vertical-slice, functional-core, ai-agents]
promoted_to_rule: true
---

# Vertical Slice + Functional Core / Imperative Shell para Agentes de IA

## Contexto
Pesquisa inicial para definir o padrão arquitetural base da skill `development` no `dev-harness` em desenvolvimento (agnóstico de linguagem/stack).

## Descoberta / Causa Raiz
Arquiteturas com excesso de camadas horizontais separadas (ex.: Clean Architecture tradicional espalhando 1 feature em 6 pastas técnicas) aumentam muito o número de arquivos que a IA precisa ler, causando *context rot* e erros de integração.

## Solução / Regra Prática
Para projetos novos, combinar:
1. **Vertical Slice Architecture:** agrupar código por feature/caso de uso para manter o contexto localizado.
2. **Functional Core / Imperative Shell:** manter regras de negócio em funções puras sem I/O (testes unitários triviais e sem mocks frágeis) e deixar framework/DB/HTTP numa casca fina externa.
3. **Regra da Terceira Ocorrência:** só mover código para `shared/` quando houver 3 usos reais e idênticos, reduzindo *blast radius*.

## Como Validar Automaticamente
- Revisão pelo **Revisor 1 (Arquitetura & Blast Radius)** no `code-review` multi-agente.
- Testes unitários do núcleo puro rodando sem depender de rede ou banco.

## Relacionados
- `rules/arquitetura.md`
