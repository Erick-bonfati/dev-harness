---
name: browser-testing
description: Use after developing a web feature or fix to test the running application in a real browser - user flows, console errors, failed network requests and visual rendering.
---

# Testes no Navegador (Camada 2)

Detalhes em `{{HARNESS_HOME}}/rules/testes-e-qa.md`.

## Ferramenta (nesta ordem)
1. **Chrome DevTools MCP**, se disponível (instalação: `claude mcp add --scope user chrome-devtools -- npx -y chrome-devtools-mcp@latest`).
2. **Navegador do Claude** (painel do app desktop ou Claude in Chrome).
3. Nenhum disponível: **não aprove a etapa** — informe o bloqueio. `curl` ou ler HTML não testa UI.

Para roteiros longos, delegue ao subagente `harness-browser-qa`, passando URL, cenários e critérios.

## Roteiro
1. Suba o servidor em background (`run_in_background`), espere ficar pronto e anote a URL.
2. Liste os cenários: fluxos novos/alterados + fluxos críticos de `docs/BUSINESS_RULES.md`, com ao menos 1 feliz e 1 de erro.
3. Exercite cliques, formulários, navegação e reload. Verifique **Console** (zero erros), **Network** (zero 4xx/5xx inesperado), **layout** (desktop e mobile) e, com i18n, nenhuma chave crua.
4. Encerre o servidor que você iniciou.

## Relatório
Ferramenta, URL, cenários `PASS`/`FAIL`, Console e Network. Qualquer falha volta para `bug-fixing` antes do `deslop`.
