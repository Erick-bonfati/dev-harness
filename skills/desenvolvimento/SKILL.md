---
name: desenvolvimento
description: >-
  Use this skill when implementing new features, refactoring existing modules,
  or applying planned code changes while strictly following clean architecture,
  project conventions, error handling, and conditional i18n rules.
---

# Skill: Desenvolvimento Limpo e Incremental

Transforma uma especificação ou plano em código simples, testável e alinhado à arquitetura do repositório.

---

## Pré-requisitos
- Ter feito `investigacao` (ou ter o contexto dos arquivos impactados já lido).
- Se alguma decisão cair em `PERGUNTE ANTES` (schema de banco, nova dependência, quebra de API pública), confirme antes de editar.

---

## Passos de Execução

1. **Definir o desenho mínimo antes de digitar:**
   - Quebre a mudança em unidades pequenas com responsabilidade única.
   - Mantenha a lógica de negócio desacoplada de detalhes de infraestrutura/UI para facilitar testes unitários.
   - Evite abstrações especulativas ("e se um dia precisarmos de...").

2. **Implementar de forma incremental:**
   - Siga rigorosamente nomenclatura, estilo e tratamento de erros do projeto.
   - Valide entradas nas fronteiras do sistema; falhe de forma explícita e informativa (nunca silencie exceções).
   - Evite alterações fora do escopo pedido (*scope creep*).

3. **Checagem condicional de Tradução (i18n):**
   - Se o projeto usar i18n (`PROJECT_CONTEXT.md` ou `harness.config.json`):
     - **Zero strings visíveis ao usuário hardcoded** em código/componentes.
     - Adicione as novas chaves em **todos** os arquivos de idioma suportados, preservando placeholders idênticos.

4. **Auto-checagem imediata:**
   - Rode lint e typecheck do projeto (se configurados).
   - Passe imediatamente para a skill `testes` (não encerre sem testes cobrindo o que foi construído).

---

## Critério de Pronto da Etapa
- Código compila / passa typecheck e lint sem novos avisos.
- Nenhuma dependência desnecessária ou segredo foi introduzido.
- Se i18n estiver ativo, zero strings hardcoded e paridade de chaves verificada.
