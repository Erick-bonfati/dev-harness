# BUSINESS_RULES.md — Regras de Negócio do Projeto

> Criado na etapa `bootstrap-projeto` antes de escrever a primeira linha de código.
> Serve como fonte da verdade para `desenvolvimento`, `testes` e `code-review`.

---

## 1. Visão do Produto
- **Problema que resolve:** `<descreva em 2-3 frases>`
- **Público / Usuário principal:** `<quem usa>`
- **Fora de escopo (v1):** `<o que NÃO vamos construir agora>`

---

## 2. Regras de Negócio (Numeradas e Verificáveis)
> Use IDs (`RN-01`, `RN-02`...) para referenciar nos testes e no code review.

- **RN-01:** `<ex.: Um pedido não pode ser finalizado com valor total <= 0>`
- **RN-02:** `<ex.: Apenas o dono do recurso pode editar ou excluir um registro>`
- **RN-03:** `<ex.: ...>`

---

## 3. Fluxos Críticos (Alvo Obrigatório de Testes E2E no Browser)
1. **Fluxo 1 — `<Nome>`:** `<Entrada -> Ações do usuário -> Resultado esperado>`
2. **Fluxo 2 — `<Nome>`:** `<Entrada -> Ações do usuário -> Resultado esperado>`

---

## 4. Critérios de Aceitação e Restrições
- **Performance / SLA:** `<ex.: carregamento inicial < 2s>`
- **Segurança / Privacidade:** `<ex.: dados sensíveis nunca expostos na UI/logs>`
- **Idiomas (i18n):** `<ex.: apenas pt-BR / ou pt-BR + en-US>`
