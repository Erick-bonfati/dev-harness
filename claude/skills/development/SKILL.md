---
name: development
description: Use when implementing features, refactoring modules or applying planned code changes, following Vertical Slice + Functional Core / Imperative Shell, business rules, conditional i18n, and writing unit tests alongside production code.
---

# Desenvolvimento Limpo e Incremental

Leia conforme necessário: `{{HARNESS_HOME}}/rules/arquitetura.md`, `qualidade-codigo.md`, `seguranca.md`.

**Pré-requisitos:** briefing da `investigation` e itens PERGUNTE ANTES já aprovados.

1. **Desenho antes de codar:** projeto novo → organização por feature, núcleo puro separado do I/O. Projeto existente → padrões do `PROJECT_CONTEXT.md`. Compartilhado → Regra da Terceira Ocorrência e consumidores mapeados.
2. **Ciclo curto:** núcleo puro → borda I/O → UI. A cada unidade ou regra, escreva e rode o teste na hora (skill `testing`). Nomes e comentários em inglês; valide entradas nas fronteiras; nunca `catch` vazio, `any` ou cast forçado.
3. **i18n (se ativo):** zero texto hardcoded; chaves em todos os idiomas com placeholders idênticos.
4. **Transição obrigatória:** lint + typecheck + testes verdes → `browser-testing` (se UI) → `deslop` → `code-review` → `git-commit`.
