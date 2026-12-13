---
date: 2026-12-12
type: projeto
project: offer-hunter-web
tags: [harness, multi-agent, code-review, python, vanilla-js, e2e]
promoted_to_rule: false
---

# Retrospectiva — Primeiro Teste Ponta a Ponta do Dev Harness (`offer-hunter-web`)

## Contexto
Construção completa de uma aplicação web do Harness de Caça de Ofertas (chat NL + filtros + aprovados/descartados transparentes + memória persistente + inbox manual) passando por todas as 9 etapas do `dev-harness` (em desenvolvimento) com agentes paralelos (Backend + Frontend + Browser QA + 4 Revisores de Code Review).

## Descobertas / O que o Harness Pegou de Verdade
1. **Agentes paralelos (Backend + Frontend) exigem semântica explícita de campos ausentes vs. vazios no contrato:**
   - Mesmo congelando o JSON da API em `PROJECT_CONTEXT.md`, o Frontend implementou *sparse overrides* (enviar `"condition": "all"` ou `"region": ""` para limpar um filtro do chat) enquanto o Backend tratou `"all"`/`""` como "manter valor do chat".
   - Os 22 testes iniciais passaram, mas os **Revisores 1, 2 e 4** do `code-review` multi-agente detectaram independentemente essa dessincronização como achado `Alto` e bloquearam o commit até o alinhamento!
2. **Stored DoS em campos aninhados opcionais (`payload["specs"]`):**
   - Os Revisores 2 e 3 identificaram que campos opcionais aninhados copiados sem validação de tipo para persistência (`memory.json`) podiam causar `TypeError` permanente em todas as buscas futuras.
3. **Valor real do `deslop`:**
   - Removeu código morto (`DEFAULT_MEMORY`, `save_memory`, `state.isSearching`, `state.lastData`), deduplicou `createPriceBlock`, tirou ordenação redundante no front e limpou células `[NÃO INFORMADO]` irrelevantes em produtos fora da categoria notebook.
4. **Expiração automática do gate por hash SHA-256 (`mark_gate.sh`):**
   - Após editar o código para corrigir os achados do `code-review`, o carimbo anterior do `deslop` foi invalidado automaticamente pelo fingerprint — garantindo revalidação no estado final real antes do commit.

## Solução / Regra Prática para Próximos Projetos
- Ao congelar contratos de API para desenvolvimento paralelo Backend/Frontend, documentar explicitamente a semântica de **chave omitida vs. `null` vs. string vazia `""`**.
- Sempre validar **também sub-objetos opcionais** (como `specs`) antes de gravar em persistência e manter uma fronteira `try/except Exception` retornando `500 JSON` limpo no servidor HTTP.
- Manter módulos abaixo de ~400–500 linhas (no próximo passo de evolução de `offer-hunter-web`, dividir `core.py` e `app.js` em submódulos menores).

## Como Validar Automaticamente
- Testes unitários de fronteira para `Infinity`, `bool`, `null`, tipos inválidos em objetos aninhados e JSON corrompido em disco.
- Execução obrigatória do `code-review` multi-agente + `mark_gate.sh verify` antes do commit.

## Relacionados
- [[2026-12-12-vertical-slice-functional-core]]
