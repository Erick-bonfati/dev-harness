---
source_id: harness-engineering-trabalho-verificavel
fonte: PDF "Harness engineering: um guia para trabalho verificável com agentes" (6 págs.)
data: 2026-12-13
escopo: dev-harness (em desenvolvimento) e agentes com efeitos externos em produção
revisar_quando: ao fechar a v1.0 do dev-harness ou criar agentes com escrita em APIs/bancos externos
tags:
  - estudo
  - harness
  - verificabilidade
  - idempotencia
---

# Harness Engineering: Trabalho Verificável com Agentes

## Resumo em 3 Bullets
- **Aceite antes da execução e prova no destino:** todo trabalho começa por um contrato verificável (resultado observável, escopo, condição de parada e sensores). *"A ferramenta terminou sem erro"* não prova sucesso — a prova real é conferir o efeito no destino e testar se o próprio sensor detecta falhas conhecidas.
- **Retomada segura e idempotência:** operações com efeitos persistentes exigem estado salvo, **cursor** (onde parou), **chave de idempotência** e **recibo** (ligando operação ao efeito). Se o retorno ficar ambíguo após queda/falha, suspende-se o reenvio automático até consultar o destino.
- **Governança, memória versionada e medição:** definir **orçamento/condição de parada** (parar após erros repetidos sem progresso), salvar memória durável com **fonte, escopo e condição de revisão**, proteger credenciais/permissões no ambiente e avaliar mudanças no harness por **custo por tarefa aceita** (com plano de reversão).

## O que Muda no Meu Harness
- **Já alinhado no `dev-harness` (em desenvolvimento):** contrato em `docs/BUSINESS_RULES.md`, isolamento de escopo por agente, revisão independente (`code-review` + `browser-testing`), permissões em código via hook `pre_tool_guard.py` e promoção de falhas recorrentes via skill `learning`.
- **Novo / Diferença prática incorporada hoje:**
  - Regra global de **orçamento e condição de parada** adicionada ao `AGENTS.md` (interromper loops repetitivos sem progresso e nunca reenviar ação externa em estado ambíguo).
  - Skill `study-note` + sensor `scripts/check_study_note.py` aplicando **memória com fonte/validade**, **idempotência por `source_id`** e **prova no destino**.
- **Reservado para Nível 4 (trabalho/produção):** reconciliação de destino em APIs externas, cursor de eventos para retomada de pipelines longos e benchmark A/B de custo por tarefa aceita / cache frio vs. quente.

## Ações Práticas
- [x] Adicionar regra de orçamento e condição de parada em `AGENTS.md`.
- [x] Criar skill `study-note` com sensor determinístico testado contra falhas deliberadas (`scripts/check_study_note.py`).
- [ ] Aplicar a disciplina de *testar o próprio sensor* sempre que criar uma nova regra crítica ou hook.
- [ ] Antes de ampliar qualquer mudança no harness, registrar a versão anterior + teste de controle para reversão segura.
- [ ] Quando criar um agente com escrita externa (API/banco/e-mail), exigir chave de idempotência, recibo e plano de reversão antes do piloto.
- Relacionado: [[fluxo-contexto-entre-agentes-brain-mcp]] (diagrama de handoff Produto → Engenharia → QA + memória semântica entre tarefas).
