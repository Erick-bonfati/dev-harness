---
name: resolucao-bugs
description: >-
  Use this skill when diagnosing and fixing bugs, runtime errors, unexpected
  behavior, or test failures. Enforces root-cause analysis and mandatory
  regression tests instead of symptom patching.
---

# Skill: Resolução Inteligente de Bugs (Causa Raiz)

Elimina a prática de "chutar correções" ou tapar sintomas. Segue um método científico em 5 etapas.

---

## Fluxo Obrigatório (5 Etapas)

### 1. Reproduzir de Forma Confiável
- Colete evidência real: mensagem de erro completa, stack trace, entrada exata e comportamento observado vs. esperado.
- Reproduza o bug localmente antes de formular soluções. Se não for possível reproduzir ainda, adicione logs/instrumentação temporária ou teste mínimo para isolar.

### 2. Escrever o Teste que Falha (Teste de Regressão)
- **Antes de corrigir o código de produção**, crie um teste automatizado que reproduza exatamente o bug e **comprove que ele falha** pelo motivo certo.
- Isso garante: (a) você entendeu o bug e (b) ele nunca voltará silenciosamente no futuro.

### 3. Isolar a Causa Raiz (Técnica dos "Por Quês")
- Trace os dados de trás para frente a partir do ponto de falha até a **origem real** do estado inválido.
- Pergunte: *"Isso resolve a causa ou só esconde o sintoma?"*
  - Exemplo ruim (sintoma): adicionar `if (!user) return null` sem entender por que `user` chegou nulo onde não deveria.
  - Exemplo bom (causa raiz): corrigir a validação/estado que permitiu invocar o serviço com `user` indefinido + garantir contrato explícito.

### 4. Aplicar Correção Mínima e Limpa
- Faça a correção cirúrgica focada na causa raiz, sem misturar refatorações não relacionadas no mesmo passo.
- Verifique se o mesmo padrão de bug existe em outros pontos irmãos do código.

### 5. Verificar Regressão Completa
- Rode o novo teste de regressão → **deve passar verde**.
- Rode a suíte completa de testes e lint do projeto → **zero regressões**.
- Remova qualquer log temporário de debug antes de encerrar.

---

## Relatório Final de Bug Fix
Entregue em até 5 bullets:
- **Sintoma:** o que quebrava.
- **Causa raiz:** por que acontecia (arquivo + linha).
- **Correção aplicada:** o que mudou.
- **Teste de regressão:** nome/arquivo do teste criado e confirmação de execução verde.
