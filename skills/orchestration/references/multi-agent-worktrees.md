# Protocolo Multi-Agente com Git Worktrees

Use este protocolo sempre que quiser rodar vários agentes/terminais em paralelo (ex.: um desenvolvendo, outro escrevendo testes, outro revisando, ou um agente fatiando um código grande em várias branches).

---

## 1. Regra de Ouro: Isolamento por Worktree

Dois agentes escrevendo na mesma pasta corrompem arquivos e o índice do Git. A solução padrão é **1 Git Worktree por agente que escreve**:

```text
meu-projeto/                      # Branch base / leitura / coordenação
../meu-projeto-wt-feat-auth/      # Agente A (branch: feat/auth)
../meu-projeto-wt-feat-billing/   # Agente B (branch: feat/billing)
../meu-projeto-wt-tests/          # Agente C (branch: test/auth-billing)
```

Use o script auxiliar:
```bash
# Criar worktree isolado
./scripts/worktree_manager.sh create /caminho/repo feat/auth

# Listar worktrees ativos
./scripts/worktree_manager.sh list /caminho/repo

# Remover worktree após integrar
./scripts/worktree_manager.sh remove /caminho/repo feat/auth
```

---

## 2. Topologias Recomendadas (do mais seguro ao mais avançado)

### Topologia 1: Dev + Reviewer + Tester (Pipeline Sequencial/Semi-Paralelo)
- **Agente Dev (worktree próprio):** implementa feature + testes unitários básicos.
- **Agente Tester (mesmo commit em worktree de teste ou após commit do Dev):** expande cenários de borda, integração e regressão.
- **Agentes de Code Review (somente leitura!):** rodam **em paralelo** lendo o `git diff` — como não editam arquivos, não precisam de worktree separado.
- **Agente Git/Integrador:** valida `run_gate.sh` e organiza commits atômicos.

### Topologia 2: Múltiplas Features em Paralelo (Contratos Primeiro)
1. **Fase 0 (Contrato):** 1 agente define tipos/interfaces compartilhadas e faz commit na branch base.
2. **Fase 1 (Fan-out):** N agentes em N worktrees implementam módulos disjuntos (cada brief lista explicitamente os **diretórios permitidos** para aquele agente).
3. **Fase 2 (Integração):** o Orquestrador faz merge sequencial de cada branch, rodando `run_gate.sh` a cada passo.

### Topologia 3: Fatiar um Código Grande em N Branches (Branch Splitter)
Quando um trabalho completo precisa ser separado em N branches limpas e independentes:
1. Mapear o grafo de dependências (ex.: `01-domain-models` → `02-repository` → `03-service` → `04-api` → `05-ui`).
2. Criar cada branch empilhada (*stacked branches*) em ordem estrita de dependência.
3. **Regra crítica:** **toda branch intermediária precisa compilar e passar seus próprios testes isoladamente** (`run_gate.sh` verde em cada branch da pilha!).
4. Nunca empilhar código quebrado "que só compila na branch 8".

---

## 3. Checklist de Brief para Subagentes Paralelos
Todo agente lançado em paralelo deve receber no brief:
1. **Worktree / diretório exato** onde pode atuar.
2. **Escopo de arquivos permitidos** (e o que NÃO pode tocar).
3. **Contrato de entrada/saída** (tipos, endpoints, assinaturas).
4. **Critério de pronto verificável** (comando exato que deve passar verde antes de reportar conclusão).
