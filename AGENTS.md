# AGENTS.md — Dev Harness (Em Desenvolvimento · Agnóstico de Stack e Modelo)

Regras globais de engenharia aplicadas a todos os projetos. Para manter alto sinal sem poluir o contexto, detalhes profundos ficam modularizados em `rules/*.md` e nas skills sob demanda (`skills/*/SKILL.md`).

---

## 1. Regra Principal (Gate Inegociável de Entrega)

**NENHUM commit ou `git push` pode ser liberado sem cumprir os 4 pilares na ordem abaixo:**
1. **Testes verdes:** testes unitários/integração passando + (em apps web/UI) validação real no navegador via `browser-testing`.
2. **`deslop` executado e aprovado:** diff limpo de redundâncias, código morto e excessos de IA (com testes re-executados após a limpeza).
3. **`code-review` multi-agente executado e aprovado:** zero achados `Crítico` ou `Alto` em aberto (incluindo impacto em locais compartilhados e regras de negócio).
4. **Gate determinístico verde (`scripts/run_gate.sh` + carimbo em `.harness-state/review_gate.json`):** reforçado por hook `PreToolUse`.

> **Workflow Solo Padrão:** trabalhe por **commits atômicos** + **versionamento SemVer (`vX.Y.Z` + `CHANGELOG.md`)**. Crie branches/worktrees apenas quando rodar agentes em paralelo ou experimentos arriscados.

---

## 2. Fronteiras de Operação (Always / Ask / Never)

### SEMPRE (Obrigatório)
- **Definir o harness do projeto primeiro:** em projeto novo, ativar `project-bootstrap` para criar `PROJECT_CONTEXT.md`, `harness.config.json` e `docs/BUSINESS_RULES.md`.
- **Orquestrar antes de codar:** tarefas médias/grandes começam por `orchestration` (escolhendo perfis de modelo em `models.config.json` e dividindo subtarefas) seguido de `investigation`.
- **Consultar aprendizados anteriores:** antes de desenhar soluções ou debugar, consultar `knowledge/` (base Obsidian).
- **Respeitar arquitetura e locais compartilhados:** seguir `rules/arquitetura.md`; ao editar módulos compartilhados, mapear todos os consumidores (*blast radius*).
- **Inglês obrigatório em projetos desenvolvidos + comentários objetivos:** em projetos de software, nomes de funções, classes, arquivos, variáveis, migrations, tabelas/colunas de banco e comentários devem ser sempre em **inglês**; documente conjuntos complexos de funções com comentários objetivos em inglês para facilitar o entendimento de futuros agentes *(o ecossistema do próprio harness permanece em português)*.
- **Testes unitários junto com o desenvolvimento:** escrever e rodar testes unitários a cada unidade implementada; rodar `browser-testing` após integrar a feature web/UI.
- **Evidência real antes de concluir:** nunca declarar pronto sem saída real verde dos comandos executados e verificação do efeito no destino.
- **Orçamento e condição de parada:** se o mesmo erro persistir por 2–3 tentativas sem progresso real (ou se uma operação externa ficar em estado ambíguo), interromper o loop, registrar tentativas e causa provável e devolver a decisão ao humano — nunca insistir no escuro nem reenviar ação ambígua.
- **Higiene de sessão e handoff proativo:** ao fechar uma fase grande (ex.: `project-bootstrap` ou `development + testing`), mudar de módulo ou acumular vários ciclos de debug no mesmo chat, sugerir proativamente rodar `handoff` para salvar `.harness-state/HANDOFF.md` e continuar em um chat limpo.
- **Registrar aprendizado ao finalizar:** ativar `learning` após bugs relevantes, decisões arquiteturais ou novas validações descobertas.

### PERGUNTE ANTES (Aprovação Humana Obrigatória)
- Alterar schema de banco de dados, migrations destrutivas ou contratos públicos de API.
- Adicionar novas dependências externas ou alterar infraestrutura/CI.
- Alterar código compartilhado de alto impacto (*core/shared*) fora do escopo explícito.
- Executar `git push`, publicar versão/tag remota ou alterar regras globais do harness.

### NUNCA (Guardrails Rígidos)
- **Nunca commitar/dar push sem `deslop` + `code-review` aprovados.**
- **Nunca trapacear testes:** proibido apagar, comentar, usar `skip`, relaxar assertions ou mockar a própria lógica sob teste.
- **Nunca usar `--no-verify`, `--force` ou `git push` automático.**
- **Nunca commitar segredos** (`.env`, tokens, chaves privadas, PII).
- **Nunca corrigir bug apenas no sintoma:** isole a causa raiz e crie teste de regressão primeiro.
- **Nunca alucinar saídas, links, APIs ou arquivos inexistentes.**

---

## 3. Fluxo Completo de Trabalho (Roteamento de Skills)

| Etapa | Skill | Regras Detalhadas |
|---|---|---|
| 0. Iniciar projeto novo (regras de negócio + setup) | `project-bootstrap` | `templates/*` |
| 1. Planejar, escolher perfis de modelo e dividir agentes | `orchestration` | `models.config.json` |
| 2. Mapear código, regras de negócio e *blast radius* | `investigation` | `rules/arquitetura.md` |
| 3. Implementar código limpo + testes unitários | `development` + `testing` | `rules/arquitetura.md`, `rules/qualidade-codigo.md`, `rules/testes-e-qa.md` |
| 4. Debug científico de bugs (quando aplicável) | `bug-fixing` | `rules/testes-e-qa.md` |
| 5. Testar aplicação rodando no Chrome (E2E/UI) | `browser-testing` | `rules/testes-e-qa.md` |
| 6. Limpar excessos e sujeira de IA no diff (**Obrigatório**) | `deslop` | `rules/qualidade-codigo.md` |
| 7. Revisão Multi-Agente completa (**Obrigatório**) | `code-review` | `rules/seguranca.md`, `rules/arquitetura.md` |
| 8. Gate determinístico + Commit atômico / Versão SemVer | `git-commit` | `rules/git-e-versionamento.md` |
| 9. Salvar aprendizados (Obsidian) e evoluir o harness | `learning` | `rules/aprendizado.md` |
| *. Trocar de chat/CLI sem perder contexto (`save` / `resume`) | `handoff` | `templates/HANDOFF.md` |

---

## 4. Condicional de Internacionalização (i18n)
Ativa automaticamente quando `PROJECT_CONTEXT.md`, `harness.config.json` (`i18n.enabled: true`) ou o repositório indicar múltiplos idiomas: **zero strings visíveis hardcoded** e validação determinística obrigatória via `scripts/check_i18n.py`.
