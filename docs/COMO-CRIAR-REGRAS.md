# Como Criar e Evoluir Regras de Desenvolvimento

Este guia explica **como escrever regras que a IA realmente obedece** — sem cair na armadilha de criar documentos gigantes que viram ruído na janela de contexto.

---

## 1. O Teste de Qualidade de uma Regra

Antes de adicionar qualquer regra nova, faça 3 perguntas:

1. **Ela é verificável?**
   - Ruim: *"Escreva código performático e limpo."* (Subjetivo demais — não muda o comportamento do modelo.)
   - Bom: *"Nunca execute consultas de banco dentro de loops (`for`/`map`); carregue em lote (batch/join)."* (Objetivo e verificável no diff.)
2. **Uma ferramenta determinística consegue checar isso?**
   - Se um linter, formatter ou typechecker pega o erro (ex.: ponto e vírgula, imports não usados, tipagem), **coloque no linter e no `harness.config.json`**, não em texto no `AGENTS.md`.
   - Use regras de texto para **decisões de arquitetura, limites de segurança e critérios de domínio**.
3. **Ela precisa carregar SEMPRE ou só em tarefas específicas?**
   - **Sempre ativa (`AGENTS.md` global ou do projeto):** regras universais e curtas (guardrails, fronteiras Always/Ask/Never, comandos principais). Mantenha abaixo de ~120 linhas.
   - **Sob demanda (`skills/<nome>/SKILL.md`):** checklists extensos, runbooks passo a passo, fluxos de review ou debug. Assim o modelo não desperdiça contexto à toa.

---

## 2. Anatomia de uma Boa Regra (Template)

Use sempre esta estrutura curta de 3 partes:

```markdown
### [Categoria] — Título curto
- **Regra:** <O que SEMPRE fazer ou NUNCA fazer, em 1 frase objetiva>
- **Por quê (opcional, 1 linha):** <Qual falha real isso evita>
- **Verificação:** <Como provar que foi cumprida — comando ou critério no diff>
```

### Exemplo prático (bom vs. ruim)

- **Ruim:** *"Tenha cuidado com traduções no frontend."*
- **Bom:**
  - **Regra:** Nunca coloque strings visíveis ao usuário diretamente em componentes; use a função `t('namespace.chave')` e adicione a chave em todos os arquivos de `src/locales/*.json`.
  - **Por quê:** Evita telas misturando português e inglês em produção.
  - **Verificação:** Rodar `python3 scripts/check_i18n.py src/locales` com saída `OK`.

---

## 3. Regra de Ouro de Evolução (Não invente regras no vazio)

1. Comece com o núcleo enxuto em `AGENTS.md` + `templates/PROJECT_CONTEXT.md`.
2. Trabalhe em um projeto real.
3. Toda vez que a IA cometer um erro que você teve que corrigir manualmente, classifique a causa:
   - **Faltou contexto do projeto?** → 1 linha em `PROJECT_CONTEXT.md`.
   - **Faltou trava mecânica?** → 1 comando em `harness.config.json` / linter / teste.
   - **Faltou passo no processo?** → ajuste na `SKILL.md` correspondente.
4. Revise mensalmente e **apague regras obsoletas** — um harness bom é podado regularmente para manter sinal alto.
