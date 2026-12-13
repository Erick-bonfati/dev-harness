---
name: handoff
description: >-
  Use this skill to save a clean, verifiable session handoff
  (.harness-state/HANDOFF.md) before closing a long or noisy chat, or to resume
  work from an existing handoff in a fresh chat/CLI without context rot.
---

# Skill: `handoff` (Passagem de Bastão entre Chats e Agentes)

Elimina *context rot* em sessões longas permitindo fechar um chat poluído e retomar exatamente do ponto verificado em um **chat limpo** (ou outra CLI no futuro), usando um único arquivo de estado em `.harness-state/HANDOFF.md`.

---

## 1. Detecção Automática de Modo (`save` vs. `resume`)

- **Modo `save` (Salvar Handoff):** acione quando o usuário pedir para salvar/gerar handoff **OU** quando o chat atual já tiver histórico de trabalho/implementação/debug e o usuário invocar `/handoff` para encerrar a sessão.
- **Modo `resume` (Retomar Handoff):** acione quando o usuário pedir para retomar/continuar **OU** quando o chat acabou de começar (sem trabalho prévio nesta conversa) e já existir `.harness-state/HANDOFF.md` no projeto.
- Se ficar ambíguo, pergunte em 1 linha se é para **salvar** o estado atual ou **retomar** o último handoff.

---

## 2. Fluxo do Modo `save` (Chat Atual → Arquivo Verificado)

1. **Definir destino e `seq`:**
   - Caminho padrão no projeto ativo: `<repo>/.harness-state/HANDOFF.md` (garanta que `.harness-state/` esteja no `.gitignore` do projeto para não vazar estado temporário no Git).
   - Se já existir um `HANDOFF.md` anterior, leia o `seq` atual e incremente (`seq + 1`); caso contrário, use `seq: 1`.
2. **Coletar Estado Real (Zero Achismo):**
   - Rode `git status --short`, `git branch --show-current` e `git rev-parse --short HEAD` (se for repositório Git).
   - Reúna **somente evidências reais** (comandos executados e resultados observados nesta sessão).
3. **Gravar `.harness-state/HANDOFF.md`:**
   - Siga rigorosamente o formato de `templates/HANDOFF.md`.
   - **Guardrail de segurança:** nunca grave senhas, tokens, API keys, `.env` ou dados pessoais (PII) no handoff.
   - Valores válidos para `stage`: `bootstrap`, `investigation`, `development`, `testing`, `browser-testing`, `deslop`, `code-review`, `git-commit`, `done`.
   - Valores válidos para `status`: `ready_for_next_stage`, `blocked_needs_human`, `ambiguous_verify_destination`.
4. **Validar com o Sensor Determinístico (Obrigatório):**
   ```bash
   python3 /home/erick/.gemini/antigravity/scratch/dev-harness/scripts/check_handoff.py <caminho-do-HANDOFF.md>
   ```
5. **Entregar Recibo Curto:**
   - Só declare pronto com `status: "PASS"` do sensor.
   - Informe `seq`, `stage`, caminho do arquivo e avise o usuário: *"Handoff salvo! Pode abrir um chat novo limpo e mandar `/handoff` para continuar daqui."*

---

## 3. Fluxo do Modo `resume` (Chat Novo Limpo → Próxima Etapa)

1. **Ler e Validar o Handoff:**
   - Leia `<repo>/.harness-state/HANDOFF.md` e rode `scripts/check_handoff.py` para confirmar integridade.
2. **Conferir Realidade no Destino (Anti-Drift):**
   - Rode `git status --short` e `git rev-parse --short HEAD` (se for repo Git) e compare com `git_head` registrado no handoff.
   - Se houver mudanças não registradas no handoff (ou se `status` for `blocked_needs_human` / `ambiguous_verify_destination`), **alerte o usuário antes de editar qualquer arquivo**.
3. **Carregar Contexto Mínimo Necessário:**
   - Leia apenas `PROJECT_CONTEXT.md`, `docs/BUSINESS_RULES.md` (se existirem) e os arquivos diretamente ligados ao `Próximo Passo Exato` — não carregue o repositório inteiro.
4. **Confirmar e Executar:**
   - Apresente em 3–5 linhas o resumo do que foi retomado (`seq`, `stage`, `Próximo Passo Exato`) e siga a execução (ou peça decisão se houver pendência humana listada em `Riscos Abertos`).
