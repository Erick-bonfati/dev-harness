---
name: study-note
description: Use when the user wants to study, summarize, compare or save structured study notes from a PDF, article, video, doc or notes into the Obsidian knowledge/estudos/ vault, with source metadata, validity conditions, idempotency and deterministic verification.
---

# Notas de Estudo Verificáveis

**Destino exclusivo:** `{{REPO}}/knowledge/estudos/<source_id>.md`

- `source_id` em kebab-case, derivado do título/origem. Rodar de novo **atualiza** o mesmo arquivo; nunca crie `-v2` ou cópias.
- Material vazio, ilegível ou sem escopo: pare e pergunte. Nunca invente conteúdo.
- Sensor falhando 2 vezes no mesmo erro: pare e peça decisão.

```markdown
---
source_id: <slug>
fonte: <título, autor/URL ou tipo>
data: YYYY-MM-DD
escopo: <onde se aplica>
revisar_quando: <condição objetiva de revisão>
tags:
  - estudo
  - <tema>
---

# <Título>

## Resumo em 3 Bullets
## O que Muda no Meu Harness
- **Já alinhado:** ...
- **Novo / Diferença prática:** ...
## Ações Práticas
- [ ] ...
```

**Prova no destino (obrigatória):**
```bash
{{PYTHON}} "{{HARNESS_HOME}}/scripts/check_study_note.py" "{{REPO}}/knowledge/estudos/<source_id>.md" "{{REPO}}/knowledge/estudos"
```
Só conclua com `status: "PASS"` e `destination_count: 1`; informe `source_id`, caminho e resultado.
