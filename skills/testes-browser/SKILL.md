---
name: testes-browser
description: >-
  Use this skill to run real automated browser/E2E tests against the running web
  application after developing a feature or fix. Uses the Chrome DevTools MCP
  (when installed) or the built-in browser subagent to verify user flows,
  console errors, failed network requests, and visual rendering.
---

# Skill: Testes Automatizados no Navegador (Chrome DevTools MCP / Browser)

Valida **de verdade** tudo o que foi desenvolvido na tarefa atual dentro do navegador real, como um usuário final.

Consulte `rules/testes-e-qa.md` (Camada 2).

---

## 1. Escolha da Ferramenta de Navegação
1. **Preferencial — Chrome DevTools MCP:** se as ferramentas do plugin Chrome DevTools MCP estiverem disponíveis na sessão, use-as diretamente para controlar o Chrome, inspecionar Console, Network, DOM e capturar screenshots.
2. **Fallback Nativo — Subagente `browser`:** se o Chrome DevTools MCP não estiver instalado/ativo, delegue a verificação ao subagente `browser` (modelo do perfil `browser_qa` em `models.config.json`), passando URL local, lista exata de cenários e critérios de aprovação.
3. **Nunca substitua teste de UI por `curl` ou leitura estática de HTML.**

---

## 2. Roteiro Obrigatório de Execução

1. **Preparar o Ambiente:**
   - Inicie o servidor local da aplicação (dev server ou preview build) em background (`IsDaemon: true`), aguarde ficar pronto e anote a URL exata (`http://localhost:<porta>`).
2. **Mapear os Cenários da Tarefa:**
   - Liste todos os fluxos novos ou alterados nesta tarefa + os fluxos críticos de `docs/BUSINESS_RULES.md` que podem ter sofrido regressão.
   - Inclua pelo menos 1 cenário feliz e 1 cenário de validação/erro (ex.: formulário inválido, estado vazio).
3. **Executar no Navegador:**
   - Navegue pelos fluxos clicando, preenchendo inputs, submetendo e recarregando a página (para confirmar persistência quando aplicável).
   - Verifique:
     - **Console:** zero erros não tratados (`console.error`, uncaught exceptions, hydration mismatch).
     - **Network:** zero status `4xx`/`5xx` inesperados nas chamadas de API/assets.
     - **Visual / Layout:** elementos visíveis, sem quebra grosseira, texto cortado ou overflow horizontal (testar viewport desktop e, se responsivo, mobile).
     - **i18n (se ativo):** nenhuma chave crua vazando na tela (ex.: `nav.home` literal) nem texto fora do idioma selecionado.
4. **Encerrar Limpo:**
   - Pare o servidor temporário se foi iniciado apenas para o teste (quando não precisar ficar aberto para o usuário).

---

## 3. Critério de Aprovação e Relatório

A etapa só está **APROVADA** se todos os fluxos passarem com **zero erros de Console e Network inesperados**.

Entregue relatório curto:
- **Ferramenta usada:** Chrome DevTools MCP ou Subagente `browser`
- **URL testada:** `http://localhost:...`
- **Cenários verificados:** lista com `PASS`/`FAIL`
- **Console & Network:** status objetivo
- **Ação corretiva:** se qualquer item falhar, volte para `resolucao-bugs` / `desenvolvimento` antes de seguir para `deslop`.
