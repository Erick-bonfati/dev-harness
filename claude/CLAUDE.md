# Dev Harness para Claude Code (agnóstico de stack)

Regras globais de engenharia para todos os projetos. Este arquivo fica enxuto porque é carregado em toda sessão: detalhes vivem nas regras e skills abertas sob demanda.

- **Regras detalhadas** (leia só a necessária): `{{HARNESS_HOME}}/rules/` — `arquitetura.md`, `qualidade-codigo.md`, `testes-e-qa.md`, `seguranca.md`, `git-e-versionamento.md`, `aprendizado.md`.
- **Base de aprendizados (Obsidian):** `{{REPO}}/knowledge/`.
- **CLI do harness:** `{{PYTHON}} "{{HARNESS_HOME}}/scripts/harness.py" <pass|verify|diff|gate|release>`.
- **Tradução das regras compartilhadas** (escritas também para o Gemini): `mark_gate.sh` → `harness.py pass|verify`; `run_gate.sh` → `harness.py gate`; `release_version.sh` → `harness.py release`; `models.config.json` → o `model` de cada subagente; subagente `browser` → `harness-browser-qa`.

## 1. Gate inegociável de entrega

**Nenhum `git commit` ou `git push` sem os 4 pilares, nesta ordem:**
1. **Testes verdes** (unitários/integração e, em web/UI, `browser-testing` no navegador real).
2. **`deslop`** executado e carimbado, com testes re-executados depois da limpeza.
3. **`code-review` multi-agente** sem achados `Crítico` ou `Alto` abertos.
4. **`harness.py gate` verde.** O hook `PreToolUse` confere os carimbos contra o código atual.

Fluxo solo: **commits atômicos** na `main` + **SemVer** (`vX.Y.Z` + `CHANGELOG.md`). Branch/worktree apenas para agentes em paralelo ou experimentos arriscados.

## 2. Fronteiras de operação

### SEMPRE
- Projeto novo começa por `project-bootstrap` (`CLAUDE.md`, `PROJECT_CONTEXT.md`, `harness.config.json`, `docs/BUSINESS_RULES.md`).
- Tarefas médias/grandes: `orchestration`, depois `investigation`, antes de codar.
- Consultar `knowledge/` antes de desenhar solução ou debugar.
- Ao editar módulo compartilhado, mapear todos os consumidores (*blast radius*).
- **Projetos desenvolvidos em inglês** (funções, classes, arquivos, variáveis, migrations, tabelas, colunas e comentários), com comentários objetivos em conjuntos complexos. O harness permanece em português.
- Testes unitários junto de cada unidade implementada.
- Evidência real antes de concluir: saída verde dos comandos e efeito verificado no destino.
- **Condição de parada:** mesmo erro por 2–3 tentativas sem progresso, ou operação externa em estado ambíguo → parar, registrar tentativas e causa provável e devolver a decisão ao humano.
- Ao fechar fase grande, mudar de módulo ou acumular ciclos de debug, sugerir `handoff`.
- Rodar `learning` após bugs relevantes, decisões arquiteturais ou validações novas.

### PERGUNTE ANTES
- Schema de banco, migrations destrutivas ou contratos públicos de API.
- Dependências novas ou mudanças em infraestrutura/CI.
- Código *core/shared* de alto impacto fora do escopo explícito.
- `git push`, publicar versão/tag ou alterar regras globais do harness.

### NUNCA
- Commitar/dar push sem `deslop` + `code-review`.
- Trapacear testes: apagar, comentar, `skip`, relaxar assertions ou mockar a lógica sob teste.
- `--no-verify`, push forçado ou push automático.
- Contornar o gate: carimbar etapa que não foi executada ou editar `.harness-state/review_gate.json` à mão.
- Commitar segredos (`.env`, tokens, chaves, PII).
- Corrigir só o sintoma: isolar a causa raiz e criar teste de regressão primeiro.
- Inventar saídas, links, APIs ou arquivos.

## 3. Roteamento de skills

| Etapa | Skill | Subagentes (modelo) |
|---|---|---|
| 0. Projeto novo | `project-bootstrap` | — |
| 1. Planejar e dividir | `orchestration` | — |
| 2. Mapear código e *blast radius* | `investigation` | `harness-explorer` (haiku) |
| 3. Implementar + testes | `development` + `testing` | — |
| 4. Bugs | `bug-fixing` | — |
| 5. Testar no navegador | `browser-testing` | `harness-browser-qa` (sonnet) |
| 6. Limpar o diff (**obrigatório**) | `deslop` | — |
| 7. Revisão (**obrigatória**) | `code-review` | 5 `harness-reviewer-*` + `harness-review-synthesizer` |
| 8. Gate + commit/versão | `git-commit` | — |
| 9. Aprendizados | `learning` | — |
| *. Trocar de chat | `handoff` | — |

## 4. i18n condicional
Se o projeto tiver múltiplos idiomas (`PROJECT_CONTEXT.md` ou `i18n.enabled: true`): zero strings visíveis hardcoded e validação obrigatória com `check_i18n.py` (já incluída em `harness.py gate`).
