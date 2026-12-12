# AGENTS.md — Harness-Base de Desenvolvimento (Agnóstico de Stack)

Estas são as regras globais de engenharia aplicadas a qualquer projeto. Elas definem **como pensar, estruturar, testar e validar** antes de encerrar qualquer tarefa. Detalhes específicos da stack/comandos de cada repositório vivem no `PROJECT_CONTEXT.md` (ou `AGENTS.md` local) e `harness.config.json` do projeto.

---

## 1. Fronteiras de Operação (Always / Ask / Never)

### SEMPRE (Obrigatório)
- **Investigar antes de editar:** leia os arquivos afetados, contratos, testes existentes e o `PROJECT_CONTEXT.md` antes de alterar código.
- **Respeitar a arquitetura local:** siga os padrões já estabelecidos no repositório antes de propor abstrações novas.
- **Entregar código testado:** toda feature nova ou correção exige testes automatizados cobrindo caminho feliz, bordas e falhas.
- **Evidência real antes de concluir:** só declare uma tarefa pronta após rodar os sensores determinísticos do projeto (lint, typecheck, testes, build) e confirmar saída verde.
- **Comunicação concisa:** reporte mudanças, decisões técnicas e resultados de validação de forma direta, apontando riscos ou lacunas reais sem bajulação.

### PERGUNTE ANTES (Requer aprovação humana)
- Alterar schema de banco de dados, migrações destrutivas ou contratos públicos de API.
- Adicionar novas dependências externas ou alterar ferramentas de build/CI.
- Refatorações amplas fora do escopo pedido.
- Executar `git push`, criar/deletar branches remotas ou alterar regras globais do harness.

### NUNCA (Guardrails Rígidos)
- **Nunca trapacear testes:** proibido apagar, comentar, usar `skip`, relaxar assertions ou mockar a própria lógica sob teste só para ficar verde.
- **Nunca commitar segredos:** proibido incluir chaves de API, senhas, tokens, `.env` ou dados pessoais sensíveis.
- **Nunca dar `git push` automático** nem usar `--force` / `--no-verify` para pular hooks ou gates.
- **Nunca corrigir bug apenas no sintoma:** encontre e corrija a causa raiz.
- **Nunca alucinar comandos ou saídas:** se um comando não existe ou não pôde ser rodado, informe explicitamente.

---

## 2. Princípios de Engenharia e Qualidade

1. **Arquitetura e Design:**
   - Separação clara de responsabilidades (SRP), baixo acoplamento, alta coesão.
   - Prefira simplicidade (KISS) e clareza à abstração prematura.
   - Funções pequenas, nomes expressivos, tratamento explícito de erros (sem `catch` vazio silencioso).
2. **Qualidade de Testes Automatizados:**
   - Teste comportamento observável (entrada → saída / efeito), não detalhes internos frágeis.
   - Cubra: (a) caso nominal, (b) bordas (vazio, nulo, limites, duplicados), (c) erros esperados.
   - Em correção de bug, escreva primeiro um **teste de regressão que reproduza a falha**.
3. **Verificação de Tradução / i18n (Condicional por Projeto):**
   - Ativa automaticamente se `PROJECT_CONTEXT.md`, `harness.config.json` (`i18n`) ou a árvore do repositório indicar internacionalização.
   - Quando ativa: zero texto de interface hardcoded; toda chave nova deve existir em todos os idiomas suportados, preservando placeholders (`{var}`, `%s`, `{{count}}`).
4. **Sensores Determinísticos > Texto:**
   - Estilo, formatação e lint devem ser validados por ferramentas determinísticas do projeto (`scripts/run_gate.sh`), nunca por revisão subjetiva repetitiva.

---

## 3. Fluxo Padrão (Roteamento para Skills)

Ative a skill específica conforme a fase do trabalho (carregamento progressivo):

| Fase / Demanda | Skill |
|---|---|
| Tarefa complexa, múltiplas etapas ou execução paralela | `orquestracao` |
| Entender código, mapear impacto ou planejar antes de mexer | `investigacao` |
| Implementar feature ou refatoração planejada | `desenvolvimento` |
| Criar, auditar ou rodar testes unitários/integração | `testes` |
| Investigar e corrigir bug por causa raiz | `resolucao-bugs` |
| Revisar qualidade do diff com múltiplos agentes especializados | `code-review` |
| Validar gate e criar commits locais atômicos | `git-commit` |

---

## 4. Loop de Evolução do Harness
Sempre que um erro recorrente acontecer (bug repetido, padrão violado, falso positivo), **não corrija só no chat**: registre uma melhoria mínima em `PROJECT_CONTEXT.md`, em uma skill ou no pipeline (`harness.config.json`) para eliminar aquela classe de erro nas próximas execuções.
