---
source_id: fluxo-contexto-entre-agentes-brain-mcp
fonte: Diagrama "Como o contexto passa de um agente ao próximo" (Produto / Engenharia / QA + Brain MCP com Ollama local e PostgreSQL + pgvector)
data: 2026-12-13
escopo: arquitetura multi-agente, handoff verificável e memória semântica entre tarefas (Nível 4 / produção)
revisar_quando: ao escalar o dev-harness para busca semântica (MCP/pgvector) ou múltiplos agentes com board de tarefas compartilhado
tags:
  - estudo
  - harness
  - multi-agente
  - handoff
  - memoria-semantica
  - mcp
---

# Como o Contexto Passa de um Agente ao Próximo (Handoff + Brain MCP)

## Resumo em 3 Bullets
- **Ciclo isolado por tarefa (Produto → Engenharia → QA):** cada card nasce com escopo, dono e aceite definidos (**Produto**). **Engenharia** lê o contrato + último `seq`, assume o escopo com *claim*, implementa/testa e entrega artefato + versão + recibo. **QA** valida de forma independente com o contrato original, *diff* bruto, comando e saída bruta dos testes — reexecutando pela entrada real do consumidor e publicando `[VALIDADOR]` com resultado e limite da prova.
- **Publicação seletiva na memória entre tarefas (*Brain MCP*):** só decisões **aprovadas** (com parecer favorável) são indexadas. O dono da Tarefa A submete a decisão junto com **empresa, versão e `seq` do parecer**; um indexador (**Ollama local**) quebra o texto em trechos e gera embeddings, gravados no **PostgreSQL + pgvector** com referência ao texto, empresa, versão e modelo.
- **Recuperação verificada na Tarefa B:** o próximo agente lê o novo card e consulta o *Brain MCP* dentro do escopo autorizado, gerando o vetor da pergunta com o **mesmo modelo e versão** usados na indexação. O `pgvector` filtra por **empresa, acesso e versão** e devolve os trechos e fontes — mas o agente **sempre abre a fonte original** para confirmar se a decisão ainda vale antes de aplicá-la (e QA valida a nova entrega).

## O que Muda no Meu Harness
- **Já alinhado no `dev-harness` (em desenvolvimento · padrão dos 3 chapéus no modo solo):**
  - Mesmo sendo uma pessoa só (você = PO + Dev + QA), os nomes representam **responsabilidades separadas no tempo e no contexto**:
    - **PO / Produto:** você + `project-bootstrap` congelando escopo e aceite em `docs/BUSINESS_RULES.md` antes de codar.
    - **Dev / Engenharia:** agente executor (`development` + `testing`) entregando código + testes + saída bruta.
    - **QA independente:** subagentes em contexto limpo (`code-review` + `browser-testing`) + sensores determinísticos (`run_gate.sh`), validando pelo contrato original, *diff* bruto e entrada real do usuário — sem o viés de quem escreveu.
  - Memória durável entre sessões em `knowledge/` (Obsidian) com fonte, data, escopo e condição de revisão (`study-note` e `learning`).
- **Novo / Diferença prática (arquitetura de escala — Nível 4):**
  - **Só indexar/promover o que foi aprovado com parecer:** evita contaminar a memória futura com tentativas descartadas ou hipóteses não verificadas.
  - **Handoff formal com *claim* e `seq`:** impede que dois agentes assumam o mesmo escopo ao mesmo tempo e garante leitura a partir do estado mais recente.
  - **Busca semântica com filtros rígidos de governança (`Ollama` + `PostgreSQL/pgvector` via MCP):** quando o volume de notas/decisões cresce (especialmente em empresa com múltiplos clientes/projetos), busca por arquivo não basta — mas a busca vetorial precisa obrigatoriamente usar o **mesmo modelo/versão de embedding**, filtrar por **empresa/acesso/versão** e exigir que o agente **abra a fonte** para validar vigência.

## Ações Práticas
- [ ] Manter a disciplina no `dev-harness`: só salvar decisões em `knowledge/` depois de validadas (com evidência/teste) — nunca gravar hipótese não testada na memória durável.
- [ ] Sempre que recuperar uma nota antiga em `knowledge/` em um chat futuro, abrir a nota e conferir `escopo` + `revisar_quando` antes de assumir que ainda vale.
- [ ] Em projetos de trabalho/equipe com muitas decisões ou múltiplos clientes, usar este padrão de referência (**Handoff Produto/Eng/QA + Brain MCP com filtros de empresa/acesso/versão**).
- Relacionado: [[harness-engineering-trabalho-verificavel]] (guia base de contrato, idempotência, cursor, recibo e sensores).
