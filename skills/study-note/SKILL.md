---
name: study-note
description: >-
  Use this skill whenever the user wants to study, summarize, compare, or save
  structured study notes from a PDF, article, video, doc, or notes into their
  Obsidian knowledge/estudos/ vault with source metadata, validity conditions,
  idempotency (no duplicates), and deterministic verification.
---

# Skill: `study-note` (Notas de Estudo Verificáveis e Idempotentes)

Transforma materiais de estudo (PDFs, artigos, aulas, guias técnicos) em notas enxutas e duráveis no vault Obsidian em `/home/erick/.gemini/antigravity/scratch/dev-harness/knowledge/estudos/`.

---

## 1. Contrato e Escopo
- **Destino permitido (exclusivo):** `/home/erick/.gemini/antigravity/scratch/dev-harness/knowledge/estudos/<source_id>.md`
- **Chave estável (`source_id`):** identificador em `kebab-case` derivado do título/origem do material (ex.: `harness-engineering-trabalho-verificavel`).
- **Idempotência obrigatória:** executar esta skill mais de uma vez para o mesmo material **nunca** deve criar arquivos duplicados (`-v2`, `-copia`, etc.). Sempre localizar e atualizar o mesmo `<source_id>.md`, mantendo contagem `1` no destino.
- **Orçamento e Condição de Parada:**
  - Se o material enviado estiver vazio, ilegível ou sem escopo claro, **parar antes de gravar** e pedir esclarecimento ao usuário (nunca inventar conteúdo).
  - Se o sensor `scripts/check_study_note.py` falhar **2 vezes seguidas** no mesmo erro, interromper o loop, reportar as tentativas e pedir decisão humana.

---

## 2. Formato Obrigatório da Nota

```markdown
---
source_id: <slug-estavel-em-kebab-case>
fonte: <título exato, autor/URL ou tipo do material>
data: YYYY-MM-DD
escopo: <onde este conhecimento se aplica, ex.: dev-harness / agentes em produção>
revisar_quando: <condição objetiva de invalidação/revisão, ex.: ao evoluir hooks ou mudar para dev-harness v3>
tags:
  - estudo
  - <tema>
---

# <Título Claro da Nota>

## Resumo em 3 Bullets
- ...
- ...
- ...

## O que Muda no Meu Harness
- **Já alinhado:** ...
- **Novo / Diferença prática:** ...

## Ações Práticas
- [ ] ...
```

---

## 3. Fluxo de Execução + Prova no Destino

1. **Definir `source_id` e verificar se já existe:**
   - Procure em `knowledge/estudos/` se já existe nota com o mesmo `source_id`.
   - Se existir, o modo é `updated` (atualiza o mesmo arquivo, preservando decisões válidas); se não existir, o modo é `created`.
2. **Escrever a nota concisa no destino** seguindo rigorosamente o frontmatter e as 3 seções obrigatórias (baseado exclusivamente no material real — sem invenções).
3. **Executar o sensor no destino (obrigatório):**
   ```bash
   python3 /home/erick/.gemini/antigravity/scratch/dev-harness/scripts/check_study_note.py /home/erick/.gemini/antigravity/scratch/dev-harness/knowledge/estudos/<source_id>.md
   ```
4. **Entregar o Recibo:** só declarar concluído quando o sensor retornar `status: "PASS"` e `destination_count: 1`, informando ao usuário o `source_id`, o caminho da nota e o resultado real da verificação.
