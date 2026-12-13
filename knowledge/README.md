# Base de Aprendizados — Dev Harness (Obsidian Vault)

Esta pasta é um **Vault pronto para o Obsidian** (Markdown puro com frontmatter YAML, tags e `[[wikilinks]]`).

## Como usar com o Obsidian
- **Opção 1:** Abra diretamente `/home/erick/.gemini/antigravity/scratch/dev-harness/knowledge` como um Vault no Obsidian.
- **Opção 2:** Se você já usa outro Vault pessoal no Obsidian, crie um symlink dessa pasta lá dentro (ex.: `ln -s /home/erick/.gemini/antigravity/scratch/dev-harness/knowledge ~/Obsidian/MeuVault/dev-harness-knowledge`).

## Pastas
- `bugs/` — Causas raiz de bugs não-triviais e como prevenir.
- `padroes/` — Padrões arquiteturais e soluções reutilizáveis que funcionaram bem.
- `validacoes/` — Regras de QA, browser, segurança e i18n descobertas na prática.
- `projetos/` — Retrospectivas e aprendizados consolidados por projeto.
- `estudos/` — Notas estruturadas e idempotentes de PDFs, artigos e aulas (geradas pela skill `study-note`).

## Ciclo de Promoção
- **1ª vez:** registra nota aqui via skill `learning`.
- **2ª vez (ou risco crítico):** promove para regra em `rules/*.md`, `skills/*/SKILL.md` ou sensor determinístico em `scripts/run_gate.sh`.
