---
name: investigation
description: >-
  Use this skill in read-only mode before modifying code, when exploring an
  unfamiliar codebase, checking past lessons in knowledge/, mapping
  architectural boundaries, assessing shared-code blast radius, or preparing a
  technical briefing prior to implementation or debugging.
---

# Skill: Investigação e Descoberta (Somente Leitura)

Garante clareza arquitetural, aderência às regras de negócio e mapeamento de impacto **antes** de alterar qualquer linha de código. **Esta skill nunca edita arquivos.**

---

## Passos Obrigatórios

1. **Ler Contexto e Regras do Projeto:**
   - Leia `PROJECT_CONTEXT.md`, `docs/BUSINESS_RULES.md`, `harness.config.json` e `AGENTS.md` local (se existirem).
   - Identifique stack, comandos de teste/lint/build, se há UI web (para `browser-testing`) e se `i18n` está ativo.

2. **Consultar Memória de Aprendizados (`knowledge/`):**
   - Faça busca rápida em `/home/erick/.gemini/antigravity/scratch/dev-harness/knowledge/` por notas relacionadas à stack, bugs similares ou padrões recomendados.

3. **Mapear a Área Alvo e o *Blast Radius* (Locais Compartilhados):**
   - Localize os arquivos diretamente envolvidos (slice/feature, domínio, I/O, testes, traduções).
   - **Se a tarefa tocar qualquer módulo compartilhado** (`shared/`, `core/`, `utils/`, componentes base, tipos globais): procure **todos os chamadores/consumidores** no repositório para dimensionar o raio de impacto.
   - Verifique quais regras de `docs/BUSINESS_RULES.md` (`RN-XX`) se aplicam à mudança.

4. **Checar Fronteiras `PERGUNTE ANTES`:**
   - Identifique antecipadamente se a mudança toca schema de banco, novas dependências, contratos públicos ou código compartilhado crítico.

---

## Formato de Saída (Briefing Conciso)
- **Contexto:** stack, comandos, status de UI/Browser e i18n.
- **Regras de Negócio Aplicáveis:** IDs (`RN-XX`) e restrições relevantes.
- **Arquivos Relevantes + *Blast Radius*:** arquivos a editar + todos os consumidores impactados se houver código compartilhado.
- **Aprendizados Relevantes:** links para notas úteis em `knowledge/` (se houver).
- **Riscos / Decisões Abertas:** pontos que exigem aprovação antes de codar.
