---
name: bug-fixing
description: Use when diagnosing and fixing bugs, runtime errors, unexpected behavior or test failures. Enforces root-cause analysis, a failing regression test first, and capturing the lesson into knowledge/.
---

# Resolução de Bugs (Causa Raiz)

1. **Consultar** `{{REPO}}/knowledge/bugs/`.
2. **Reproduzir com evidência:** stack trace, entrada exata, observado vs. esperado (bug de UI: também no navegador).
3. **Teste de regressão falhando primeiro:** prove que falha pelo motivo certo antes de tocar na produção.
4. **Isolar a causa raiz:** rastreie de trás para frente; não esconda o sintoma; procure o mesmo defeito em pontos irmãos e avalie o blast radius.
5. **Correção cirúrgica:** sem refatoração fora de escopo, sem logs temporários; regressão e suíte verdes.
6. **Fechar:** `deslop` → `code-review` → `git-commit` → `learning` (bug não trivial é registrado sempre).
