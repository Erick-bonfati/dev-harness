---
name: handoff
description: Use to save a verifiable session handoff (.harness-state/HANDOFF.md) before closing a long or noisy chat, or to resume work from an existing handoff in a fresh chat without context rot.
argument-hint: "[save|resume]"
---

# Handoff (passagem de bastão)

Modo pedido: `$ARGUMENTS`. Se vazio: há trabalho nesta conversa → `save`; conversa recém-iniciada com `.harness-state/HANDOFF.md` → `resume`; ambíguo → pergunte em 1 linha.

## save
1. Destino `<repo>/.harness-state/HANDOFF.md`; `seq` anterior + 1 (ou 1). Se `.harness-state/` for nova, crie nela um `.gitignore` contendo `*`.
2. Colete o estado real: `git status --short`, `git branch --show-current`, `git rev-parse --short HEAD`, e só evidências observadas nesta sessão.
3. Grave no formato de `{{HARNESS_HOME}}/templates/HANDOFF.md`. Sem segredos ou PII.
   `stage`: `bootstrap`, `investigation`, `development`, `testing`, `browser-testing`, `deslop`, `code-review`, `git-commit`, `done`.
   `status`: `ready_for_next_stage`, `blocked_needs_human`, `ambiguous_verify_destination`.
4. Valide: `{{PYTHON}} "{{HARNESS_HOME}}/scripts/check_handoff.py" <caminho>`
5. Só com `PASS`, informe `seq`, `stage`, caminho e: "Abra um chat novo (`/clear`) e mande `/handoff`."

## resume
1. Leia o arquivo e rode o mesmo sensor.
2. Compare `git status` e HEAD com `git_head`. Divergência ou status bloqueado/ambíguo: **avise antes de editar**.
3. Carregue só `PROJECT_CONTEXT.md`, `docs/BUSINESS_RULES.md` e os arquivos do "Próximo Passo Exato".
4. Resuma em 3–5 linhas e prossiga (ou peça a decisão pendente).
