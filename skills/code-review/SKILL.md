---
name: code-review
description: >-
  Use this skill to perform a high-signal, multi-agent code review on a git diff
  or set of changed files. Spawns specialized parallel reviewer agents
  (architecture, logic/bugs, security, tests/reliability, i18n/contracts) and
  runs a synthesizer/validator pass to eliminate noise and false positives.
---

# Skill: Code Review Multi-Agente

Baseada em boas práticas de revisão multi-agente: em vez de pedir para um único prompt "revisar tudo" (o que dilui atenção e gera falsos positivos), esta skill divide o diff em **dimensões especializadas executadas em paralelo** e passa os achados por um **Sintetizador/Validador**.

Consulte as rubricas completas em [reviewer-rubrics.md](./references/reviewer-rubrics.md).

---

## 1. Pré-checagem Determinística (Não desperdice IA com estilo)
- Antes de acionar revisores de IA, garanta que o **linter e typechecker** do projeto rodaram.
- Revisores de IA **NÃO** comentam formatação, espaçamento ou nitpicks subjetivos cobertos por linter.

---

## 2. Roteamento Inteligente do Diff
1. Obtenha o diff exato (`git diff` ou `git diff --staged` ou `git diff main...HEAD`) e a lista de arquivos alterados (`git status --short`).
2. Carregue `PROJECT_CONTEXT.md` (se existir) para saber arquitetura e se **i18n** está ativo.
3. Decida quais dos **5 Revisores Especializados** precisam rodar (economize tokens pulando irrelevantes — ex.: mudança puramente em docs não precisa de Segurança):
   - **Revisor 1 — Arquitetura & Design** (sempre que houver código novo/refatorado)
   - **Revisor 2 — Lógica, Bugs & Edge Cases** (sempre que houver alteração de lógica)
   - **Revisor 3 — Segurança** (sempre que tocar entrada de usuário, auth, banco, rede, arquivos, configs ou dependências)
   - **Revisor 4 — Testes, Performance & Confiabilidade** (sempre que houver código de produção ou testes)
   - **Revisor 5 — Tradução (i18n) & Contratos** (sempre que o projeto usar i18n OU alterar UI/contratos de API)

---

## 3. Execução Paralela dos Revisores
Dispare os revisores selecionados **em paralelo** (usando subagentes `research` em modo somente leitura, ou agentes paralelos no seu runtime), passando para cada um:
- Apenas a sua **rubrica específica** de [reviewer-rubrics.md](./references/reviewer-rubrics.md),
- O diff relevante + contexto local necessário,
- Regra rígida anti-ruído: **"Só reporte achados de alta confiança com arquivo e linha exatos. Na dúvida, NÃO comente."**

---

## 4. Camada Sintetizadora e Validadora (Anti-Alucinação)
Após receber os pareceres dos revisores, atue como **Sintetizador/Validador**:
1. **Validar hipóteses:** para cada bug ou falha apontada, verifique no código real se o problema realmente existe (ex.: confira se uma validação de nulo não já existe 3 linhas acima ou no chamador). Descarte qualquer falso positivo.
2. **Deduplicar:** agrupe achados sobrepostos de revisores diferentes em um único item claro.
3. **Classificar severidade:**
   - `Crítico` (bloqueia commit: bug real, vulnerabilidade de segurança, perda de dados, quebra de contrato ou teste fraudado)
   - `Alto` (deve corrigir antes de finalizar: falha de arquitetura grave, falta de teste em fluxo crítico, erro de i18n/hardcoded)
   - `Médio` (melhoria relevante de manutenibilidade/performance)
   - *(Descarte nitpicks irrelevantes.)*

---

## 5. Formato do Relatório Final

```markdown
## Veredito do Code Review: [APROVADO | APROVADO COM RESSALVAS | BLOQUEADO]

- **Revisores acionados:** <lista>
- **Resumo:** X Críticos | Y Altos | Z Médios

### Achados Bloqueantes (`Crítico` / `Alto`)
1. **[Crítico | Segurança]** `caminho/arquivo:linha` — Descrição objetiva do problema + impacto real + correção sugerida.

### Melhorias Recomendadas (`Médio`)
1. **[Médio | Arquitetura]** `caminho/arquivo:linha` — Descrição concisa.
```
