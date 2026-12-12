---
name: investigacao
description: >-
  Use this skill in read-only mode before modifying code, when exploring an
  unfamiliar codebase, mapping architectural boundaries, assessing change impact,
  or preparing a technical briefing prior to implementation or debugging.
---

# Skill: Investigação e Descoberta (Somente Leitura)

Garante clareza arquitetural antes de qualquer edição. **Esta skill nunca altera arquivos do projeto.**

---

## Passos Obrigatórios

1. **Ler contexto local primeiro:**
   - Procure `PROJECT_CONTEXT.md`, `AGENTS.md`, `harness.config.json` e `README.md` na raiz do repositório.
   - Identifique stack, comandos de teste/lint/build e se o projeto usa **i18n**.

2. **Mapear a área alvo (com precisão, sem carregar o repo inteiro):**
   - Localize os arquivos diretamente ligados à demanda (pontos de entrada, serviços/domínio, persistência, UI, traduções e testes existentes).
   - Trace o fluxo de dados real (quem chama quem, quais contratos/tipos existem, onde ficam validações e tratamento de erros).

3. **Avaliar impacto e riscos:**
   - Quais módulos ou consumidores podem quebrar com a mudança?
   - Existe padrão já consolidado no projeto para esse tipo de tarefa?
   - Há fronteiras `PERGUNTE ANTES` envolvidas (schema de banco, dependências novas, contratos públicos)?

---

## Formato de Saída (Briefing Conciso)

Entregue um resumo enxuto (máx. 1 página) contendo:
- **Contexto do Projeto:** stack, comandos de validação identificados, status de i18n (`ativo`/`inativo`).
- **Arquivos Relevantes:** lista curta com caminho + responsabilidade de cada arquivo.
- **Padrões Locais Observados:** convenções que a implementação deve imitar.
- **Plano de Impacto / Riscos:** o que muda, o que pode ser afetado e quaisquer dúvidas abertas antes de codar.
