# Regras de Testes Automatizados e QA (Unitários + Browser E2E)

Estratégia em duas camadas obrigatórias para garantir que tanto a lógica interna quanto a experiência real do usuário funcionam de verdade.

---

## 1. Ordem Oficial de Execução

1. **Camada 1 — Testes Unitários e Integração (Junto com o Desenvolvimento):**
   - Rodam em milissegundos/segundos enquanto a feature é construída.
   - Focam no **Functional Core** (regras de negócio puras) e nos contratos de integração.
   - Nenhum módulo é considerado "desenvolvido" sem testes unitários passando.

2. **Camada 2 — Testes Automatizados no Navegador / E2E (Logo após Integrar a Feature):**
   - Aplicável a todo projeto com interface Web/Frontend ou fluxo HTTP visível.
   - Usa **Chrome DevTools MCP** (preferencial, quando instalado) ou o **subagente `browser` nativo**.
   - Valida a aplicação rodando de verdade como um usuário real antes do `deslop` e `code-review`.

---

## 2. Regras da Camada 1 (Unitários e Integração)

- **Padrão AAA:** `Arrange` (preparar) → `Act` (executar) → `Assert` (verificar comportamento observável).
- **Matriz mínima por unidade:**
  1. Caminho feliz (nominal).
  2. Bordas (*edge cases*): vazio, nulo, zero, limites, duplicados, datas/fusos.
  3. Erros esperados (verificar tipo/mensagem de erro e que o estado não corrompeu).
- **Determinismo:** zero dependência de internet real, ordem de execução ou `sleep` arbitrário.
- **Trava Anti-Trapaça (Rígida):**
  - Proibido apagar, comentar, marcar `skip` ou enfraquecer assertions para ficar verde.
  - Proibido mockar a própria função/classe sob teste.
  - Proibido declarar sucesso sem executar o comando real e observar saída verde.

---

## 3. Regras da Camada 2 (Testes no Navegador — Chrome DevTools / Browser)

Sempre que a tarefa alterar UI, rotas web, formulários, autenticação ou integrações frontend-backend:

1. **Subir o servidor local** (dev/preview) e abrir a URL real no navegador (nunca substituir por `curl` para validar UI).
2. **Exercitar 100% dos fluxos construídos na tarefa:** cliques, preenchimento de formulários, navegação, validações de erro, recarregamento de página (persistência).
3. **Inspeção Técnica Obrigatória (DevTools):**
   - **Console:** **zero erros** não tratados (`console.error`, uncaught exceptions, React/hydration errors).
   - **Network:** **zero requisições falhando** inesperadamente (4xx/5xx não previstos pelo teste de erro).
   - **Visual / Responsividade:** checar layout sem sobreposição, texto cortado ou overflow horizontal (desktop e mobile quando aplicável).
4. **Registrar evidência:** listar os cenários testados, status do Console/Network e eventuais screenshots de evidência.
