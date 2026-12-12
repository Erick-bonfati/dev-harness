---
name: testes
description: >-
  Use this skill when designing, writing, auditing, or executing unit,
  integration, or regression tests. Enforces real test execution, edge-case
  coverage, and strict anti-cheating verification rules.
---

# Skill: Testes Automatizados e Qualidade

Define exatamente como o agente deve projetar, escrever e executar testes automatizados confiáveis em qualquer linguagem.

---

## 1. Regras Inegociáveis (Anti-Trapaça)

- **NUNCA** apague, comente, desabilite (`skip`/`xit`/`pytest.mark.skip`) ou enfraqueça assertions de um teste existente para fazê-lo passar.
- **NUNCA** mocke a própria unidade sob teste (se você mocka a função que está testando, o teste não prova nada).
- **NUNCA** escreva testes tautológicos (ex.: testar que um mock retorna exatamente o valor que o próprio teste configurou, sem exercitar lógica real).
- **SEMPRE** execute os testes no terminal e reporte o resultado real (total passados, falhas, comando exato rodado).

---

## 2. Matriz Mínima de Cobertura (Para cada unidade/feature)

Projete os testes usando o padrão **AAA (Arrange → Act → Assert)** cobrindo as 3 camadas:

1. **Caminho Feliz (Nominal):** comportamento principal esperado com entradas válidas.
2. **Casos de Borda (*Edge Cases*):**
   - Entradas vazias, nulas/undefined, zero, negativos, limites máximos/mínimos.
   - Listas vazias, com 1 item, com itens duplicados.
   - Caracteres especiais, fuso horário/datas limítrofes, concorrência (quando aplicável).
3. **Caminhos de Erro / Falha:**
   - Entradas inválidas, permissão negada, falha de dependência externa (timeout/exceção).
   - Verificar não só que falhou, mas que falhou com o **erro/estado esperado** e sem corromper estado.

---

## 3. Pirâmide e Isolamento

- **Unitários (prioridade máxima):** rápidos, determinísticos, sem depender de rede, relógio real ou banco externo (injete dependências/clocks nas fronteiras).
- **Integração (quando aplicável):** validam contratos reais entre módulos, persistência ou rotas HTTP.
- **Determinismo:** testes devem passar 100% das vezes em qualquer ordem e ambiente (sem `sleep` arbitrário ou dependência de ordem de execução).

---

## 4. Execução e Verificação Final

1. Execute o comando de teste do projeto (de `harness.config.json` / `PROJECT_CONTEXT.md`).
2. Se algum teste falhar:
   - Leia a stack trace completa.
   - Determine se o defeito está no **código de produção** ou na **premissa do teste** — nunca ajuste o teste para esconder um bug real.
3. Confirme que **toda a suíte relevante** (novos + existentes) passou verde.
4. Reporte de forma concisa: comando executado, cenários cobertos e resultado real.
