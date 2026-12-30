---
name: investigation
description: Use in read-only mode before modifying code - explore an unfamiliar codebase, check past lessons in knowledge/, map architectural boundaries, assess shared-code blast radius, and prepare a technical briefing before implementation or debugging.
---

# Investigação (somente leitura)

**Esta skill nunca edita arquivos.** Em repositório grande, delegue a varredura ao subagente `harness-explorer` (vários em paralelo se as áreas forem independentes) e verifique você os pontos críticos.

1. **Contexto do projeto:** `PROJECT_CONTEXT.md`, `docs/BUSINESS_RULES.md`, `harness.config.json`. Identifique stack, comandos, se há UI web e se i18n está ativo.
2. **Memória:** busque em `{{REPO}}/knowledge/` notas sobre a stack, bugs similares e padrões.
3. **Área alvo e blast radius:** arquivos envolvidos (slice, domínio, I/O, testes, traduções). Se tocar `shared/`, `core/`, `utils/`, componentes base ou tipos globais, liste **todos os consumidores**. Aponte as regras `RN-XX` aplicáveis.
4. **PERGUNTE ANTES:** antecipe mudanças de schema, dependências, contratos públicos ou código compartilhado crítico.

## Briefing de saída
- **Contexto:** stack, comandos, UI/browser e i18n.
- **Regras de negócio:** IDs e restrições.
- **Arquivos + blast radius.**
- **Aprendizados relevantes:** notas em `knowledge/`.
- **Riscos / decisões abertas.**
