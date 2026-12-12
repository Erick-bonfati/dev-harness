# AGENTS.md — Dev Harness v2 (Agnóstico de Stack e Modelo)

Regras globais de engenharia aplicadas a todos os projetos. Para manter alto sinal sem poluir o contexto, detalhes profundos ficam modularizados em `rules/*.md` e nas skills sob demanda (`skills/*/SKILL.md`).

---

## 1. Regra Principal (Gate Inegociável de Entrega)

**NENHUM commit ou `git push` pode ser liberado sem cumprir os 4 pilares na ordem abaixo:**
1. **Testes verdes:** testes unitários/integração passando + (em apps web/UI) validação real no navegador via `testes-browser`.
2. **`deslop` executado e aprovado:** diff limpo de redundâncias, código morto e excessos de IA (com testes re-executados após a limpeza).
3. **`code-review` multi-agente executado e aprovado:** zero achados `Crítico` ou `Alto` em aberto (incluindo impacto em locais compartilhados e regras de negócio).
4. **Gate determinístico verde (`scripts/run_gate.sh` + carimbo em `.harness-state/review_gate.json`):** reforçado por hook `PreToolUse`.

> **Workflow Solo Padrão:** trabalhe por **commits atômicos** + **versionamento SemVer (`vX.Y.Z` + `CHANGELOG.md`)**. Crie branches/worktrees apenas quando rodar agentes em paralelo ou experimentos arriscados.

---

## 2. Fronteiras de Operação (Always / Ask / Never)

### SEMPRE (Obrigatório)
- **Definir o harness do projeto primeiro:** em projeto novo, ativar `bootstrap-projeto` para criar `PROJECT_CONTEXT.md`, `harness.config.json` e `docs/BUSINESS_RULES.md`.
- **Orquestrar antes de codar:** tarefas médias/grandes começam por `orquestracao` (escolhendo perfis de modelo em `models.config.json` e dividindo subtarefas) seguido de `investigacao`.
- **Consultar aprendizados anteriores:** antes de desenhar soluções ou debugar, consultar `knowledge/` (base Obsidian).
- **Respeitar arquitetura e locais compartilhados:** seguir `rules/arquitetura.md`; ao editar módulos compartilhados, mapear todos os consumidores (*blast radius*).
- **Testes unitários junto com o desenvolvimento:** escrever e rodar testes unitários a cada unidade implementada; rodar `testes-browser` após integrar a feature web/UI.
- **Evidência real antes de concluir:** nunca declarar pronto sem saída real verde dos comandos executados.
- **Registrar aprendizado ao finalizar:** ativar `aprendizado` após bugs relevantes, decisões arquiteturais ou novas validações descobertas.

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
| 0. Iniciar projeto novo (regras de negócio + setup) | `bootstrap-projeto` | `templates/*` |
| 1. Planejar, escolher perfis de modelo e dividir agentes | `orquestracao` | `models.config.json` |
| 2. Mapear código, regras de negócio e *blast radius* | `investigacao` | `rules/arquitetura.md` |
| 3. Implementar código limpo + testes unitários | `desenvolvimento` + `testes` | `rules/arquitetura.md`, `rules/qualidade-codigo.md`, `rules/testes-e-qa.md` |
| 4. Debug científico de bugs (quando aplicável) | `resolucao-bugs` | `rules/testes-e-qa.md` |
| 5. Testar aplicação rodando no Chrome (E2E/UI) | `testes-browser` | `rules/testes-e-qa.md` |
| 6. Limpar excessos e sujeira de IA no diff (**Obrigatório**) | `deslop` | `rules/qualidade-codigo.md` |
| 7. Revisão Multi-Agente completa (**Obrigatório**) | `code-review` | `rules/seguranca.md`, `rules/arquitetura.md` |
| 8. Gate determinístico + Commit atômico / Versão SemVer | `git-commit` | `rules/git-e-versionamento.md` |
| 9. Salvar aprendizados (Obsidian) e evoluir o harness | `aprendizado` | `rules/aprendizado.md` |

---

## 4. Condicional de Internacionalização (i18n)
Ativa automaticamente quando `PROJECT_CONTEXT.md`, `harness.config.json` (`i18n.enabled: true`) ou o repositório indicar múltiplos idiomas: **zero strings visíveis hardcoded** e validação determinística obrigatória via `scripts/check_i18n.py`.
