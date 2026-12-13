# Regras de Qualidade de Código e Anti-Slop

Define o padrão mínimo de clareza, robustez e o catálogo exato do que a skill `deslop` deve eliminar antes de qualquer commit.

---

## 1. Padrões Obrigatórios de Código

- **Inglês obrigatório em projetos desenvolvidos:** todos os nomes de **funções, classes, arquivos, variáveis, migrations, tabelas de banco de dados, colunas de banco de dados e comentários** devem ser escritos sempre em **inglês** *(esta regra vale para o código dos projetos desenvolvidos; a documentação e regras do próprio ecossistema `dev-harness` permanecem em português)*.
- **Comentários objetivos em conjuntos complexos de funções:** quando houver um grupo complexo de funções, fluxos críticos ou invariantes não óbvios, escreva comentários curtos, diretos e objetivos em **inglês** explicando a intenção, o contrato e os cuidados críticos — facilitando o entendimento rápido por futuros agentes e humanos.
- **Funções curtas e legíveis:** prefira funções com ~20–40 linhas e no máximo 3 níveis de indentação; use *early returns* (guard clauses) para evitar `if/else` aninhados.
- **Nomes autoexplicativos:** variáveis, funções e arquivos devem revelar intenção de domínio (evite `data`, `temp`, `handleStuff`, `flag1`).
- **Tratamento explícito de erros:**
  - Nunca use `catch` vazio ou que apenas faz `console.log` e segue como se nada tivesse acontecido.
  - Diferencie erros esperados de domínio (ex.: validação, não encontrado) de falhas inesperadas de infraestrutura.
  - Propague contexto suficiente para debug sem vazar dados sensíveis ao usuário final.
- **Tipagem e Contratos:**
  - Em linguagens tipadas, proibido usar `any`, `@ts-ignore`, `# type: ignore` ou casts forçados sem justificativa explícita em comentário curto.
  - Valide entradas externas (HTTP, CLI, arquivos, env vars) na fronteira antes de passar ao núcleo.
- **Imutabilidade por padrão:** prefira não mutar argumentos recebidos ou estruturas compartilhadas.

---

## 2. Catálogo de "AI Slop" (Alvo Obrigatório da Skill `deslop`)

Todo diff deve ser auditado e limpo contra estes 10 defeitos típicos de código gerado por IA:

1. **Comentários óbvios ou narrativos (sem apagar os objetivos):** remova comentários que apenas repetem o código (`// increment counter`, `// return user`) ou narram o pedido do chat (`// added as requested`). **Preserve comentários objetivos em inglês** que explicam conjuntos complexos de funções, o *porquê* de decisões não óbvias ou invariantes para futuros agentes.
2. **Código morto e sobras:** imports não usados, variáveis não lidas, funções órfãs, código comentado deixado "por garantia".
3. **Logs de debug esquecidos:** `console.log`, `print("debug...")`, `debugger`, dumps temporários.
4. **Defensividade exagerada em código interno confiável:** checagens redundantes (`if (x !== null && x !== undefined && typeof x === 'object')`) em valores já garantidos pelo tipo/contrato interno.
5. **Wrappers e abstrações vazias:** funções/classes que só repassam argumentos para outra função sem adicionar valor semântico.
6. **Mudanças fora do escopo (*drive-by edits*):** reformatação de arquivos não tocados pela tarefa, renomeações aleatórias fora do objetivo.
7. **Duplicação trivial no próprio diff:** lógica repetida 3+ vezes dentro da mesma feature recém-criada.
8. **Números e strings mágicos:** constantes de negócio soltas (`if (status === 3)`, `86400`) sem nome semântico.
9. **Complexidade artificial:** encadeamentos ilegíveis, ternários aninhados ou over-engineering para resolver um problema simples.
10. **Placeholders e TODOs soltos:** `TODO: implementar depois`, mocks deixados em código de produção, `return true` provisório.
