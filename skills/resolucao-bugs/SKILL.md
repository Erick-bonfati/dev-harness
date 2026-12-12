---
name: resolucao-bugs
description: >-
  Use this skill when diagnosing and fixing bugs, runtime errors, unexpected
  behavior, or test failures. Enforces root-cause analysis, mandatory failing
  regression tests first, and capturing lessons into knowledge/ afterward.
---

# Skill: Resolução Inteligente de Bugs (Causa Raiz)

Elimina correções no sintoma e chutes cegos usando um método científico em 6 etapas.

---

## Fluxo Obrigatório

1. **Consultar `knowledge/bugs/`:** verifique rapidamente se um bug semelhante já foi resolvido antes.
2. **Reproduzir com Evidência Real:** capture stack trace completa, entrada exata e diferença entre observado vs. esperado. (Se for bug de UI/web, reproduza também no navegador via `testes-browser`.)
3. **Escrever Teste de Regressão Falhando Primeiro:** antes de tocar no código de produção, crie um teste automatizado reproduzindo o bug e **prove que ele falha pelo motivo certo**.
4. **Isolar a Causa Raiz (e *Blast Radius*):**
   - Rastreie de trás para frente até a origem do estado inválido.
   - Confirme que não está apenas escondendo o sintoma (ex.: `if (!x) return null` sem saber por que `x` veio nulo).
   - Verifique se o mesmo defeito existe em pontos irmãos ou se a correção afeta locais compartilhados.
5. **Aplicar Correção Cirúrgica + Verificar Regressão:**
   - Corrija a causa raiz sem misturar refatorações fora de escopo.
   - Remova logs temporários de debug.
   - Confirme teste de regressão **verde** + suíte completa **verde** (+ `testes-browser` se for UI).
6. **Encaminhar para Qualidade e Aprendizado:**
   - Prossiga para `deslop` → `code-review` → `git-commit` → **`aprendizado`** (obrigatório registrar bugs não-triviais em `knowledge/bugs/`).
