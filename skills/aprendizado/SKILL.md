---
name: aprendizado
description: >-
  Use this skill at the end of a non-trivial task, bug fix, or project milestone
  to capture durable engineering lessons (bugs, architecture patterns,
  validations) into the Obsidian-compatible knowledge/ vault and evaluate
  whether recurring lessons should be promoted into permanent harness rules.
---

# Skill: Aprendizado Contínuo (Obsidian Vault)

Fecha o ciclo de evolução do harness transformando experiência prática em memória estruturada e reutilizável entre projetos.

Consulte `rules/aprendizado.md`.

---

## 1. Onde Salvar (Vault Compatível com Obsidian)

Diretório padrão: `/home/erick/.gemini/antigravity/scratch/dev-harness/knowledge/` (ou o caminho de Vault Obsidian configurado no ambiente):
- `knowledge/bugs/` — Bugs difíceis, causa raiz, sintomas enganosos e como prevenir.
- `knowledge/padroes/` — Padrões de arquitetura, design ou automação que funcionaram muito bem.
- `knowledge/validacoes/` — Regras de QA, checks de browser/i18n/segurança descobertos na prática.
- `knowledge/projetos/` — Lições consolidadas por projeto/versão.

---

## 2. Template de Nota (Obsidian Markdown)

Use nomes descritivos em kebab-case (`YYYY-MM-DD-titulo-curto.md`):

```markdown
---
date: YYYY-MM-DD
type: bug | padrao | validacao | projeto
project: <nome-do-projeto>
tags: [harness, <stack>, <dominio>]
promoted_to_rule: false
---

# <Título Claro e Buscável>

## Contexto
O que estava sendo feito quando isso surgiu.

## Descoberta / Causa Raiz
O que exatamente aconteceu ou qual padrão resolveu o problema.

## Solução / Regra Prática
O que fazer (ou evitar) nos próximos projetos.

## Como Validar Automaticamente
Existe teste, lint ou check que detecta isso sozinho?

## Relacionados
- [[outra-nota-relevante]]
```

---

## 3. Regra de Promoção para o Harness
Ao registrar a nota, verifique se o mesmo erro ou padrão já apareceu **2 ou mais vezes** (ou envolve risco crítico de segurança/dados):
- Se **NÃO**: mantenha apenas em `knowledge/` (não infle `AGENTS.md`).
- Se **SIM**: proponha ao usuário (`PERGUNTE ANTES` para regras globais) promover a lição para `rules/*.md`, uma `SKILL.md` ou `scripts/run_gate.sh`, e atualize `promoted_to_rule: true` na nota.
