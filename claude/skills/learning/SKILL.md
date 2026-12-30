---
name: learning
description: Use at the end of a non-trivial task, bug fix or milestone to capture durable engineering lessons into the Obsidian-compatible knowledge/ vault and evaluate whether recurring lessons should become permanent harness rules.
---

# Aprendizado Contínuo (Obsidian)

Detalhes em `{{HARNESS_HOME}}/rules/aprendizado.md`. A memória automática do Claude não substitui o vault: lição de engenharia vai para `{{REPO}}/knowledge/`, que é versionado e compartilhado entre ferramentas.

Pastas: `bugs/`, `padroes/`, `validacoes/`, `projetos/`. Arquivo `YYYY-MM-DD-titulo-curto.md`:

```markdown
---
date: YYYY-MM-DD
type: bug | padrao | validacao | projeto
project: <nome>
tags: [harness, <stack>, <dominio>]
promoted_to_rule: false
---

# <Título claro e buscável>

## Contexto
## Descoberta / Causa Raiz
## Solução / Regra Prática
## Como Validar Automaticamente
## Relacionados
- [[outra-nota]]
```

Atualize uma nota existente em vez de duplicar. Sem segredos ou dados pessoais.

**Promoção:** 1ª ocorrência fica só no vault. 2ª (ou risco crítico) → proponha ao usuário uma linha em `{{REPO}}/rules/`, numa skill ou um check determinístico; após aprovação, edite **no repositório**, rode `{{PYTHON}} "{{REPO}}/claude/install.py"` e marque `promoted_to_rule: true`.
